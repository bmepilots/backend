package hu.bmepilots.portal.study;

import static org.assertj.core.api.Assertions.*;

import java.util.*;
import org.junit.jupiter.api.Test;
import tools.jackson.databind.ObjectMapper;

class StudyRetakeTest {
  final StudyCatalog catalog = new StudyCatalog(new ObjectMapper());
  final StudyCatalog.Subject bank = catalog.bank("chemistry", "2");

  StudyRetakeTest() throws Exception {}

  double answer(String id, String field) {
    return Double.parseDouble(
        catalog.exercise("chemistry", "2", "chem-retake-" + id).fields().stream()
            .filter(f -> f.id().equals(field))
            .findFirst()
            .orElseThrow()
            .expected());
  }

  @Test
  void observedTheoryIsCompleteAndOriginalPapersHaveTheObservedBlueprint() {
    assertThat(bank.exercises()).hasSize(75);
    assertThat(bank.papers()).hasSize(5);
    for (String group : List.of("a", "b", "c", "d", "e")) {
      var questions =
          bank.exercises().stream()
              .filter(e -> e.id().matches("chem-retake-" + group + "-\\d+"))
              .toList();
      assertThat(questions).hasSize(13);
      assertThat(questions)
          .allSatisfy(
              e -> {
                assertThat(e.hu().prompt()).isNotBlank();
                assertThat(e.fields().getFirst().options())
                    .allSatisfy(o -> assertThat(o.length()).isLessThanOrEqualTo(256));
              });
    }
    for (var paper : bank.papers()) {
      var tasks =
          paper.exerciseIds().stream().map(id -> catalog.exercise("chemistry", "2", id)).toList();
      assertThat(
              tasks.stream()
                  .flatMap(e -> e.fields().stream())
                  .mapToInt(StudyCatalog.Field::weight)
                  .sum())
          .isEqualTo(40);
      assertThat(ChemistryRetakeRules.validMock(bank, paper.id(), tasks)).isTrue();
      assertThat(ChemistryRetakeRules.validMock(bank, null, tasks)).isFalse();
      assertThat(ChemistryRetakeRules.validMock(bank, paper.id(), tasks.subList(0, 14))).isFalse();
      var swapped = new ArrayList<>(tasks);
      Collections.swap(swapped, 13, 14);
      assertThat(ChemistryRetakeRules.validMock(bank, paper.id(), swapped)).isFalse();
    }
    assertThat(catalog.bank("chemistry", "1").exercises()).hasSize(216);
  }

  @Test
  void privateTranslationsDoNotLeakKeysOrWorkedSolutions() {
    String publicJson = new ObjectMapper().writeValueAsString(catalog.subjectsView());
    assertThat(publicJson).contains("titleHu", "retakeGuide", "Korábbi");
    assertThat(publicJson).doesNotContain("\"expected\"", "\"steps\"");
    for (var exercises : new ObjectMapper().readTree(publicJson).findValues("exercises"))
      assertThat(exercises.toString())
          .doesNotContain("\"expected\"", "\"explanation\"", "\"steps\"");
    assertThat(publicJson)
        .doesNotContain("The intended answer concerns the carbon and hydrogen in coal.");
  }

  @Test
  void scoringDistinguishesWrongBlankAndNumericAnswers() {
    assertThat(ChemistryRetakeRules.awarded(true, "A", "choice", 2)).isEqualTo(2);
    assertThat(ChemistryRetakeRules.awarded(false, "wrong", "choice", 2)).isEqualTo(-1);
    assertThat(ChemistryRetakeRules.awarded(false, "  ", "choice", 2)).isZero();
    assertThat(ChemistryRetakeRules.awarded(false, null, "choice", 2)).isZero();
    assertThat(ChemistryRetakeRules.awarded(false, "12", "numeric", 4)).isZero();
    assertThat(ChemistryRetakeRules.awarded(true, "12", "numeric", 4)).isEqualTo(4);
  }

  @Test
  void numericalKeysMatchIndependentPhysicalBalancesAndRejectCommonMistakes() {
    assertThat(answer("iron", "depth")).isCloseTo(9.2682715895, within(1e-9));
    assertThat(answer("cylinder", "pressure")).isCloseTo(21.288780815, within(1e-8));
    assertThat(answer("decay-two", "activity")).isEqualTo(200);
    assertThat(answer("decay-three", "activity")).isCloseTo(120, within(1e-10));
    assertThat(answer("gibbs", "gibbs")).isEqualTo(-7.5);
    for (String id : List.of("air-wet", "air-second")) {
      var e = catalog.exercise("chemistry", "2", "chem-retake-" + id);
      var v = e.visual().values();
      assertThat(v.values().stream().mapToDouble(Double::doubleValue).sum())
          .isCloseTo(100, within(1e-9));
      double oxygenUsed = v.get("co2") + v.get("water") / 2;
      assertThat(v.get("n2") * 21 / 79 - v.get("o2")).isCloseTo(oxygenUsed, within(1e-9));
      assertThat(answer(id, "lambda"))
          .isCloseTo((oxygenUsed + v.get("o2")) / oxygenUsed, within(1e-9));
      assertThat(answer(id, "excess")).isCloseTo(100 * v.get("o2") / oxygenUsed, within(1e-9));
    }
    var pressure = catalog.exercise("chemistry", "2", "chem-retake-cylinder").fields().getLast();
    assertThat(StudyGrader.correct(pressure, "90", Map.of())).isFalse();
    assertThat(StudyGrader.correct(pressure, "21,29 bar", Map.of())).isTrue();
    var depth = catalog.exercise("chemistry", "2", "chem-retake-iron").fields().getLast();
    assertThat(StudyGrader.correct(depth, "0.92676 mm/year", Map.of())).isFalse();
  }
}
