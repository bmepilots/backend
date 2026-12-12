package hu.bmepilots.portal.study;

import jakarta.validation.Valid;
import java.util.Set;
import org.springframework.core.io.ClassPathResource;
import org.springframework.http.CacheControl;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1/study")
public class StudyController {
  private final StudyCatalog catalog;
  private final StudyService service;

  public StudyController(StudyCatalog catalog, StudyService service) {
    this.catalog = catalog;
    this.service = service;
  }

  @GetMapping("/subjects")
  Object subjects() {
    return catalog.subjectsView();
  }

  @GetMapping("/figures/{name}")
  ResponseEntity<ClassPathResource> figure(@PathVariable String name) {
    if (!Set.of("figure1.png", "figure2.png", "figure3.png", "figure4.png", "afm.png")
        .contains(name)) throw hu.bmepilots.portal.common.error.ApiException.missing();
    return ResponseEntity.ok()
        .cacheControl(CacheControl.noStore())
        .contentType(MediaType.IMAGE_PNG)
        .body(new ClassPathResource("study/figures/" + name));
  }

  @GetMapping("/progress")
  Object progress(
      @RequestParam(defaultValue = "basics-of-engineering") String subjectId,
      @RequestParam(defaultValue = "1") String midtermId) {
    return service.progress(subjectId, midtermId);
  }

  @PostMapping("/attempts")
  Object submit(@Valid @RequestBody StudyService.Attempt attempt) {
    return service.submit(attempt);
  }

  @GetMapping("/attempts/{id}")
  Object result(@PathVariable String id) {
    return service.result(id);
  }
}
