package hu.bmepilots.portal.study;

import java.util.*;

/** Observed 13 + 2 blueprint, restricted to the separate chemistry retake scope. */
final class ChemistryRetakeRules {
  private ChemistryRetakeRules() {}

  static int awarded(boolean correct, String answer, String kind, int weight) {
    if (correct) return weight;
    return "choice".equals(kind) && answer != null && !answer.isBlank() ? -1 : 0;
  }

  static boolean validMock(
      StudyCatalog.Subject bank, String paperId, List<StudyCatalog.Exercise> exercises) {
    return bank.papers().stream()
        .anyMatch(
            p ->
                p.id().equals(paperId)
                    && p.exerciseIds()
                        .equals(exercises.stream().map(StudyCatalog.Exercise::id).toList()));
  }

  static void validateCatalog(StudyCatalog.Subject bank) {
    for (var e : bank.exercises()) {
      if (e.hu() == null
          || e.source() == null
          || e.hu().fields().size() != e.fields().size()
          || e.hu().steps().isEmpty())
        throw new IllegalStateException("Missing retake translation: " + e.id());
      for (int i = 0; i < e.fields().size(); i++) {
        var f = e.fields().get(i);
        var hu = e.hu().fields().get(i);
        if (!f.id().equals(hu.id())
            || f.options().size() != hu.options().size()
            || hu.explanation().isBlank())
          throw new IllegalStateException("Invalid translation: " + e.id());
        if (f.kind().equals("choice")
            && (e.fields().size() != 1
                || f.weight() != 2
                || f.options().size() != 4
                || new HashSet<>(f.options()).size() != 4
                || new HashSet<>(hu.options()).size() != 4
                || !f.options().contains(f.expected())))
          throw new IllegalStateException("Invalid retake choice: " + e.id());
      }
    }
    for (var p : bank.papers()) {
      if (p.exerciseIds().size() != 15 || new HashSet<>(p.exerciseIds()).size() != 15)
        throw new IllegalStateException("Invalid retake paper: " + p.id());
      for (int i = 0; i < 15; i++) {
        String id = p.exerciseIds().get(i);
        var e = bank.exercises().stream().filter(x -> x.id().equals(id)).findFirst().orElseThrow();
        if (i < 13
            ? e.fields().size() != 1 || !e.fields().getFirst().kind().equals("choice")
            : e.fields().stream().anyMatch(f -> !f.kind().equals("numeric"))
                || e.fields().stream().mapToInt(StudyCatalog.Field::weight).sum()
                    != (i == 13 ? 8 : 6))
          throw new IllegalStateException("Invalid retake blueprint: " + p.id());
      }
    }
  }
}
