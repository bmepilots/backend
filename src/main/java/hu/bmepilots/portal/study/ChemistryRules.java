package hu.bmepilots.portal.study;

import java.util.*;

/** Chemistry format is reported, not an official paper or marking scheme. */
final class ChemistryRules {
  private ChemistryRules() {}

  static boolean theory(StudyCatalog.Exercise e) {
    return e.id().startsWith("chem-theory-")
        && e.fields().size() == 1
        && e.fields().getFirst().kind().equals("choice");
  }

  static boolean validMock(StudyCatalog.Subject bank, List<StudyCatalog.Exercise> exercises) {
    if (exercises.size() != 16 && exercises.size() != 21) return false;
    if (exercises.stream().map(StudyCatalog.Exercise::id).distinct().count() != exercises.size())
      return false;
    var theory = exercises.subList(0, exercises.size() - 1);
    // Each lecture appears at least once; no topic dominates a randomized paper.
    return theory.stream().allMatch(ChemistryRules::theory)
        && theory.stream().map(StudyCatalog.Exercise::topic).distinct().count() == 12
        && bank.modules().stream()
            .allMatch(m -> theory.stream().filter(e -> e.topic().equals(m.title())).count() <= 2)
        && bank.mockCalculationIds().contains(exercises.getLast().id());
  }

  static void validateCatalog(StudyCatalog.Subject bank) {
    if (bank.modules() == null
        || bank.modules().size() != 12
        || bank.mockCalculationIds().isEmpty())
      throw new IllegalStateException("Incomplete chemistry curriculum");
    var ids = bank.exercises().stream().map(StudyCatalog.Exercise::id).toList();
    for (var module : bank.modules()) {
      if (module.sections().size() < 3
          || bank.exercises().stream()
                  .filter(e -> theory(e) && e.topic().equals(module.title()))
                  .count()
              < 4) throw new IllegalStateException("Incomplete chemistry module: " + module.id());
      var linked = new ArrayList<String>(module.practiceIds());
      for (var section : module.sections()) {
        if (section.checkId() != null && !ids.contains(section.checkId()))
          throw new IllegalStateException("Unknown chemistry checkpoint");
        if (section.formulaTex() == null || section.formulaTex().isBlank())
          throw new IllegalStateException("Missing chemistry formula");
        linked.addAll(section.exerciseIds());
      }
      if (module.practiceIds().isEmpty() || new HashSet<>(linked).size() != linked.size())
        throw new IllegalStateException("Incomplete chemistry practice links");
      for (String id : linked)
        if (bank.exercises().stream()
            .noneMatch(e -> e.id().equals(id) && e.topic().equals(module.title())))
          throw new IllegalStateException("Unknown or cross-topic chemistry exercise: " + id);
    }
    for (String id : bank.mockCalculationIds()) {
      var e = bank.exercises().stream().filter(x -> x.id().equals(id)).findFirst().orElseThrow();
      if (!id.startsWith("chem-calc-")
          || e.fields().size() < 2
          || e.fields().stream().anyMatch(f -> !f.kind().equals("numeric")))
        throw new IllegalStateException("Invalid chemistry calculation");
    }
  }
}
