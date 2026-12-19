package hu.bmepilots.portal.study;

import static org.assertj.core.api.Assertions.*;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.*;
import org.junit.jupiter.api.Test;
import org.springframework.core.io.ClassPathResource;
import tools.jackson.databind.ObjectMapper;

class StudyAviationTest {
  final ObjectMapper json = new ObjectMapper();
  final StudyCatalog catalog = new StudyCatalog(json);
  final StudyCatalog.Subject bank = catalog.bank("basics-of-aviation-and-meteorology", "1");

  StudyAviationTest() throws Exception {}

  @Test
  void allSourceSetsAreCompleteAndEveryTaskHasALearningRoute() throws Exception {
    assertThat(bank.exercises()).hasSize(120);
    assertThat(bank.papers().stream().map(p -> p.exerciseIds().size()).toList())
        .containsExactly(88, 13, 15, 4);
    var linked =
        bank.modules().stream()
            .flatMap(m -> m.practiceIds().stream())
            .collect(java.util.stream.Collectors.toSet());
    assertThat(linked)
        .containsAll(bank.exercises().stream().map(StudyCatalog.Exercise::id).toList());
    assertThat(bank.modules()).hasSize(16);
    assertThat(bank.modules().stream().mapToInt(m -> m.sections().size()).sum()).isEqualTo(96);
    for (var m : bank.modules())
      for (var s : m.sections()) {
        assertThat(s.paragraphs()).isNotEmpty();
        assertThat(s.recall()).isNotBlank();
        assertThat(s.modelAnswer()).isNotBlank();
      }
    for (var p : bank.papers()) assertThat(p.exerciseIds()).doesNotHaveDuplicates();
  }

  @Test
  void translationPreservesNavigationAndKeepsSolutionsPrivate() {
    for (var module : bank.modules()) {
      assertThat(module.titleHu()).isNotBlank();
      assertThat(module.sectionsHu()).hasSameSizeAs(module.sections());
      for (int i = 0; i < module.sections().size(); i++) {
        var en = module.sections().get(i);
        var hu = module.sectionsHu().get(i);
        assertThat(hu.diagram()).isEqualTo(en.diagram());
        assertThat(hu.exerciseIds()).isEqualTo(en.exerciseIds());
        assertThat(hu.paragraphs()).isNotEmpty().doesNotContain("");
        assertThat(hu.modelAnswer()).isNotBlank();
        if (en.check() != null) {
          var check = hu.check();
          assertThat(check.kind()).isEqualTo(en.check().kind());
          assertThat(check.options()).hasSameSizeAs(en.check().options());
          if (check.options().isEmpty()) assertThat(check.answer()).isEqualTo(en.check().answer());
          else
            assertThat(
                    Arrays.stream(check.answer().split(" > "))
                        .map(check.options()::indexOf)
                        .toList())
                .isEqualTo(
                    Arrays.stream(en.check().answer().split(" > "))
                        .map(en.check().options()::indexOf)
                        .toList());
        }
      }
    }
    for (var task : bank.exercises()) {
      var hu = task.hu();
      assertThat(hu.prompt()).isNotBlank();
      assertThat(hu.steps()).isNotEmpty();
      assertThat(hu.fields()).hasSameSizeAs(task.fields());
      for (int i = 0; i < task.fields().size(); i++) {
        assertThat(hu.fields().get(i).id()).isEqualTo(task.fields().get(i).id());
        assertThat(hu.fields().get(i).options())
            .hasSameSizeAs(task.fields().get(i).options())
            .doesNotHaveDuplicates();
      }
      assertThat(json.writeValueAsString(task.publicView().hu()))
          .doesNotContain("\"steps\"", "\"expected\"", "\"explanation\"");
    }
    assertThat(bank.papers()).allSatisfy(p -> assertThat(p.titleHu()).isNotBlank());
  }

  @Test
  void sourceWordingAndChoiceOrderMatchReviewedManifest() throws Exception {
    var manifest =
        json.readTree(new ClassPathResource("aviation-source-fidelity.json").getInputStream());
    for (var q : bank.exercises()) {
      String snapshot =
          json.writeValueAsString(
              List.of(q.prompt(), q.fields().stream().map(StudyCatalog.Field::options).toList()));
      String hash =
          HexFormat.of()
              .formatHex(
                  MessageDigest.getInstance("SHA-256")
                      .digest(snapshot.getBytes(StandardCharsets.UTF_8)));
      assertThat(hash).as(q.id()).isEqualTo(manifest.get(q.id()).asText());
    }
  }

  @Test
  void alternativeSourceConventionsAreBoundedAndOpenResponsesAreNotFalselyGraded() {
    var f = catalog.exercise(bank.id(), "1", "av-pof-15").fields().get(1);
    assertThat(StudyGrader.correct(f, "86.05", Map.of())).isTrue();
    assertThat(StudyGrader.correct(f, "87,8 m/s", Map.of())).isTrue();
    assertThat(StudyGrader.correct(f, "8605", Map.of())).isFalse();
    assertThat(StudyGrader.correct(f, "NaN", Map.of())).isFalse();
    var open = catalog.exercise(bank.id(), "1", "av-pof-01").fields().getFirst();
    assertThat(open.weight()).isZero();
    assertThat(StudyGrader.correct(open, open.expected(), Map.of())).isFalse();
    // Independent physical checks protect against a plausible-looking but wrong answer key.
    assertThat(
            Double.parseDouble(
                catalog.exercise(bank.id(), "1", "av-practical-01").fields().getFirst().expected()))
        .isCloseTo(100 * Math.sqrt(.9), within(1e-5));
    assertThat(
            Double.parseDouble(
                catalog.exercise(bank.id(), "1", "av-practical-05").fields().getFirst().expected()))
        .isEqualTo(500 + (1020 - 999) * 30);
    double t = 288.15 - .0065 * 5000;
    double p = 101325 * Math.pow(t / 288.15, 9.80665 / (287.053 * .0065));
    double density = p / (287.053 * t);
    assertThat(density).isBetween(.735, .737);
    assertThat(Math.sqrt(2 * 1000 * 9.81 / (density * 12 * .3))).isCloseTo(86.05, within(.1));
  }

  @Test
  void publicExamQuestionsOmitKeysAndPrivateFigureAssetsExist() throws Exception {
    var publicQuestion = catalog.exercise(bank.id(), "1", "av-met-54").publicView();
    var tree = json.readTree(json.writeValueAsString(publicQuestion));
    assertThat(tree.has("steps")).isFalse();
    assertThat(tree.get("fields").get(0).has("expected")).isFalse();
    assertThat(tree.get("fields").get(0).has("explanation")).isFalse();
    for (String file :
        List.of("figure1.png", "figure2.png", "figure3.png", "figure4.png", "afm.png"))
      assertThat(new ClassPathResource("study/figures/" + file).exists()).isTrue();
  }
}
