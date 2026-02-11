package com.example.recruitment.model;

import jakarta.persistence.*;
import lombok.Data;
import lombok.NoArgsConstructor;
import lombok.AllArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name = "work_experience")
public class WorkExperience {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "company_name")
    private String companyName;

    @Column(name = "position")
    private String position;

    @Column(name = "work_years")
    private String workYears;

    @Column(name = "start_end_time")
    private String startEndTime;

    @Column(name = "core_responsibilities", columnDefinition = "TEXT")
    private String coreResponsibilities;

    @Column(name = "work_achievements", columnDefinition = "TEXT")
    private String workAchievements;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "resume_id")
    private Resume resume;
}