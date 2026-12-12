package hu.bmepilots.portal;

import static org.assertj.core.api.Assertions.*;

import hu.bmepilots.portal.study.StudyCatalog;
import java.net.*;
import java.net.http.*;
import java.util.*;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.*;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.security.crypto.password.PasswordEncoder;
import tools.jackson.databind.*;

@SpringBootTest(
    webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT,
    properties = {
      "spring.datasource.url=jdbc:mariadb://127.0.0.1:3308/bmepilots_test",
      "spring.datasource.username=bmepilots_test",
      "spring.datasource.password=${TEST_DB_PASSWORD}",
      "portal.bootstrap.email=integration-admin@example.test",
      "portal.bootstrap.password=Integration-admin-password-2026",
      "portal.mail.enabled=false",
      "portal.mail.storage=./target/test-attachments"
    })
class StudyIntegrationTest {
  @Value("${local.server.port}")
  int port;

  @Autowired ObjectMapper json;
  @Autowired JdbcClient db;
  @Autowired PasswordEncoder passwords;
  @Autowired StudyCatalog catalog;

  class Client {
    final HttpClient http =
        HttpClient.newBuilder()
            .cookieHandler(new CookieManager(null, CookiePolicy.ACCEPT_ALL))
            .build();
    String token;
    String id;

    HttpResponse<String> send(String method, String path, Object body, boolean csrf)
        throws Exception {
      if (csrf && token == null)
        token = json.readTree(send("GET", "/auth/csrf", null, false).body()).get("token").asText();
      var req = HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + "/api/v1" + path));
      if (csrf) req.header("X-CSRF-TOKEN", token);
      if (body != null) req.header("Content-Type", "application/json");
      return http.send(
          req.method(
                  method,
                  body == null
                      ? HttpRequest.BodyPublishers.noBody()
                      : HttpRequest.BodyPublishers.ofString(json.writeValueAsString(body)))
              .build(),
          HttpResponse.BodyHandlers.ofString());
    }

    JsonNode request(String method, String path, Object body, int status) throws Exception {
      var res = send(method, path, body, !method.equals("GET"));
      assertThat(res.statusCode()).as(res.body()).isEqualTo(status);
      return json.readTree(res.body());
    }
  }

  Client member() throws Exception {
    var c = new Client();
    c.id = UUID.randomUUID().toString();
    String email = "study-" + c.id + "@example.test";
    db.sql(
            "INSERT INTO users(id,email,email_normalized,display_name,password_hash,status) VALUES (?,?,?,?,?,'ACTIVE')")
        .params(
            c.id, email, email, "Study tester", passwords.encode("Study-integration-password-2026"))
        .update();
    db.sql("INSERT INTO user_roles(user_id,role_code) VALUES (?,'USER')").param(c.id).update();
    c.request(
        "POST",
        "/auth/login",
        Map.of("email", email, "password", "Study-integration-password-2026"),
        200);
    c.token = null;
    return c;
  }

  Map<String, Object> attempt(String mode, List<Map<String, Object>> submissions) {
    return new HashMap<>(
        Map.of(
            "requestId",
            UUID.randomUUID().toString(),
            "subjectId",
            catalog.subject().id(),
            "version",
            catalog.subject().version(),
            "mode",
            mode,
            "submissions",
            submissions));
  }

  Map<String, Object> submission(String id, Map<String, String> answers) {
    return Map.of("exerciseId", id, "answers", answers);
  }

  @Test
  void aviationFullPaperReadingOwnershipConcurrencyAndFigures() throws Exception {
    var c = member();
    var other = member();
    String subject = "basics-of-aviation-and-meteorology";
    var bank = catalog.bank(subject, "1");
    var paper = bank.papers().getFirst();
    var submissions =
        paper.exerciseIds().stream()
            .map(
                id -> {
                  var q = catalog.exercise(subject, "1", id);
                  return submission(id, Map.of("answer", q.fields().getFirst().expected()));
                })
            .toList();
    var body = attempt("MOCK", submissions);
    body.put("subjectId", subject);
    body.put("version", bank.version());
    body.put("paperId", paper.id());
    var result = c.request("POST", "/study/attempts", body, 200);
    assertThat(result.get("earned").asInt()).isEqualTo(88);
    assertThat(result.get("possible").asInt()).isEqualTo(88);
    assertThat(c.request("POST", "/study/attempts", body, 200)).isEqualTo(result);
    other.request("GET", "/study/attempts/" + result.get("id").asText(), null, 404);
    body.put("requestId", UUID.randomUUID().toString());
    body.put("submissions", submissions.subList(0, 87));
    c.request("POST", "/study/attempts", body, 400);
    var initial = c.request("GET", "/study/reading?subjectId=" + subject, null, 200);
    assertThat(initial.get("version").asInt()).isZero();
    String page = "av-foundations/0";
    var state =
        new HashMap<String, Object>(
            Map.of(
                "subjectId",
                subject,
                "version",
                0,
                "location",
                page,
                "pages",
                Map.of(
                    page,
                    Map.of(
                        "completed",
                        true,
                        "bookmarked",
                        true,
                        "note",
                        "My private note",
                        "reviewStage",
                        1,
                        "due",
                        "2027-01-01"))));
    var saved = c.request("PUT", "/study/reading", state, 200);
    assertThat(saved.get("version").asInt()).isEqualTo(1);
    assertThat(c.request("GET", "/study/reading?subjectId=" + subject, null, 200)).isEqualTo(saved);
    assertThat(
            other
                .request("GET", "/study/reading?subjectId=" + subject, null, 200)
                .get("pages")
                .size())
        .isZero();
    c.request("PUT", "/study/reading", state, 409);
    state.put("version", 1);
    state.put("location", "unknown-page");
    c.request("PUT", "/study/reading", state, 400);
    state.put("location", page);
    state.put(
        "pages",
        Map.of(
            page,
            Map.of(
                "completed",
                true,
                "bookmarked",
                true,
                "note",
                "x".repeat(4001),
                "reviewStage",
                1)));
    c.request("PUT", "/study/reading", state, 400);
    new Client().request("GET", "/study/reading?subjectId=" + subject, null, 401);
    new Client().request("GET", "/study/figures/figure1.png", null, 401);
    var figure = c.send("GET", "/study/figures/figure1.png", null, false);
    assertThat(figure.statusCode()).isEqualTo(200);
    assertThat(figure.headers().firstValue("Content-Type").orElse("")).startsWith("image/png");
    assertThat(figure.headers().firstValue("Cache-Control").orElse("")).contains("no-store");
    c.request("GET", "/study/figures/missing.png", null, 404);
    assertThat(other.send("PUT", "/study/reading", state, false).statusCode()).isEqualTo(403);
  }

  @Test
  void retakeScoresNegativeMarksAndPersistsBilingualPrivateSnapshots() throws Exception {
    var c = member();
    var bank = catalog.bank("chemistry", "2");
    var paper = bank.papers().getFirst();
    var submissions = new ArrayList<Map<String, Object>>();
    for (String id : paper.exerciseIds()) {
      var answers = new HashMap<String, String>();
      catalog
          .exercise("chemistry", "2", id)
          .fields()
          .forEach(f -> answers.put(f.id(), f.expected()));
      submissions.add(submission(id, answers));
    }
    // One wrong (-1), one blank (0), eleven correct (22), both calculations (14) = 35.
    submissions.set(
        0, submission(paper.exerciseIds().get(0), Map.of("choice", "Covalent bonding")));
    submissions.set(1, submission(paper.exerciseIds().get(1), Map.of()));
    var body = attempt("MOCK", submissions);
    body.put("subjectId", "chemistry");
    body.put("midtermId", "2");
    body.put("version", bank.version());
    body.put("paperId", paper.id());
    var result = c.request("POST", "/study/attempts", body, 200);
    assertThat(result.get("earned").asInt()).isEqualTo(35);
    assertThat(result.get("possible").asInt()).isEqualTo(40);
    assertThat(result.at("/exercises/0/fields/0/awarded").asInt()).isEqualTo(-1);
    assertThat(result.at("/exercises/0/fields/0/explanationHu").asText()).isNotBlank();
    assertThat(result.at("/exercises/0/question/hu/prompt").asText()).contains("kötéstípus");
    assertThat(c.request("POST", "/study/attempts", body, 200)).isEqualTo(result);
    assertThat(c.request("GET", "/study/attempts/" + result.get("id").asText(), null, 200))
        .isEqualTo(result);
    member().request("GET", "/study/attempts/" + result.get("id").asText(), null, 404);
    var progress = c.request("GET", "/study/progress?subjectId=chemistry&midtermId=2", null, 200);
    assertThat(progress.at("/total/attempts").asInt()).isEqualTo(1);
    assertThat(progress.at("/exercises/0/bestEarned").asInt()).isEqualTo(-1);
    assertThat(
            c.request("GET", "/study/progress?subjectId=chemistry&midtermId=1", null, 200)
                .at("/total/attempts")
                .asInt())
        .isZero();
    body.put("requestId", UUID.randomUUID().toString());
    body.put("submissions", submissions.subList(0, 14));
    c.request("POST", "/study/attempts", body, 400);
    body.put("submissions", submissions);
    body.remove("paperId");
    c.request("POST", "/study/attempts", body, 400);
  }

  @Test
  void chemistryMocksAndCheckpointsArePrivateReplaySafeAndSubjectScoped() throws Exception {
    var c = member();
    var bank = catalog.bank("chemistry", "1");
    for (int count : List.of(15, 20)) {
      var submissions = new ArrayList<Map<String, Object>>();
      for (int n = 1; n <= 12; n++)
        submissions.add(submission("chem-theory-" + n + "-1", Map.of()));
      for (int n = 1; n <= count - 12; n++)
        submissions.add(submission("chem-theory-" + n + "-2", Map.of()));
      submissions.add(
          submission(
              "chem-calc-7-lime", Map.of("dose", "154", "pure", "123.2", "commercial", "140")));
      var body = attempt("MOCK", submissions);
      body.put("subjectId", "chemistry");
      body.put("version", bank.version());
      var result = c.request("POST", "/study/attempts", body, 200);
      assertThat(result.get("earned").asInt()).isEqualTo(3);
      assertThat(result.get("possible").asInt()).isEqualTo(count + 3);
      assertThat(c.request("POST", "/study/attempts", body, 200)).isEqualTo(result);
      member().request("GET", "/study/attempts/" + result.get("id").asText(), null, 404);
      body.put("requestId", UUID.randomUUID().toString());
      body.put("submissions", submissions.subList(1, submissions.size()));
      c.request("POST", "/study/attempts", body, 400);
      body.put("submissions", submissions);
      body.put("paperId", "not-a-chemistry-paper");
      c.request("POST", "/study/attempts", body, 400);
    }
    var check =
        attempt(
            "PRACTICE",
            List.of(submission("chem-check-7-2", Map.of("select", "CaCl2 | MgSO4 | Ca(HCO3)2"))));
    check.put("subjectId", "chemistry");
    check.put("version", bank.version());
    var saved = c.request("POST", "/study/attempts", check, 200);
    assertThat(saved.get("earned").asInt()).isEqualTo(1);
    assertThat(c.request("POST", "/study/attempts", check, 200)).isEqualTo(saved);
    var progress = c.request("GET", "/study/progress?subjectId=chemistry&midtermId=1", null, 200);
    assertThat(progress.at("/total/attempts").asInt()).isEqualTo(3);
    for (var e : progress.get("exercises"))
      assertThat(java.time.Instant.parse(e.get("lastAttemptAt").asText())).isNotNull();
    assertThat(c.request("GET", "/study/progress", null, 200).at("/total/attempts").asInt())
        .isZero();
    assertThat(
            member()
                .request("GET", "/study/progress?subjectId=chemistry", null, 200)
                .get("exercises"))
        .isEmpty();
    check.put("subjectId", "basics-of-engineering");
    c.request("POST", "/study/attempts", check, 409);
    check.put("requestId", UUID.randomUUID().toString());
    check.put("version", catalog.subject().version());
    c.request("POST", "/study/attempts", check, 404);
  }

  @Test
  void secondMidtermPapersScore100AndRejectMixedOrIncompletePapers() throws Exception {
    var c = member();
    for (var paper : catalog.bank("2").papers()) {
      var submissions = new ArrayList<Map<String, Object>>();
      for (String id : paper.exerciseIds()) {
        var answers = new HashMap<String, String>();
        catalog.exercise("2", id).fields().forEach(f -> answers.put(f.id(), f.expected()));
        submissions.add(submission(id, answers));
      }
      var input = attempt("MOCK", submissions);
      input.put("midtermId", "2");
      input.put("version", catalog.bank("2").version());
      input.put("paperId", paper.id());
      var result = c.request("POST", "/study/attempts", input, 200);
      assertThat(result.get("earned").asInt()).isEqualTo(100);
      assertThat(result.get("possible").asInt()).isEqualTo(100);
      assertThat(c.request("POST", "/study/attempts", input, 200)).isEqualTo(result);
      var invalid = new HashMap<>(input);
      invalid.put("requestId", UUID.randomUUID().toString());
      invalid.put("paperId", "unknown");
      c.request("POST", "/study/attempts", invalid, 400);
      invalid.put("paperId", paper.id());
      invalid.put("submissions", submissions.subList(0, 3));
      c.request("POST", "/study/attempts", invalid, 400);
    }
    var progress = c.request("GET", "/study/progress?midtermId=2", null, 200);
    assertThat(progress.at("/total/attempts").asInt()).isEqualTo(3);
    assertThat(progress.get("exercises")).hasSize(12);
    assertThat(c.request("GET", "/study/progress", null, 200).at("/total/attempts").asInt())
        .isZero();
    assertThat(
            member()
                .request("GET", "/study/progress?midtermId=2", null, 200)
                .get("exercises")
                .isEmpty())
        .isTrue();
  }

  @Test
  void midtermsIsolateHistoryAndPartialWeightsWhileLegacyReplaysSurvive() throws Exception {
    var c = member();
    var first = attempt("PRACTICE", List.of(submission("r-series", Map.of())));
    var original = c.request("POST", "/study/attempts", first, 200);
    // Simulate the pre-contract-8 stored request (no midtermId or paperId).
    db.sql("UPDATE study_attempts SET request_json=? WHERE id=?")
        .params(json.writeValueAsString(first), original.get("id").asText())
        .update();
    assertThat(c.request("POST", "/study/attempts", first, 200)).isEqualTo(original);
    var second = attempt("PRACTICE", List.of(submission("m2-a-spring", Map.of("total", "6000"))));
    second.put("midtermId", "2");
    second.put("version", catalog.bank("2").version());
    var result = c.request("POST", "/study/attempts", second, 200);
    assertThat(result.get("earned").asInt()).isEqualTo(5);
    assertThat(result.get("possible").asInt()).isEqualTo(25);
    assertThat(c.request("GET", "/study/progress", null, 200).at("/total/attempts").asInt())
        .isEqualTo(1);
    var progress = c.request("GET", "/study/progress?midtermId=2", null, 200);
    assertThat(progress.at("/exercises/0/bestEarned").asInt()).isEqualTo(5);
    assertThat(progress.at("/recent/0/id")).isEqualTo(result.get("id"));
    member().request("GET", "/study/attempts/" + result.get("id").asText(), null, 404);
    second.put("midtermId", "1");
    c.request("POST", "/study/attempts", second, 409); // UUID replay with altered scope.
    second.put("requestId", UUID.randomUUID().toString());
    second.put("version", catalog.subject().version());
    c.request("POST", "/study/attempts", second, 404); // Cross-bank exercise.
    c.request("GET", "/study/progress?midtermId=3", null, 404);
    c.request("GET", "/study/progress?subjectId=unknown&midtermId=2", null, 404);
  }

  @Autowired javax.sql.DataSource dataSource;

  @Test
  void migrationBackfillsExistingRowsToFirstMidtermWithoutEditingResults() throws Exception {
    try (var connection = dataSource.getConnection();
        var statement = connection.createStatement()) {
      statement.execute(
          "CREATE TEMPORARY TABLE study_attempts (id VARCHAR(36), user_id VARCHAR(36), subject_id VARCHAR(80), created_at DATETIME, result_json LONGTEXT)");
      try {
        statement.execute(
            "INSERT INTO study_attempts VALUES ('old','member','basics-of-engineering',NOW(),'{\"earned\":3}')");
        var resource =
            new org.springframework.core.io.ClassPathResource(
                "db/migration/V13__study_midterms.sql");
        String sql;
        try (var stream = resource.getInputStream()) {
          sql = new String(stream.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8);
        }
        for (String command : sql.split(";")) if (!command.isBlank()) statement.execute(command);
        try (var row =
            statement.executeQuery(
                "SELECT midterm_id,result_json FROM study_attempts WHERE id='old'")) {
          assertThat(row.next()).isTrue();
          assertThat(row.getString(1)).isEqualTo("1");
          assertThat(row.getString(2)).isEqualTo("{\"earned\":3}");
        }
      } finally {
        statement.execute("DROP TEMPORARY TABLE study_attempts");
      }
    }
  }

  @Test
  void privateDurableGradingCsrfAndIdempotency() throws Exception {
    new Client().request("GET", "/study/subjects", null, 401);
    var c = member();
    var other = member();
    var publicBank = c.request("GET", "/study/subjects", null, 200).toString();
    assertThat(publicBank).doesNotContain("\"expected\"", "\"steps\"");
    var input =
        attempt(
            "PRACTICE",
            List.of(submission("dc-current-divider", Map.of("I1", "20 mA", "I2", "20 mA"))));
    assertThat(c.send("POST", "/study/attempts", input, false).statusCode()).isEqualTo(403);
    var result = c.request("POST", "/study/attempts", input, 200);
    assertThat(result.get("earned").asInt()).isEqualTo(1);
    assertThat(result.get("possible").asInt()).isEqualTo(3);
    assertThat(result.at("/exercises/0/question/title").asText())
        .isEqualTo("Sharing a current source");
    assertThat(c.request("POST", "/study/attempts", input, 200)).isEqualTo(result);
    assertThat(c.request("GET", "/study/attempts/" + result.get("id").asText(), null, 200))
        .isEqualTo(result);
    other.request("GET", "/study/attempts/" + result.get("id").asText(), null, 404);
    assertThat(other.request("GET", "/study/progress", null, 200).at("/total/attempts").asInt())
        .isZero();
    assertThat(c.request("GET", "/study/progress", null, 200).at("/total/attempts").asInt())
        .isEqualTo(1);
    assertThat(
            db.sql(
                    "SELECT COUNT(*) FROM audit_log WHERE action='STUDY_ATTEMPT_SUBMITTED' AND actor_user_id=?")
                .param(c.id)
                .query(Integer.class)
                .single())
        .isEqualTo(1);
    input.put("mode", "MOCK");
    c.request("POST", "/study/attempts", input, 409);
    db.sql("UPDATE users SET status='SUSPENDED' WHERE id=?").param(c.id).update();
    c.request("GET", "/study/subjects", null, 401);
  }

  @Test
  void progressKeepsBestScoresBeyondRecentHistoryAndUsesExplicitUtcDates() throws Exception {
    var c = member();
    var answers = new HashMap<String, String>();
    catalog.exercise("r-series").fields().forEach(f -> answers.put(f.id(), f.expected()));
    var first = attempt("PRACTICE", List.of(submission("r-series", answers)));
    var saved = c.request("POST", "/study/attempts", first, 200);
    c.request("POST", "/study/attempts", first, 200); // Idempotent replay does not add progress.
    db.sql("UPDATE study_attempts SET created_at='2026-01-01 10:30:00' WHERE id=?")
        .param(saved.get("id").asText())
        .update();
    for (int i = 0; i < 21; i++)
      c.request(
          "POST",
          "/study/attempts",
          attempt("PRACTICE", List.of(submission("r-series", Map.of()))),
          200);
    var progress = c.request("GET", "/study/progress", null, 200);
    assertThat(progress.get("recent").size()).isEqualTo(20);
    assertThat(progress.at("/exercises/0/exerciseId").asText()).isEqualTo("r-series");
    assertThat(progress.at("/exercises/0/attempts").asInt()).isEqualTo(22);
    assertThat(progress.at("/exercises/0/bestEarned")).isEqualTo(saved.get("earned"));
    assertThat(progress.at("/exercises/0/possible")).isEqualTo(saved.get("possible"));
    assertThat(progress.at("/recent/0/createdAt").isTextual()).isTrue();
    assertThat(java.time.Instant.parse(progress.at("/recent/0/createdAt").asText())).isNotNull();
    assertThat(progress.at("/recent/0/created_at").asText()).doesNotEndWith("Z");
    assertThat(member().request("GET", "/study/progress", null, 200).get("exercises").isEmpty())
        .isTrue();
    db.sql("UPDATE study_attempts SET catalog_version='previous-version' WHERE user_id=?")
        .param(c.id)
        .update();
    assertThat(c.request("GET", "/study/progress", null, 200).get("exercises").isEmpty()).isTrue();
    assertThat(c.request("GET", "/study/progress", null, 200).get("recent").size()).isEqualTo(20);
  }

  @Test
  void validMockAndUntrustedPayloads() throws Exception {
    var c = member();
    var submissions = new ArrayList<Map<String, Object>>();
    for (String id :
        List.of("theory-ohm", "theory-kcl", "theory-norton", "r-bridge", "eq-node", "sp-clamped")) {
      var answers = new HashMap<String, String>();
      catalog.exercise(id).fields().forEach(f -> answers.put(f.id(), f.expected()));
      submissions.add(submission(id, answers));
    }
    var body = attempt("MOCK", submissions);
    var result = c.request("POST", "/study/attempts", body, 200);
    assertThat(result.get("earned")).isEqualTo(result.get("possible"));
    var progress = c.request("GET", "/study/progress", null, 200);
    assertThat(progress.get("exercises").size()).isEqualTo(6);
    for (var exercise : progress.get("exercises")) {
      assertThat(exercise.get("bestEarned")).isEqualTo(exercise.get("possible"));
      assertThat(exercise.get("attempts").asInt()).isEqualTo(1);
    }
    var invalid = attempt("MOCK", List.of(submission("r-series", Map.of())));
    c.request("POST", "/study/attempts", invalid, 400);
    invalid = attempt("PRACTICE", List.of(submission("r-series", Map.of("unknown", "42"))));
    c.request("POST", "/study/attempts", invalid, 400);
    invalid = attempt("PRACTICE", List.of(submission("r-series", Map.of("Req", "x".repeat(257)))));
    c.request("POST", "/study/attempts", invalid, 400);
    invalid = attempt("PRACTICE", List.of(submission("r-series", Map.of("Req", "630"))));
    invalid.put("version", "outdated");
    c.request("POST", "/study/attempts", invalid, 409);
    invalid.put("version", catalog.subject().version());
    invalid.put("subjectId", "another-subject");
    c.request("POST", "/study/attempts", invalid, 404);
    invalid =
        attempt(
            "PRACTICE",
            List.of(
                submission(
                    "eq-node",
                    Map.of("kcl", "I1=I2+I3", "loop", "U2=Vs-U1", "parallel", "2*U3=2*U2"))));
    assertThat(c.request("POST", "/study/attempts", invalid, 200).get("earned").asInt())
        .isEqualTo(3);
  }
}
