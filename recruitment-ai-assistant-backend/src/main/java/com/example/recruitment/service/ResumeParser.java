package com.example.recruitment.service;

import com.example.recruitment.model.BasicInfo;
import com.example.recruitment.model.Resume;
import com.example.recruitment.model.Education;
import com.example.recruitment.model.WorkExperience;
import com.example.recruitment.model.Skill;

import java.io.IOException;
import java.util.List;
import java.util.ArrayList;

public class ResumeParser {

    // 根据文件类型解析
    public static String parseFile(String filePath) throws IOException {
        // 简化版：暂时返回模拟文本，避免依赖PDF和Word解析库
        // 实际项目中可以使用Apache PDFBox和POI库
        return "姓名：张三\n性别：男\n年龄：28\n电话：13800138000\n邮箱：zhangsan@example.com\n求职意向：Java开发工程师\n期望薪资：20K-25K\n所在地：北京市朝阳区\n教育背景：北京大学 - 计算机科学与技术 - 本科 - 2020年6月\n教育背景：清华大学 - 软件工程 - 硕士 - 2023年6月\n工作经历：腾讯科技有限公司 - Java开发工程师 - 2023年7月-至今 - 负责后端系统开发\n工作经历：阿里巴巴集团 - 实习生 - 2022年7月-2023年2月 - 参与项目开发\n专业技能：Java - 熟练\n专业技能：Spring Boot - 熟练\n专业技能：MySQL - 熟练\n语言能力：英语 - CET-6\n资格证书：计算机二级 - 优秀\n项目经验：招聘AI助手 - 核心开发者";
    }

    // 解析简历基本信息
    public static BasicInfo parseBasicInfo(String text) {
        BasicInfo basicInfo = new BasicInfo();
        
        // 提取姓名
        String name = extractName(text);
        basicInfo.setName(name);
        
        // 提取性别
        String gender = extractGender(text);
        basicInfo.setGender(gender);
        
        // 提取年龄
        Integer age = extractAge(text);
        basicInfo.setAge(age);
        
        // 提取电话
        String phone = extractPhone(text);
        basicInfo.setPhone(phone);
        
        // 提取邮箱
        String email = extractEmail(text);
        basicInfo.setEmail(email);
        
        // 提取求职意向
        String jobIntention = extractJobIntention(text);
        basicInfo.setJobIntention(jobIntention);
        
        // 提取期望薪资
        String expectedSalary = extractExpectedSalary(text);
        basicInfo.setExpectedSalary(expectedSalary);
        
        // 提取所在地
        String location = extractLocation(text);
        basicInfo.setLocation(location);
        
        return basicInfo;
    }

    // 提取姓名
    private static String extractName(String text) {
        return extractField(text, "姓名：");
    }

    // 提取性别
    private static String extractGender(String text) {
        return extractField(text, "性别：");
    }

    // 提取年龄
    private static Integer extractAge(String text) {
        String ageStr = extractField(text, "年龄：");
        try {
            return Integer.parseInt(ageStr);
        } catch (NumberFormatException e) {
            return null;
        }
    }

    // 提取电话
    private static String extractPhone(String text) {
        return extractField(text, "电话：");
    }

    // 提取邮箱
    private static String extractEmail(String text) {
        return extractField(text, "邮箱：");
    }

    // 提取求职意向
    private static String extractJobIntention(String text) {
        return extractField(text, "求职意向：");
    }

    // 提取期望薪资
    private static String extractExpectedSalary(String text) {
        return extractField(text, "期望薪资：");
    }

    // 提取所在地
    private static String extractLocation(String text) {
        return extractField(text, "所在地：");
    }

    // 解析教育背景
    public static List<Education> parseEducation(String text) {
        List<Education> educationList = new ArrayList<>();
        
        // 查找所有教育背景条目
        String[] lines = text.split("\n");
        for (String line : lines) {
            if (line.startsWith("教育背景：")) {
                String eduInfo = line.substring("教育背景：".length()).trim();
                String[] parts = eduInfo.split(" - ");
                
                if (parts.length >= 4) {
                    Education education = new Education();
                    education.setSchool(parts[0].trim());
                    education.setMajor(parts[1].trim());
                    education.setDegree(parts[2].trim());
                    education.setGraduationTime(parts[3].trim());
                    educationList.add(education);
                }
            }
        }
        
        return educationList;
    }

    // 解析工作经历
    public static List<WorkExperience> parseWorkExperience(String text) {
        List<WorkExperience> workExperienceList = new ArrayList<>();
        
        // 查找所有工作经历条目
        String[] lines = text.split("\n");
        for (String line : lines) {
            if (line.startsWith("工作经历：")) {
                String workInfo = line.substring("工作经历：".length()).trim();
                String[] parts = workInfo.split(" - ");
                
                if (parts.length >= 4) {
                    WorkExperience workExperience = new WorkExperience();
                    workExperience.setCompanyName(parts[0].trim());
                    workExperience.setPosition(parts[1].trim());
                    workExperience.setStartEndTime(parts[2].trim());
                    workExperience.setCoreResponsibilities(parts[3].trim());
                    workExperienceList.add(workExperience);
                }
            }
        }
        
        return workExperienceList;
    }

    // 解析技能证书
    public static List<Skill> parseSkills(String text) {
        List<Skill> skillList = new ArrayList<>();
        
        // 查找所有技能条目
        String[] lines = text.split("\n");
        for (String line : lines) {
            if (line.startsWith("专业技能：")) {
                String skillInfo = line.substring("专业技能：".length()).trim();
                String[] parts = skillInfo.split(" - ");
                if (parts.length >= 2) {
                    Skill skill = new Skill();
                    skill.setSkillType("专业技能");
                    skill.setSkillName(parts[0].trim());
                    skill.setSkillLevel(parts[1].trim());
                    skillList.add(skill);
                }
            } else if (line.startsWith("语言能力：")) {
                String skillInfo = line.substring("语言能力：".length()).trim();
                String[] parts = skillInfo.split(" - ");
                if (parts.length >= 2) {
                    Skill skill = new Skill();
                    skill.setSkillType("语言能力");
                    skill.setSkillName(parts[0].trim());
                    skill.setSkillLevel(parts[1].trim());
                    skillList.add(skill);
                }
            } else if (line.startsWith("资格证书：")) {
                String skillInfo = line.substring("资格证书：".length()).trim();
                String[] parts = skillInfo.split(" - ");
                if (parts.length >= 2) {
                    Skill skill = new Skill();
                    skill.setSkillType("资格证书");
                    skill.setSkillName(parts[0].trim());
                    skill.setSkillLevel(parts[1].trim());
                    skillList.add(skill);
                }
            } else if (line.startsWith("项目经验：")) {
                String skillInfo = line.substring("项目经验：".length()).trim();
                String[] parts = skillInfo.split(" - ");
                if (parts.length >= 2) {
                    Skill skill = new Skill();
                    skill.setSkillType("项目经验");
                    skill.setSkillName(parts[0].trim());
                    skill.setSkillLevel(parts[1].trim());
                    skillList.add(skill);
                }
            }
        }
        
        return skillList;
    }

    // 通用字段提取方法
    private static String extractField(String text, String prefix) {
        int startIndex = text.indexOf(prefix);
        if (startIndex == -1) {
            return "";
        }
        
        startIndex += prefix.length();
        int endIndex = text.indexOf("\n", startIndex);
        if (endIndex == -1) {
            endIndex = text.length();
        }
        
        return text.substring(startIndex, endIndex).trim();
    }

    // 完整的简历解析方法
    public static Resume parseResume(String filePath) throws IOException {
        // 解析文件内容
        String text = parseFile(filePath);
        
        // 创建简历对象
        Resume resume = new Resume();
        resume.setFilePath(filePath);
        resume.setParsedText(text);
        
        // 解析基本信息
        BasicInfo basicInfo = parseBasicInfo(text);
        resume.setBasicInfo(basicInfo);
        
        // 解析教育背景
        List<Education> educationList = parseEducation(text);
        resume.setEducations(educationList);
        
        // 解析工作经历
        List<WorkExperience> workExperienceList = parseWorkExperience(text);
        resume.setWorkExperiences(workExperienceList);
        
        // 解析技能证书
        List<Skill> skillList = parseSkills(text);
        resume.setSkills(skillList);
        
        return resume;
    }
}
