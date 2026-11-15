package hu.bmepilots.portal.study;

import static org.assertj.core.api.Assertions.*;

import java.util.*;
import org.junit.jupiter.api.Test;
import tools.jackson.databind.ObjectMapper;

class StudyMechanicsTest {
  private final StudyCatalog catalog = new StudyCatalog(new ObjectMapper());

  StudyMechanicsTest() throws Exception {}

  private double answer(String exercise, String field) {
    return Double.parseDouble(
        catalog.exercise("2", "m2-" + exercise).fields().stream()
            .filter(f -> f.id().equals(field))
            .findFirst()
            .orElseThrow()
            .expected());
  }

  @Test
  void preservesFirstBankAndProvidesWeightedCompletePapersWithoutPublicKeys() {
    assertThat(catalog.subject().exercises()).hasSize(38);
    assertThat(catalog.bank("2").exercises()).hasSize(36);
    assertThat(
            catalog.bank("2").exercises().stream()
                .filter(e -> e.difficulty().equals("Challenge"))
                .count())
        .isGreaterThanOrEqualTo(10);
    assertThat(catalog.bank("2").papers()).hasSize(3);
    for (var paper : catalog.bank("2").papers()) {
      assertThat(paper.exerciseIds()).hasSize(4).doesNotHaveDuplicates();
      for (String id : paper.exerciseIds())
        assertThat(
                catalog.exercise("2", id).fields().stream()
                    .mapToInt(StudyCatalog.Field::weight)
                    .sum())
            .isEqualTo(25);
    }
    String publicJson = new ObjectMapper().writeValueAsString(catalog.publicView());
    assertThat(publicJson).doesNotContain("\"expected\"", "\"explanation\"", "\"steps\"");
    assertThat(publicJson).contains("Second midterm", "mechanics-c");
    for (var e : catalog.bank("2").exercises()) {
      var ids = e.fields().stream().map(StudyCatalog.Field::id).toList();
      if (e.visual() != null)
        for (var chart : e.visual().charts())
          for (var p : chart.points()) {
            if (p.field() != null) assertThat(ids).contains(p.field());
            if (p.xField() != null) assertThat(ids).contains(p.xField());
            if (p.field() != null) assertThat(p.y()).isNull();
          }
    }
  }

  @Test
  void histogramBoundariesAndAreasMatchIndependentCounting() {
    // A: [18,19), [19,20), [20,21], including the final endpoint.
    assertThat(answer("a-measure", "n1")).isEqualTo(6);
    assertThat(answer("a-measure", "n2")).isEqualTo(6);
    assertThat(answer("a-measure", "n3")).isEqualTo(3);
    assertThat(answer("a-measure", "mean")).isCloseTo(288.8 / 15, within(1e-9));
    // B: both occurrences of 24.5 go in the second bin; 25.5 is included in the last.
    assertThat(answer("b-measure", "n1")).isEqualTo(2);
    assertThat(answer("b-measure", "n2")).isEqualTo(4);
    assertThat(answer("b-measure", "n3")).isEqualTo(9);
    for (String letter : List.of("a", "b", "c")) {
      double width = letter.equals("a") ? 1 : .5;
      assertThat(
              width
                  * (answer(letter + "-measure", "d1")
                      + answer(letter + "-measure", "d2")
                      + answer(letter + "-measure", "d3")))
          .isCloseTo(1, within(1e-9));
    }
    assertThat(answer("density", "probability")).isCloseTo(1d / 3, within(1e-9));
  }

  @Test
  void staticsAndMotionHaveIndependentGoldenValuesAndPhysicalBalance() {
    assertThat(answer("a-beam", "ax")).isEqualTo(-80);
    assertThat(answer("a-beam", "ay")).isEqualTo(45);
    assertThat(answer("a-beam", "by")).isEqualTo(15);
    assertThat(answer("a-beam", "n1")).isEqualTo(80);
    assertThat(answer("a-beam", "m1")).isEqualTo(45);
    assertThat(answer("c-beam", "ay")).isEqualTo(950);
    assertThat(answer("c-beam", "by")).isEqualTo(550);
    assertThat(answer("c-beam", "v2")).isEqualTo(50);
    assertThat(answer("c-beam", "m2")).isEqualTo(1100);
    assertThat(answer("a-motion", "a1")).isEqualTo(1.25);
    assertThat(answer("a-motion", "s1")).isEqualTo(90);
    assertThat(answer("a-motion", "t2")).isEqualTo(28);
    assertThat(answer("a-motion", "tb")).isEqualTo(9);
    assertThat(answer("a-motion", "total")).isEqualTo(37);
    assertThat(answer("a-motion", "ab")).isCloseTo(-10d / 9, within(1e-9));
    // 0.5*15*12 + 15*16 + 0.5*(15+5)*9 = 420 m.
    assertThat(
            answer("a-motion", "s1") + answer("a-motion", "cruise") + 10 * answer("a-motion", "tb"))
        .isEqualTo(420);
    assertThat(answer("b-motion", "total")).isEqualTo(45.5);
    assertThat(answer("c-motion", "total")).isEqualTo(56);
    assertThat(answer("bending-stress", "stress")).isEqualTo(27.5);
  }

  @Test
  void springNetworksAndEnergyAreConsistent() {
    assertThat(answer("a-spring", "k1")).isEqualTo(4000);
    assertThat(answer("a-spring", "k2")).isEqualTo(2000);
    assertThat(answer("a-spring", "work")).isEqualTo(.432);
    assertThat(answer("b-spring", "k1")).isEqualTo(8000);
    assertThat(answer("b-spring", "k2")).isCloseTo(8000d / 3, within(1e-8));
    assertThat(answer("b-spring", "f1")).isEqualTo(48);
    assertThat(answer("c-spring", "total")).isEqualTo(3000);
    assertThat(answer("c-spring", "k1")).isEqualTo(4000);
    assertThat(answer("c-spring", "k2")).isEqualTo(2000);
    assertThat(answer("c-spring", "f1")).isEqualTo(60);
    assertThat(answer("c-spring", "work")).isEqualTo(1.35);
    double x = answer("drop", "x");
    assertThat(500 * x * x).isCloseTo(196.2 * (.1 + x), within(1e-7));
    assertThat(answer("oscillator", "omega")).isEqualTo(20);
    assertThat(answer("regression", "prediction")).isEqualTo(7.5);
  }

  @Test
  void compoundUnitsKeepDimensionsAndLegacyPrefixes() {
    for (var pair :
        List.of(
            new String[] {"1.25 m/s^2", "1.25", "m/s2"},
            new String[] {"1,25 m/s²", "1.25", "m/s2"},
            new String[] {"36 km/h", "10", "m/s"},
            new String[] {"0.3 kg*m2", "0.3", "kgm2"},
            new String[] {"2 kN", "2000", "N"})) {
      var f = new StudyCatalog.Field("x", "Value", "numeric", pair[2], List.of(), pair[1], "");
      assertThat(StudyGrader.correct(f, pair[0], Map.of())).as(pair[0]).isTrue();
    }
    var length = new StudyCatalog.Field("x", "Length", "numeric", "mm", List.of(), "1", "");
    assertThat(StudyGrader.correct(length, "1 m*m", Map.of())).isFalse();
    assertThat(StudyGrader.correct(length, "1 m^m", Map.of())).isFalse();
    var f = new StudyCatalog.Field("x", "Acceleration", "numeric", "m/s2", List.of(), "1.25", "");
    for (String invalid :
        List.of("1.25 m/s", "1.25 km/s2", "1.25 NaN", "1e999 m/s2", "1.25;alert(1)"))
      assertThat(StudyGrader.correct(f, invalid, Map.of())).as(invalid).isFalse();
  }
}
