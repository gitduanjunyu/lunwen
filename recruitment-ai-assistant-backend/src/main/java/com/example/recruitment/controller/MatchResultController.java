package com.example.recruitment.controller;

import com.example.recruitment.model.MatchResult;
import com.example.recruitment.model.Resume;
import com.example.recruitment.service.MatchResultService;
import com.example.recruitment.service.ResumeService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Optional;

@RestController
@RequestMapping("/match-results")
public class MatchResultController {

    @Autowired
    private MatchResultService matchResultService;

    @Autowired
    private ResumeService resumeService;

    @PostMapping
    public ResponseEntity<MatchResult> createMatchResult(@RequestBody MatchResult matchResult) {
        // 验证简历是否存在
        Optional<Resume> resume = resumeService.getResumeById(matchResult.getResume().getId());
        if (!resume.isPresent()) {
            return ResponseEntity.badRequest().build();
        }

        // 保存匹配结果
        MatchResult savedMatchResult = matchResultService.saveMatchResult(matchResult);
        return ResponseEntity.status(HttpStatus.CREATED).body(savedMatchResult);
    }

    @GetMapping("/{id}")
    public ResponseEntity<MatchResult> getMatchResult(@PathVariable Long id) {
        Optional<MatchResult> matchResult = matchResultService.getMatchResultById(id);
        return matchResult.map(ResponseEntity::ok).orElseGet(() -> ResponseEntity.notFound().build());
    }

    @GetMapping("/resume/{resumeId}")
    public ResponseEntity<List<MatchResult>> getMatchResultsByResume(@PathVariable Long resumeId) {
        List<MatchResult> matchResults = matchResultService.getMatchResultsByResumeId(resumeId);
        return ResponseEntity.ok(matchResults);
    }

    @GetMapping
    public ResponseEntity<List<MatchResult>> getAllMatchResults() {
        List<MatchResult> matchResults = matchResultService.getAllMatchResults();
        return ResponseEntity.ok(matchResults);
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteMatchResult(@PathVariable Long id) {
        matchResultService.deleteMatchResult(id);
        return ResponseEntity.noContent().build();
    }
}