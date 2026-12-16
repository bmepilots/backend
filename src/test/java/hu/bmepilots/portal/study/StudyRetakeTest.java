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
    assertThat(bank.exercises()).hasSize(103);
    assertThat(bank.papers()).hasSize(6);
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
  void lectureCalculationsPreserveSourceGivensAndGradingAndCoverAllModules() {
    var first = catalog.bank("chemistry", "1");
    for (var module : first.modules()) {
      assertThat(module.practiceIds()).isNotEmpty();
      for (var id : module.practiceIds()) {
        var source = catalog.exercise("chemistry", "1", id);
        var task =
            catalog.exercise("chemistry", "2", id.replaceFirst("^chem-", "chem-retake-review-"));
        assertThat(task.prompt()).isEqualTo(source.prompt());
        assertThat(task.hu().prompt()).isNotBlank();
        assertThat(task.fields())
            .extracting(f -> List.of(f.id(), f.unit(), f.expected()))
            .containsExactlyElementsOf(
                source.fields().stream()
                    .map(f -> List.of(f.id(), f.unit(), f.expected()))
                    .toList());
      }
    }
  }

  @Test
  void newPaperSeparatesPurityAndGibbsFromEnthalpy() {
    var paper =
        bank.papers().stream().filter(p -> p.id().equals("retake-f")).findFirst().orElseThrow();
    assertThat(paper.exerciseIds()).endsWith("chem-retake-lime-purity", "chem-retake-methanol-g");
    assertThat(answer("lime-purity", "dose")).isEqualTo(224);
    assertThat(answer("lime-purity", "pure")).isEqualTo(448);
    assertThat(answer("lime-purity", "commercial") * 0.8).isEqualTo(448);
    assertThat(answer("methanol-g", "reaction")).isEqualTo(-25.1);
    assertThat(answer("methanol-h", "reaction")).isEqualTo(-91.0);
    var deltaG = catalog.exercise("chemistry", "2", "chem-retake-methanol-g").fields().getLast();
    assertThat(StudyGrader.correct(deltaG, "-25,1 kJ/mol", Map.of())).isTrue();
    assertThat(StudyGrader.correct(deltaG, "-91", Map.of())).isFalse();
    assertThat(StudyGrader.correct(deltaG, "25.1", Map.of())).isFalse();
  }

  @Test
  void everyCalculationHasMatchingBilingualDerivationSteps() {
    var calculations =
        bank.exercises().stream()
            .filter(e -> e.fields().getFirst().kind().equals("numeric"))
            .toList();
    assertThat(calculations).hasSize(38);
    for (var task : calculations) {
      assertThat(task.steps()).as(task.id()).hasSizeGreaterThanOrEqualTo(3);
      assertThat(task.hu().steps()).hasSameSizeAs(task.steps());
      for (int i = 0; i < task.steps().size(); i++) {
        String en = task.steps().get(i);
        String hu = task.hu().steps().get(i);
        assertThat(hu).isNotBlank().isNotEqualTo(en);
        int formula = en.indexOf("\\(");
        if (formula >= 0) {
          assertThat(formula).isPositive();
          assertThat(hu).endsWith(en.substring(formula));
        }
      }
    }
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
