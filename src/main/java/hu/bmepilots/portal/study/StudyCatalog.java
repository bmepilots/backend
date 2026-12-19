package hu.bmepilots.portal.study;

import java.util.*;
import org.springframework.core.io.ClassPathResource;
import org.springframework.stereotype.Component;
import tools.jackson.databind.ObjectMapper;

/** Versioned, original teaching content. Public records deliberately omit the answer key. */
@Component
public class StudyCatalog {
  public record Node(String id, double x, double y) {}

  public record Part(String id, String kind, String from, String to, double value, String unit) {}

  public record Circuit(List<Node> nodes, List<Part> parts) {}

  public record Field(
      String id,
      String label,
      String kind,
      String unit,
      List<String> options,
      String expected,
      String explanation,
      Integer points) {
    public Field(
        String id,
        String label,
        String kind,
        String unit,
        List<String> options,
        String expected,
        String explanation) {
      this(id, label, kind, unit, options, expected, explanation, 1);
    }

    public int weight() {
      return points == null ? 1 : points;
    }

    PublicField publicView() {
      return new PublicField(id, label, kind, unit, options, weight());
    }
  }

  public record PublicField(
      String id, String label, String kind, String unit, List<String> options, Integer points) {}

  public record PlotPoint(double x, Double y, String field, String xField, Double slope) {}

  public record Chart(
      String title, String xLabel, String yLabel, String kind, List<PlotPoint> points) {}

  public record Visual(
      String kind,
      String title,
      String caption,
      Map<String, Double> values,
      List<Double> samples,
      List<Chart> charts) {}

  public record Paper(
      String id,
      String title,
      String description,
      List<String> exerciseIds,
      String titleHu,
      String descriptionHu) {}

  public record Source(String origin, String reference) {}

  public record TranslatedField(
      String id, String label, List<String> options, String explanation) {}

  public record PublicTranslatedField(String id, String label, List<String> options) {}

  public record Translation(
      String title,
      String topic,
      String prompt,
      String hint,
      List<TranslatedField> fields,
      List<String> steps) {
    PublicTranslation publicView() {
      return new PublicTranslation(
          title,
          topic,
          prompt,
          hint,
          fields.stream()
              .map(f -> new PublicTranslatedField(f.id(), f.label(), f.options()))
              .toList());
    }
  }

  public record PublicTranslation(
      String title, String topic, String prompt, String hint, List<PublicTranslatedField> fields) {}

  public record RetakeGuide(
      String title, String titleHu, String text, String textHu, String formula) {}

  public record Lesson(String title, String formula, String text, String trap) {}

  public record LearningSection(
      String title,
      List<String> paragraphs,
      String formula,
      String diagram,
      String recall,
      String modelAnswer,
      String checkId,
      String formulaTex,
      List<String> exerciseIds,
      BookCheck check) {}

  public record BookCheck(
      String kind, String prompt, List<String> options, String answer, String explanation) {}

  public record WorkedExample(String prompt, List<String> walkthrough) {}

  public record LearningModule(
      String id,
      String title,
      int minutes,
      String source,
      String overview,
      List<LearningSection> sections,
      WorkedExample worked,
      List<String> takeaways,
      List<String> practiceIds,
      String titleHu,
      List<LearningSection> sectionsHu) {}

  public record Exercise(
      String id,
      String title,
      String topic,
      String difficulty,
      String prompt,
      String hint,
      Circuit circuit,
      Map<String, Double> constants,
      List<Field> fields,
      List<String> steps,
      Visual visual,
      Translation hu,
      Source source) {
    PublicExercise publicView() {
      return new PublicExercise(
          id,
          title,
          topic,
          difficulty,
          prompt,
          hint,
          circuit,
          constants,
          fields.stream().map(Field::publicView).toList(),
          visual,
          hu == null ? null : hu.publicView(),
          source);
    }
  }

  public record PublicExercise(
      String id,
      String title,
      String topic,
      String difficulty,
      String prompt,
      String hint,
      Circuit circuit,
      Map<String, Double> constants,
      List<PublicField> fields,
      Visual visual,
      PublicTranslation hu,
      Source source) {}

  public record Subject(
      String id,
      String title,
      String version,
      List<Lesson> lessons,
      List<Exercise> exercises,
      List<Paper> papers,
      List<LearningModule> modules,
      List<String> mockCalculationIds,
      List<RetakeGuide> retakeGuide) {}

  private final Subject subject;
  private final Subject mechanics;
  private final Subject chemistry;
  private final Subject retake;
  private final Subject aviation;

  public StudyCatalog(ObjectMapper json) throws java.io.IOException {
    try (var stream = new ClassPathResource("study/engineering-v1.json").getInputStream()) {
      subject = json.readValue(stream, Subject.class);
    }
    try (var stream = new ClassPathResource("study/mechanics-v1.json").getInputStream()) {
      mechanics = json.readValue(stream, Subject.class);
    }
    try (var stream = new ClassPathResource("study/chemistry-v1.json").getInputStream()) {
      chemistry = json.readValue(stream, Subject.class);
    }
    try (var stream = new ClassPathResource("study/chemistry-retake-v1.json").getInputStream()) {
      retake = json.readValue(stream, Subject.class);
    }
    Set<String> ids = new HashSet<>();
    try (var stream = new ClassPathResource("study/aviation-v1.json").getInputStream()) {
      aviation = json.readValue(stream, Subject.class);
    }
    for (var bank : List.of(subject, mechanics, chemistry, retake, aviation)) {
      for (var e : bank.exercises()) {
        if (!ids.add(e.id()) || e.fields().isEmpty())
          throw new IllegalStateException("Invalid study catalog");
        Set<String> fields = new HashSet<>();
        for (var f : e.fields()) {
          if (!fields.add(f.id())
              || (f.weight() < 1 && !(f.kind().equals("reflection") && f.weight() == 0))
              || f.weight() > 25
              || (!f.kind().equals("reflection")
                  && !StudyGrader.correct(
                      f,
                      f.kind().equals("numeric-alternatives")
                          ? f.expected().split("\\|")[0]
                          : f.expected(),
                      e.constants())))
            throw new IllegalStateException("Invalid answer key: " + e.id() + "/" + f.id());
        }
      }
    }
    ChemistryRules.validateCatalog(chemistry);
    ChemistryRetakeRules.validateCatalog(retake);
    for (var paper : mechanics.papers()) {
      var questions = paper.exerciseIds().stream().map(id -> exercise("2", id)).toList();
      if (questions.size() != 4
          || questions.stream().map(Exercise::topic).distinct().count() != 4
          || questions.stream()
              .anyMatch(e -> e.fields().stream().mapToInt(Field::weight).sum() != 25))
        throw new IllegalStateException("Invalid mechanics paper: " + paper.id());
    }
  }

  public Subject subject() {
    return subject;
  }

  public Exercise exercise(String id) {
    return exercise("1", id);
  }

  public Subject bank(String midtermId) {
    return switch (midtermId) {
      case "1" -> subject;
      case "2" -> mechanics;
      default -> throw hu.bmepilots.portal.common.error.ApiException.missing();
    };
  }

  public Subject bank(String subjectId, String midtermId) {
    if (subject.id().equals(subjectId)) return bank(midtermId);
    if (chemistry.id().equals(subjectId) && "1".equals(midtermId)) return chemistry;
    if (chemistry.id().equals(subjectId) && "2".equals(midtermId)) return retake;
    if (aviation.id().equals(subjectId) && "1".equals(midtermId)) return aviation;
    throw hu.bmepilots.portal.common.error.ApiException.missing();
  }

  public Exercise exercise(String subjectId, String midtermId, String id) {
    return bank(subjectId, midtermId).exercises().stream()
        .filter(e -> e.id().equals(id))
        .findFirst()
        .orElseThrow(hu.bmepilots.portal.common.error.ApiException::missing);
  }

  public Object subjectsView() {
    var view = new LinkedHashMap<String, Object>(bankView(chemistry));
    view.put(
        "midterms",
        List.of(
            Map.of(
                "id",
                "1",
                "title",
                "Chemistry midterm",
                "description",
                "12 lectures · 15 or 20 theory questions + one calculation",
                "subject",
                bankView(chemistry)),
            Map.of(
                "id",
                "2",
                "title",
                "Retake preparation / PótZH",
                "description",
                "English + Magyar · 13 theory + 2 calculations · "
                    + retake.papers().size()
                    + " mock papers",
                "subject",
                bankView(retake))));
    var aviationView = new LinkedHashMap<String, Object>(bankView(aviation));
    aviationView.put(
        "midterms",
        List.of(
            Map.of(
                "id",
                "1",
                "title",
                "Course preparation",
                "description",
                "English + Magyar · Visual textbook and all original source exercises",
                "subject",
                bankView(aviation))));
    return List.of(publicView(), view, aviationView);
  }

  public Exercise exercise(String midtermId, String id) {
    return bank(midtermId).exercises().stream()
        .filter(e -> e.id().equals(id))
        .findFirst()
        .orElseThrow(hu.bmepilots.portal.common.error.ApiException::missing);
  }

  public Object publicView() {
    var view = new LinkedHashMap<String, Object>(bankView(subject));
    view.put(
        "midterms",
        List.of(
            Map.of(
                "id",
                "1",
                "title",
                "First midterm",
                "description",
                "Electrical circuits",
                "subject",
                bankView(subject)),
            Map.of(
                "id",
                "2",
                "title",
                "Second midterm",
                "description",
                "Measurements, statics, motion and springs",
                "subject",
                bankView(mechanics))));
    return view;
  }

  private Map<String, Object> bankView(Subject subject) {
    return Map.of(
        "id",
        subject.id(),
        "title",
        subject.title(),
        "version",
        subject.version(),
        "lessons",
        subject.lessons(),
        "exercises",
        subject.exercises().stream().map(Exercise::publicView).toList(),
        "papers",
        subject.papers() == null ? List.of() : subject.papers(),
        "modules",
        subject.modules() == null ? List.of() : subject.modules(),
        "mockCalculationIds",
        subject.mockCalculationIds() == null ? List.of() : subject.mockCalculationIds(),
        "retakeGuide",
        subject.retakeGuide() == null ? List.of() : subject.retakeGuide());
  }
}
