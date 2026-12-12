package hu.bmepilots.portal.study;

import static org.assertj.core.api.Assertions.*;

import java.util.*;
import org.junit.jupiter.api.Test;
import tools.jackson.databind.ObjectMapper;

class StudyChemistryTest {
  final StudyCatalog catalog = new StudyCatalog(new ObjectMapper());
  final StudyCatalog.Subject bank = catalog.bank("chemistry", "1");

  StudyChemistryTest() throws Exception {}

  StudyCatalog.Field field(String id, String field) {
    return catalog.exercise("chemistry", "1", id).fields().stream()
        .filter(f -> f.id().equals(field))
        .findFirst()
        .orElseThrow();
  }

  double answer(String id, String field) {
    return Double.parseDouble(field(id, field).expected());
  }

  @Test
  void completeCurriculumKeepsOldBanksAndOmitsExerciseKeys() {
    assertThat(catalog.subject().exercises()).hasSize(38);
    assertThat(catalog.bank("2").exercises()).hasSize(36);
    assertThat(bank.modules()).hasSize(12);
    assertThat(bank.exercises()).hasSize(216);
    assertThat(bank.mockCalculationIds()).hasSize(24);
    assertThat(bank.modules().stream().map(StudyCatalog.LearningModule::id))
        .doesNotHaveDuplicates();
    for (var m : bank.modules()) {
      assertThat(m.sections()).hasSize(4);
      assertThat(m.sections().stream().filter(s -> s.checkId() != null)).hasSize(2);
      assertThat(m.worked().walkthrough()).isNotEmpty();
    }
    String publicJson = new ObjectMapper().writeValueAsString(catalog.subjectsView());
    assertThat(publicJson).doesNotContain("\"expected\"", "\"steps\"");
    // Textbook checks have public gated teaching feedback; scored exercise keys remain private.
    for (var exercises : new ObjectMapper().readTree(publicJson).findValues("exercises"))
      assertThat(exercises.toString())
          .doesNotContain("\"expected\"", "\"explanation\"", "\"steps\"");
    assertThat(publicJson).contains("walkthrough", "Chemistry midterm");
    assertThatThrownBy(() -> catalog.bank("chemistry", "3")).isInstanceOf(RuntimeException.class);
    assertThatThrownBy(() -> catalog.exercise("basics-of-engineering", "1", "chem-theory-1-1"))
        .isInstanceOf(RuntimeException.class);
  }

  @Test
  void revisedLecturesLinkTypesetFormulasQuickChecksAndSourceCalculations() {
    for (var m : bank.modules()) {
      assertThat(m.practiceIds()).isNotEmpty();
      assertThat(m.sections()).allSatisfy(s -> assertThat(s.formulaTex()).isNotBlank());
      var embedded = m.sections().stream().flatMap(s -> s.exerciseIds().stream()).toList();
      assertThat(embedded).hasSize(2);
      assertThat(embedded.getFirst()).startsWith("chem-abcd-");
      assertThat(embedded.getLast()).startsWith("chem-quick-");
      for (var id : m.practiceIds())
        assertThat(catalog.exercise("chemistry", "1", id).topic()).isEqualTo(m.title());
    }
    assertThat(bank.modules().getLast().source()).contains("retained", "not included");
    assertThat(answer("chem-calc-new-gas-pressure", "pressure"))
        .isCloseTo(12.7289783387, within(1e-7));
    assertThat(answer("chem-calc-new-boiler", "coal")).isCloseTo(526.99862745, within(1e-7));
    assertThat(answer("chem-calc-new-bernoulli", "pressure")).isEqualTo(92900);
    assertThat(answer("chem-calc-new-excess-air", "excess")).isCloseTo(9.964724746, within(1e-8));
    assertThat(answer("chem-slide-7-lime-new", "daily")).isEqualTo(140);
    assertThat(answer("chem-slide-3-gibbs", "glycine")).isEqualTo(-22);
    double x = answer("chem-slide-4-ice", "x");
    assertThat(4 * x * x / (1 - x)).isCloseTo(0.00463, within(1e-12));
    double clean = answer("chem-slide-10-wash", "clean");
    double reject = answer("chem-slide-10-wash", "reject");
    assertThat(clean + reject).isCloseTo(1000, within(1e-9));
    assertThat(.10 * clean + .65 * reject).isCloseTo(250, within(1e-9));
    assertThat(StudyGrader.correct(field("chem-calc-new-gas-pressure", "pressure"), "50", Map.of()))
        .isFalse();
    assertThat(StudyGrader.correct(field("chem-calc-new-boiler", "coal"), "527 kg", Map.of()))
        .isTrue();
  }

  @Test
  void intermediateAbcdSetHasSixtyUnambiguousKeysAcrossTwelveLectures() {
    var questions = bank.exercises().stream().filter(e -> e.id().startsWith("chem-abcd-")).toList();
    assertThat(questions).hasSize(60);
    assertThat(questions.stream().map(StudyCatalog.Exercise::title)).doesNotHaveDuplicates();
    for (var module : bank.modules())
      assertThat(questions.stream().filter(e -> e.topic().equals(module.title()))).hasSize(5);
    for (var e : questions) {
      assertThat(e.difficulty()).isEqualTo("Developing");
      assertThat(ChemistryRules.theory(e)).isFalse();
      assertThat(e.fields()).hasSize(1);
      var f = e.fields().getFirst();
      assertThat(f.kind()).isEqualTo("choice");
      assertThat(f.options()).hasSize(4).doesNotHaveDuplicates().contains(f.expected());
      for (String option : f.options())
        assertThat(StudyGrader.correct(f, option, Map.of())).isEqualTo(option.equals(f.expected()));
      assertThat(f.explanation()).hasSizeGreaterThan(60);
    }
  }

  @Test
  void variedChecksRejectNearMissesAndMaliciousInput() {
    var order = field("chem-check-7-1", "order");
    assertThat(
            StudyGrader.correct(
                order,
                "Coagulation > Flocculation > Sedimentation > Filtration > Final disinfection",
                Map.of()))
        .isTrue();
    assertThat(
            StudyGrader.correct(
                order,
                "Flocculation > Coagulation > Sedimentation > Filtration > Final disinfection",
                Map.of()))
        .isFalse();
    assertThat(StudyGrader.correct(order, "Coagulation > Flocculation", Map.of())).isFalse();
    var multi = field("chem-check-7-2", "select");
    assertThat(StudyGrader.correct(multi, "MgSO4 | CaCl2 | Ca(HCO3)2", Map.of())).isTrue();
    assertThat(StudyGrader.correct(multi, "MgSO4 | CaCl2 | Ca(HCO3)2 | NaCl", Map.of())).isFalse();
    assertThat(StudyGrader.correct(multi, "MgSO4 | CaCl2 | Ca(HCO3)2 | MgSO4", Map.of())).isFalse();
    assertThat(StudyGrader.correct(field("chem-check-2-2", "surface"), " ADHESION ", Map.of()))
        .isTrue();
    assertThat(StudyGrader.correct(field("chem-check-2-2", "surface"), "cohesion", Map.of()))
        .isFalse();
    assertThat(StudyGrader.correct(field("chem-calc-7-hardness", "total"), "168 mg/L", Map.of()))
        .isTrue();
    assertThat(StudyGrader.correct(field("chem-calc-7-hardness", "total"), "168 g/L", Map.of()))
        .isFalse();
    assertThat(
            StudyGrader.correct(
                field("chem-calc-7-hardness", "total"), "${process.exit()}", Map.of()))
        .isFalse();
  }

  @Test
  void goldenChemistryValuesAndPhysicalConservation() {
    assertThat(answer("chem-calc-3-1", "molar")).isCloseTo(-2219.9, within(1e-8));
    assertThat(answer("chem-calc-3-1", "heat")).isCloseTo(12.58732139, within(1e-7));
    double x = answer("chem-calc-4-ice", "x");
    assertThat(x).isBetween(0d, .5);
    assertThat(4 * x * x / (.5 - x)).isCloseTo(.0200, within(1e-10));
    assertThat(answer("chem-calc-4-ice", "no2")).isEqualTo(2 * x);
    assertThat(answer("chem-calc-4-ice", "n2o4") + x).isCloseTo(.5, within(1e-12));
    assertThat(answer("chem-calc-5-1", "lhv")).isEqualTo(23530);
    assertThat(answer("chem-calc-6-1", "vi")).isEqualTo(70);
    assertThat(answer("chem-calc-7-lime", "commercial")).isEqualTo(140);
    assertThat(answer("chem-calc-8-1", "charge")).isEqualTo(7200);
    assertThat(answer("chem-calc-8-1", "actual")).isCloseTo(2.37114577, within(1e-7));
    assertThat(answer("chem-calc-9-rate", "thickness")).isCloseTo(2.17865285, within(1e-7));
    assertThat(answer("chem-calc-10-wash", "clean") + answer("chem-calc-10-wash", "reject"))
        .isEqualTo(1500);
    assertThat(
            .08 * answer("chem-calc-10-wash", "clean")
                + .68 * answer("chem-calc-10-wash", "reject"))
        .isEqualTo(360);
    assertThat(answer("chem-calc-10-watergas", "total")).isEqualTo(5378.4);
    assertThat(answer("chem-calc-12-1", "core")).isEqualTo(30);
    assertThat(answer("chem-calc-12-1", "thrust")).isEqualTo(18000);
  }

  List<StudyCatalog.Exercise> paper(int count) {
    var out = new ArrayList<StudyCatalog.Exercise>();
    for (int n = 1; n <= 12; n++)
      out.add(catalog.exercise("chemistry", "1", "chem-theory-" + n + "-1"));
    for (int n = 1; n <= count - 12; n++)
      out.add(catalog.exercise("chemistry", "1", "chem-theory-" + n + "-2"));
    out.add(catalog.exercise("chemistry", "1", "chem-calc-10-wash"));
    return out;
  }

  @Test
  void mocksEnforceCountCoverageAndOneFinalCalculation() {
    assertThat(ChemistryRules.validMock(bank, paper(15))).isTrue();
    assertThat(ChemistryRules.validMock(bank, paper(20))).isTrue();
    var bad = paper(15);
    bad.set(0, bad.get(1));
    assertThat(ChemistryRules.validMock(bank, bad)).isFalse();
    bad = paper(15);
    bad.removeFirst();
    assertThat(ChemistryRules.validMock(bank, bad)).isFalse();
    bad = paper(15);
    Collections.swap(bad, 0, bad.size() - 1);
    assertThat(ChemistryRules.validMock(bank, bad)).isFalse();
    bad = paper(15);
    bad.set(bad.size() - 1, catalog.exercise("chemistry", "1", "chem-calc-11-1"));
    assertThat(ChemistryRules.validMock(bank, bad)).isFalse();
  }
}
