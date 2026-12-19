package hu.bmepilots.portal.study;

import hu.bmepilots.portal.audit.application.AuditService;
import hu.bmepilots.portal.common.error.ApiException;
import hu.bmepilots.portal.common.security.CurrentUser;
import jakarta.validation.Valid;
import jakarta.validation.constraints.*;
import java.time.ZoneOffset;
import java.util.*;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import tools.jackson.databind.ObjectMapper;

@Service
public class StudyService {
  private final StudyCatalog catalog;
  private final JdbcClient db;
  private final ObjectMapper json;
  private final AuditService audit;

  public StudyService(StudyCatalog catalog, JdbcClient db, ObjectMapper json, AuditService audit) {
    this.catalog = catalog;
    this.db = db;
    this.json = json;
    this.audit = audit;
  }

  public record Submission(
      @NotBlank @Size(max = 80) String exerciseId,
      @NotNull @Size(max = 30)
          Map<@NotBlank @Size(max = 50) String, @NotNull @Size(max = 256) String> answers) {}

  public record Attempt(
      @NotBlank @Pattern(regexp = "[0-9a-fA-F-]{36}") String requestId,
      @NotBlank @Size(max = 80) String subjectId,
      @NotBlank @Size(max = 40) String version,
      @NotNull @Pattern(regexp = "PRACTICE|MOCK") String mode,
      @NotNull @Size(min = 1, max = 120) List<@NotNull @Valid Submission> submissions,
      @Pattern(regexp = "1|2") String midtermId,
      @Size(max = 80) String paperId) {
    public Attempt {
      midtermId = midtermId == null ? "1" : midtermId;
    }
  }

  public record FieldResult(
      String id,
      String answer,
      boolean correct,
      String expected,
      String explanation,
      Integer points,
      String explanationHu,
      Integer awarded) {}

  public record ExerciseResult(
      String exerciseId,
      int earned,
      int possible,
      List<FieldResult> fields,
      List<String> steps,
      StudyCatalog.PublicExercise question,
      List<String> stepsHu) {}

  public record Result(String id, int earned, int possible, List<ExerciseResult> exercises) {}

  public record Stored(String requestJson, String resultJson) {}

  public record ExerciseProgress(
      String exerciseId, long attempts, int bestEarned, int possible, String lastAttemptAt) {}

  public record Recent(
      String id, String mode, int earned, int possible, String createdAt, String created_at) {}

  @Transactional
  public Result submit(Attempt attempt) {
    String user = CurrentUser.id();
    // Serialize submissions from one member; retries cannot count twice, including concurrent
    // requests.
    db.sql("SELECT id FROM users WHERE id=? FOR UPDATE").param(user).query(String.class).single();
    var previous =
        db.sql(
                "SELECT request_json,result_json FROM study_attempts WHERE user_id=? AND request_id=?")
            .params(user, attempt.requestId())
            .query(Stored.class)
            .optional();
    String requestJson = json.writeValueAsString(attempt);
    if (previous.isPresent()) {
      if (!json.readValue(previous.get().requestJson(), Attempt.class).equals(attempt))
        throw ApiException.conflict();
      return readResult(previous.get().resultJson());
    }
    var subject = catalog.bank(attempt.subjectId(), attempt.midtermId());
    if (!subject.id().equals(attempt.subjectId())) throw ApiException.missing();
    if (!subject.version().equals(attempt.version()))
      throw new ApiException(
          HttpStatus.CONFLICT,
          "STUDY_VERSION_CHANGED",
          "The exercises have been updated. Reload Exam prep before starting a new attempt.");
    List<StudyCatalog.Exercise> exercises =
        attempt.submissions().stream()
            .map(s -> catalog.exercise(attempt.subjectId(), attempt.midtermId(), s.exerciseId()))
            .toList();
    if (exercises.stream().map(StudyCatalog.Exercise::id).distinct().count() != exercises.size())
      throw invalid();
    if (attempt.mode().equals("PRACTICE") && exercises.size() != 1) throw invalid();
    if (attempt.mode().equals("PRACTICE") && attempt.paperId() != null) throw invalid();
    boolean chemistry = subject.id().equals("chemistry");
    boolean retake = chemistry && attempt.midtermId().equals("2");
    boolean aviation = subject.id().equals("basics-of-aviation-and-meteorology");
    if (attempt.mode().equals("MOCK") && aviation) {
      var paper =
          subject.papers().stream()
              .filter(p -> p.id().equals(attempt.paperId()))
              .findFirst()
              .orElseThrow(this::invalid);
      if (!paper.exerciseIds().equals(exercises.stream().map(StudyCatalog.Exercise::id).toList()))
        throw invalid();
    }
    if (attempt.mode().equals("MOCK")
        && retake
        && !ChemistryRetakeRules.validMock(subject, attempt.paperId(), exercises)) throw invalid();
    if (attempt.mode().equals("MOCK") && chemistry && !retake) {
      if (attempt.paperId() != null || !ChemistryRules.validMock(subject, exercises))
        throw invalid();
    }
    if (attempt.mode().equals("MOCK") && !chemistry && attempt.midtermId().equals("2")) {
      var paper =
          subject.papers().stream()
              .filter(p -> p.id().equals(attempt.paperId()))
              .findFirst()
              .orElseThrow(this::invalid);
      if (!paper.exerciseIds().equals(exercises.stream().map(StudyCatalog.Exercise::id).toList()))
        throw invalid();
    }
    if (attempt.mode().equals("MOCK")
        && !chemistry
        && !aviation
        && attempt.midtermId().equals("1")) {
      if (attempt.paperId() != null) throw invalid();
      if (exercises.size() != 6
          || count(exercises, "Theory") != 3
          || count(exercises, "Resistance") != 1
          || count(exercises, "Equations") != 1
          || count(exercises, "Superposition") != 1) throw invalid();
    }
    var results = new ArrayList<ExerciseResult>();
    for (int i = 0; i < exercises.size(); i++) {
      var e = exercises.get(i);
      var answers = attempt.submissions().get(i).answers();
      Set<String> keys = new HashSet<>();
      e.fields().forEach(f -> keys.add(f.id()));
      if (!keys.containsAll(answers.keySet())) throw invalid();
      var fields =
          e.fields().stream()
              .map(
                  f -> {
                    String answer = answers.getOrDefault(f.id(), "");
                    boolean correct = StudyGrader.correct(f, answer, e.constants());
                    return new FieldResult(
                        f.id(),
                        answer,
                        correct,
                        f.expected(),
                        f.explanation(),
                        f.weight(),
                        e.hu() == null
                            ? null
                            : e.hu().fields().stream()
                                .filter(h -> h.id().equals(f.id()))
                                .findFirst()
                                .orElseThrow()
                                .explanation(),
                        retake
                            ? ChemistryRetakeRules.awarded(correct, answer, f.kind(), f.weight())
                            : correct ? f.weight() : 0);
                  })
              .toList();
      results.add(
          new ExerciseResult(
              e.id(),
              fields.stream().mapToInt(FieldResult::awarded).sum(),
              fields.stream().mapToInt(FieldResult::points).sum(),
              fields,
              e.steps(),
              e.publicView(),
              e.hu() == null ? null : e.hu().steps()));
    }
    var result =
        new Result(
            UUID.randomUUID().toString(),
            results.stream().mapToInt(ExerciseResult::earned).sum(),
            results.stream().mapToInt(ExerciseResult::possible).sum(),
            results);
    db.sql(
            "INSERT INTO study_attempts(id,user_id,request_id,subject_id,catalog_version,mode,request_json,result_json,earned,possible,midterm_id) VALUES (?,?,?,?,?,?,?,?,?,?,?)")
        .params(
            result.id(),
            user,
            attempt.requestId(),
            subject.id(),
            subject.version(),
            attempt.mode(),
            requestJson,
            json.writeValueAsString(result),
            result.earned(),
            result.possible(),
            attempt.midtermId())
        .update();
    audit.record("STUDY_ATTEMPT_SUBMITTED", "STUDY_ATTEMPT", result.id());
    return result;
  }

  private long count(List<StudyCatalog.Exercise> exercises, String topic) {
    return exercises.stream().filter(e -> e.topic().equals(topic)).count();
  }

  private ApiException invalid() {
    return new ApiException(
        HttpStatus.BAD_REQUEST,
        "INVALID_STUDY_ATTEMPT",
        "Choose one practice exercise or a complete mock paper from the selected midterm.");
  }

  public Object progress(String subjectId, String midtermId) {
    var subject = catalog.bank(subjectId, midtermId);
    if (!subject.id().equals(subjectId)) throw ApiException.missing();
    String user = CurrentUser.id();
    var total =
        db.sql(
                "SELECT COUNT(*) attempts,COALESCE(SUM(earned),0) earned,COALESCE(SUM(possible),0) possible FROM study_attempts WHERE user_id=? AND subject_id=? AND midterm_id=?")
            .params(user, subject.id(), midtermId)
            .query()
            .singleRow();
    var recent =
        db.sql(
                "SELECT id,mode,earned,possible,created_at FROM study_attempts WHERE user_id=? AND subject_id=? AND midterm_id=? ORDER BY created_at DESC,id DESC LIMIT 20")
            .params(user, subject.id(), midtermId)
            .query(
                (rs, row) -> {
                  var created = rs.getTimestamp("created_at").toLocalDateTime();
                  return new Recent(
                      rs.getString("id"),
                      rs.getString("mode"),
                      rs.getInt("earned"),
                      rs.getInt("possible"),
                      created.toInstant(ZoneOffset.UTC).toString(),
                      created.toString());
                })
            .list();
    // Aggregate all saved results, not just the 20 visible history entries. Scope to
    // this catalog version so changed grading/point denominators cannot be combined.
    var exercises =
        db.sql(
                """
            SELECT e.exercise_id,COUNT(*) attempts,MAX(e.earned) best_earned,MAX(e.possible) possible,
              DATE_FORMAT(MAX(a.created_at),'%Y-%m-%dT%H:%i:%sZ') last_attempt_at
            FROM study_attempts a,
            JSON_TABLE(a.result_json, '$.exercises[*]' COLUMNS (
              exercise_id VARCHAR(80) PATH '$.exerciseId',
              earned INT PATH '$.earned', possible INT PATH '$.possible'
            )) e
            WHERE a.user_id=? AND a.subject_id=? AND a.catalog_version=? AND a.midterm_id=?
            GROUP BY e.exercise_id ORDER BY e.exercise_id
            """)
            .params(user, subject.id(), subject.version(), midtermId)
            .query(ExerciseProgress.class)
            .list();
    return Map.of("total", total, "recent", recent, "exercises", exercises);
  }

  public Result result(String id) {
    String stored =
        db.sql("SELECT result_json FROM study_attempts WHERE id=? AND user_id=?")
            .params(id, CurrentUser.id())
            .query(String.class)
            .optional()
            .orElseThrow(ApiException::missing);
    return readResult(stored);
  }

  private Result readResult(String stored) {
    var result = json.readValue(stored, Result.class);
    if (result.exercises().stream()
        .noneMatch(r -> r.exerciseId().startsWith("av-") && r.stepsHu() == null)) return result;
    var bank = catalog.bank("basics-of-aviation-and-meteorology", "1");
    var rows =
        result.exercises().stream()
            .map(
                r -> {
                  if (r.stepsHu() != null || r.question() == null) return r;
                  return bank.exercises().stream()
                      .filter(
                          e ->
                              e.id().equals(r.exerciseId())
                                  && e.hu() != null
                                  && e.prompt().equals(r.question().prompt())
                                  && e.publicView().fields().equals(r.question().fields())
                                  && e.steps().equals(r.steps()))
                      .findFirst()
                      .map(
                          e ->
                              new ExerciseResult(
                                  r.exerciseId(),
                                  r.earned(),
                                  r.possible(),
                                  r.fields(),
                                  r.steps(),
                                  e.publicView(),
                                  e.hu().steps()))
                      .orElse(r);
                })
            .toList();
    return new Result(result.id(), result.earned(), result.possible(), rows);
  }
}
