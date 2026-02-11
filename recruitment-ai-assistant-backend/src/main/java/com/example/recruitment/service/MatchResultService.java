package com.example.recruitment.service;

import com.example.recruitment.model.MatchResult;
import com.example.recruitment.repository.MatchResultRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Optional;

@Service
public class MatchResultService {

    @Autowired
    private MatchResultRepository matchResultRepository;

    public MatchResult saveMatchResult(MatchResult matchResult) {
        return matchResultRepository.save(matchResult);
    }

    public Optional<MatchResult> getMatchResultById(Long id) {
        return matchResultRepository.findById(id);
    }

    public List<MatchResult> getMatchResultsByResumeId(Long resumeId) {
        return matchResultRepository.findByResumeId(resumeId);
    }

    public List<MatchResult> getAllMatchResults() {
        return matchResultRepository.findAll();
    }

    public void deleteMatchResult(Long id) {
        matchResultRepository.deleteById(id);
    }
}