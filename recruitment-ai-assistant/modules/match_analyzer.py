import re
import jieba
import numpy as np
from typing import Dict, List, Any

class MatchAnalyzer:
    """
    人岗匹配度分析模块
    分析简历与职位描述的匹配度
    """
    
    def analyze_match(self, resume_info: Dict[str, Any], resume_text: str, job_description: str) -> Dict[str, Any]:
        """
        分析简历与职位描述的匹配度
        
        Args:
            resume_info: 提取的简历信息
            resume_text: 简历原文
            job_description: 职位描述
            
        Returns:
            dict: 匹配度分析结果
        """
        # 提取职位要求关键词
        job_keywords = self._extract_job_keywords(job_description)
        
        # 提取简历关键词
        resume_keywords = self._extract_resume_keywords(resume_info, resume_text)
        
        # 计算匹配度得分
        match_score = self._calculate_match_score(job_keywords, resume_keywords)
        
        # 分析优势
        strengths = self._analyze_strengths(job_keywords, resume_keywords)
        
        # 分析劣势
        weaknesses = self._analyze_weaknesses(job_keywords, resume_keywords)
        
        # 分析技能匹配情况
        skill_match = self._analyze_skill_match(resume_info.get("技能证书", []), job_description)
        
        # 生成分析结果
        result = {
            "match_score": round(match_score, 1),
            "strengths": strengths,
            "weaknesses": weaknesses,
            "skill_match": skill_match,
            "job_keywords": job_keywords,
            "resume_keywords": resume_keywords
        }
        
        return result
    
    def _extract_job_keywords(self, job_description: str) -> Dict[str, List[str]]:
        """
        提取职位描述关键词
        """
        keywords = {
            "skills": [],      # 技能要求
            "experience": [],  # 经验要求
            "education": [],   # 学历要求
            "certifications": [],  # 证书要求
            "responsibilities": []  # 职责要求
        }
        
        # 提取技能关键词
        skill_patterns = [
            r'技能要求[：:][\s\S]*?(?=经验要求|学历要求|职责|$)',
            r'Skills[：:][\s\S]*?(?=Experience|Education|Responsibilities|$)',
            r'熟练[掌握|使用][\s\S]*?[,，]',
            r'熟悉[\s\S]*?[,，]',
            r'精通[\s\S]*?[,，]'
        ]
        
        for pattern in skill_patterns:
            matches = re.finditer(pattern, job_description)
            for match in matches:
                text = match.group(0)
                # 提取技能词
                skill_words = re.findall(r'[a-zA-Z0-9+#]+|[一-龥]{2,}', text)
                keywords["skills"].extend(skill_words)
        
        # 提取经验要求
        exp_patterns = [
            r'经验要求[：:][\s\S]*?(?=技能要求|学历要求|职责|$)',
            r'Experience[：:][\s\S]*?(?=Skills|Education|Responsibilities|$)',
            r'(\d+年以上|\d+年经验|\d+年相关经验)'
        ]
        
        for pattern in exp_patterns:
            matches = re.finditer(pattern, job_description)
            for match in matches:
                keywords["experience"].append(match.group(0))
        
        # 提取学历要求
        edu_patterns = [
            r'学历要求[：:][\s\S]*?(?=技能要求|经验要求|职责|$)',
            r'Education[：:][\s\S]*?(?=Skills|Experience|Responsibilities|$)',
            r'(本科及以上|硕士及以上|博士|专科及以上|大专及以上)'
        ]
        
        for pattern in edu_patterns:
            matches = re.finditer(pattern, job_description)
            for match in matches:
                keywords["education"].append(match.group(0))
        
        # 提取证书要求
        cert_patterns = [
            r'证书要求[：:][\s\S]*?(?=技能要求|经验要求|学历要求|$)',
            r'Certifications[：:][\s\S]*?(?=Skills|Experience|Education|$)',
            r'(\w+证书|\w+资格证|\w+认证)'
        ]
        
        for pattern in cert_patterns:
            matches = re.finditer(pattern, job_description)
            for match in matches:
                keywords["certifications"].append(match.group(0))
        
        # 提取职责要求
        resp_patterns = [
            r'职责[：:][\s\S]*?(?=技能要求|经验要求|学历要求|$)',
            r'Responsibilities[：:][\s\S]*?(?=Skills|Experience|Education|$)'
        ]
        
        for pattern in resp_patterns:
            matches = re.finditer(pattern, job_description)
            for match in matches:
                text = match.group(0)
                # 提取职责关键词
                resp_words = re.findall(r'[a-zA-Z0-9+#]+|[一-龥]{2,}', text)
                keywords["responsibilities"].extend(resp_words)
        
        # 去重
        for key in keywords:
            keywords[key] = list(set(keywords[key]))
        
        return keywords
    
    def _extract_resume_keywords(self, resume_info: Dict[str, Any], resume_text: str) -> Dict[str, List[str]]:
        """
        提取简历关键词
        """
        keywords = {
            "skills": [],
            "experience": [],
            "education": [],
            "certifications": [],
            "responsibilities": []
        }
        
        # 提取技能
        skills = resume_info.get("技能证书", [])
        keywords["skills"].extend(skills)
        
        # 提取工作经验
        work_experience = resume_info.get("工作经历", [])
        for exp in work_experience:
            # 提取公司
            if exp.get("公司"):
                keywords["experience"].append(exp["公司"])
            # 提取职位
            if exp.get("职位"):
                keywords["experience"].append(exp["职位"])
            # 提取职责
            if exp.get("职责"):
                keywords["responsibilities"].extend(exp["职责"])
        
        # 提取教育背景
        education = resume_info.get("教育背景", [])
        for edu in education:
            if edu.get("学校"):
                keywords["education"].append(edu["学校"])
            if edu.get("学历"):
                keywords["education"].append(edu["学历"])
        
        # 提取证书
        certs = resume_info.get("技能证书", [])
        for cert in certs:
            if "证书" in cert or "认证" in cert or "资格" in cert:
                keywords["certifications"].append(cert)
        
        # 从原文中提取更多关键词
        words = jieba.cut(resume_text)
        for word in words:
            if len(word) >= 2:
                # 根据词频和上下文判断关键词
                if word in resume_text and resume_text.count(word) >= 2:
                    if any(keyword in word for keyword in ["技术", "技能", "经验", "项目"]):
                        keywords["skills"].append(word)
        
        # 去重
        for key in keywords:
            keywords[key] = list(set(keywords[key]))
        
        return keywords
    
    def _calculate_match_score(self, job_keywords: Dict[str, List[str]], resume_keywords: Dict[str, List[str]]) -> float:
        """
        计算匹配度得分
        """
        total_score = 0
        category_weights = {
            "skills": 0.3,          # 技能占30%
            "experience": 0.25,      # 经验占25%
            "education": 0.2,        # 学历占20%
            "certifications": 0.15,  # 证书占15%
            "responsibilities": 0.1  # 职责占10%
        }
        
        for category, weight in category_weights.items():
            job_terms = job_keywords.get(category, [])
            resume_terms = resume_keywords.get(category, [])
            
            if not job_terms:
                # 如果职位描述中没有该类要求，默认满分
                category_score = 100
            else:
                # 计算匹配度
                match_count = 0
                for term in job_terms:
                    # 简单匹配：检查简历关键词中是否包含职位要求关键词
                    for resume_term in resume_terms:
                        if term in resume_term or resume_term in term:
                            match_count += 1
                            break
                
                category_score = (match_count / len(job_terms)) * 100 if job_terms else 100
            
            total_score += category_score * weight
        
        return total_score
    
    def _analyze_strengths(self, job_keywords: Dict[str, List[str]], resume_keywords: Dict[str, List[str]]) -> List[str]:
        """
        分析优势
        """
        strengths = []
        
        # 分析技能优势
        skill_matches = []
        for skill in job_keywords.get("skills", []):
            for resume_skill in resume_keywords.get("skills", []):
                if skill in resume_skill or resume_skill in skill:
                    skill_matches.append(skill)
                    break
        
        if skill_matches:
            strengths.append(f"具备职位要求的核心技能：{', '.join(skill_matches[:3])}")
        
        # 分析经验优势
        experience_matches = []
        for exp in job_keywords.get("experience", []):
            for resume_exp in resume_keywords.get("experience", []):
                if exp in resume_exp or resume_exp in exp:
                    experience_matches.append(resume_exp)
                    break
        
        if experience_matches:
            strengths.append(f"拥有相关工作经验：{', '.join(experience_matches[:2])}")
        
        # 分析教育优势
        edu_matches = []
        for edu in job_keywords.get("education", []):
            for resume_edu in resume_keywords.get("education", []):
                if edu in resume_edu or resume_edu in edu:
                    edu_matches.append(resume_edu)
                    break
        
        if edu_matches:
            strengths.append(f"学历背景符合要求：{', '.join(edu_matches[:2])}")
        
        return strengths
    
    def _analyze_weaknesses(self, job_keywords: Dict[str, List[str]], resume_keywords: Dict[str, List[str]]) -> List[str]:
        """
        分析劣势
        """
        weaknesses = []
        
        # 分析技能劣势
        skill_gaps = []
        for skill in job_keywords.get("skills", []):
            match_found = False
            for resume_skill in resume_keywords.get("skills", []):
                if skill in resume_skill or resume_skill in skill:
                    match_found = True
                    break
            if not match_found:
                skill_gaps.append(skill)
        
        if skill_gaps:
            weaknesses.append(f"缺少以下技能：{', '.join(skill_gaps[:3])}")
        
        # 分析经验劣势
        exp_gaps = []
        for exp in job_keywords.get("experience", []):
            match_found = False
            for resume_exp in resume_keywords.get("experience", []):
                if exp in resume_exp or resume_exp in exp:
                    match_found = True
                    break
            if not match_found:
                exp_gaps.append(exp)
        
        if exp_gaps:
            weaknesses.append(f"缺少相关工作经验：{', '.join(exp_gaps[:2])}")
        
        # 分析证书劣势
        cert_gaps = []
        for cert in job_keywords.get("certifications", []):
            match_found = False
            for resume_cert in resume_keywords.get("certifications", []):
                if cert in resume_cert or resume_cert in cert:
                    match_found = True
                    break
            if not match_found:
                cert_gaps.append(cert)
        
        if cert_gaps:
            weaknesses.append(f"缺少以下证书：{', '.join(cert_gaps[:2])}")
        
        return weaknesses
    
    def _analyze_skill_match(self, resume_skills: List[str], job_description: str) -> Dict[str, float]:
        """
        分析技能匹配情况
        """
        skill_match = {}
        
        # 常见技能列表
        common_skills = [
            "Python", "Java", "JavaScript", "HTML", "CSS", "React", "Vue",
            "Node.js", "MySQL", "PostgreSQL", "MongoDB", "Git", "Linux",
            "英语", "CET4", "CET6", "PMP", "Scrum"
        ]
        
        for skill in common_skills:
            # 检查技能是否在职位描述中
            if skill in job_description:
                # 检查技能是否在简历中
                if any(skill in resume_skill for resume_skill in resume_skills):
                    skill_match[skill] = 100.0
                else:
                    skill_match[skill] = 0.0
        
        return skill_match
