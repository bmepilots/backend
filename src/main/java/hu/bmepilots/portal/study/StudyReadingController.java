package hu.bmepilots.portal.study;

import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1/study/reading")
public class StudyReadingController {
  private final StudyReadingService service;

  public StudyReadingController(StudyReadingService service) {
    this.service = service;
  }

  @GetMapping
  Object get(@RequestParam String subjectId) {
    return service.get(subjectId);
  }

  @PutMapping
  Object save(@Valid @RequestBody StudyReadingService.State state) {
    return service.save(state);
  }
}
