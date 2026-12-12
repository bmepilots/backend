package hu.bmepilots.portal.study;

import hu.bmepilots.portal.audit.application.AuditService;
import hu.bmepilots.portal.common.error.ApiException;
import hu.bmepilots.portal.common.security.CurrentUser;
import jakarta.validation.Valid;
import jakarta.validation.constraints.*;
import java.time.LocalDate;
import java.util.*;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import tools.jackson.databind.ObjectMapper;

@Service
public class StudyReadingService {
  public record PageState(
      boolean completed,
      boolean bookmarked,
      @NotNull @Size(max = 4000) String note,
      @Min(0) @Max(5) int reviewStage,
      LocalDate due) {}

  public record State(
      @NotBlank @Size(max = 80) String subjectId,
      @Min(0) long version,
      @NotNull @Size(max = 100) String location,
      @NotNull @Size(max = 200)
          Map<@NotBlank @Size(max = 100) String, @NotNull @Valid PageState> pages) {}

  private final JdbcClient db;
  private final ObjectMapper json;
  private final StudyCatalog catalog;
  private final AuditService audit;

  public StudyReadingService(
      JdbcClient db, ObjectMapper json, StudyCatalog catalog, AuditService audit) {
    this.db = db;
    this.json = json;
    this.catalog = catalog;
    this.audit = audit;
  }

  private Set<String> pageIds(String subject) {
    if (!subject.equals("basics-of-aviation-and-meteorology")) throw ApiException.missing();
    Set<String> ids = new HashSet<>();
    for (var module : catalog.bank(subject, "1").modules())
      for (int i = 0; i < module.sections().size(); i++) ids.add(module.id() + "/" + i);
    return ids;
  }

  public State get(String subject) {
    pageIds(subject);
    return db.sql("SELECT state_json FROM study_reading_state WHERE user_id=? AND subject_id=?")
        .params(CurrentUser.id(), subject)
        .query(String.class)
        .optional()
        .map(s -> json.readValue(s, State.class))
        .orElse(new State(subject, 0, "", Map.of()));
  }

  @Transactional
  public State save(State state) {
    var ids = pageIds(state.subjectId());
    if ((!state.location().isEmpty() && !ids.contains(state.location()))
        || !ids.containsAll(state.pages().keySet())
        || state.pages().values().stream()
            .anyMatch(
                p ->
                    p.due() != null
                        && (p.due().isBefore(LocalDate.of(2020, 1, 1))
                            || p.due().isAfter(LocalDate.of(2100, 1, 1)))))
      throw new ApiException(
          HttpStatus.BAD_REQUEST,
          "INVALID_READING_STATE",
          "Choose a page from the current textbook.");
    String user = CurrentUser.id();
    db.sql("SELECT id FROM users WHERE id=? FOR UPDATE").param(user).query(String.class).single();
    var current = get(state.subjectId());
    if (current.version() != state.version())
      throw new ApiException(
          HttpStatus.CONFLICT,
          "READING_STATE_CHANGED",
          "Reading progress changed in another window. Reload the saved progress before saving again.");
    var next = new State(state.subjectId(), state.version() + 1, state.location(), state.pages());
    db.sql(
            "INSERT INTO study_reading_state(user_id,subject_id,version,state_json) VALUES (?,?,?,?) ON DUPLICATE KEY UPDATE version=VALUES(version),state_json=VALUES(state_json),updated_at=CURRENT_TIMESTAMP(6)")
        .params(user, state.subjectId(), next.version(), json.writeValueAsString(next))
        .update();
    audit.record("STUDY_READING_SAVED", "STUDY_SUBJECT", state.subjectId());
    return next;
  }
}
