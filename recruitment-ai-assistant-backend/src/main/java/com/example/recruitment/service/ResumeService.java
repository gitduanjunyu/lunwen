package com.example.recruitment.service;

import com.example.recruitment.model.Resume;
import com.example.recruitment.repository.ResumeRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Optional;

@Service
public class ResumeService {

    @Autowired
    private ResumeRepository resumeRepository;

    public Resume saveResume(Resume resume) {
        return resumeRepository.save(resume);
    }

    public Optional<Resume> getResumeById(Long id) {
        return resumeRepository.findById(id);
    }

    public List<Resume> getAllResumes() {
        return resumeRepository.findAll();
    }

    public void deleteResume(Long id) {
        resumeRepository.deleteById(id);
    }
}