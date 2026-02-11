import re
import jieba
import numpy as np
from typing import Dict, List, Any
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class EnhancedMatchAnalyzer:
    """
    增强版人岗匹配分析模块
    构建科学合理的人岗匹配度分析机制
    """
    
    def __init__(self):
        """
        初始化匹配分析器
        """
        # 匹配维度权重
        self.match_dimensions = {
            'skills': {
                'name': '技能匹配',
                'weight': 0.35,
                'description': '评估简历中技能与职位要求技能的匹配程度'
            },
            'experience': {
                'name': '经验匹配',
                'weight': 0.25,
                'description': '评估工作经验与职位要求的匹配程度'
            },
            'education': {
                'name': '学历匹配',
                'weight': 0.15,
                'description': '评估教育背景与职位要求的匹配程度'
            },
            'certifications': {
                'name': '证书匹配',
                'weight': 0.1,
                'description': '评估资格证书与职位要求的匹配程度'
            },
            'responsibilities': {
                'name': '职责匹配',
                'weight': 0.15,
                'description': '评估工作职责与职位要求的匹配程度'
            }
        }
        
        # 常见职位技能要求映射
        self.position_skills = {
            '前端开发': ['HTML', 'CSS', 'JavaScript', 'React', 'Vue', 'Node.js', 'Git', '前端框架'],
            '后端开发': ['Java', 'Python', 'C++', 'MySQL', 'PostgreSQL', 'Linux', 'Docker', 'Spring'],
            '数据分析师': ['Python', 'SQL', 'Excel', 'Tableau', '统计学', '机器学习', '数据分析'],
            '产品经理': ['需求分析', '项目管理', '用户研究', '原型设计', '数据分析', '产品规划'],
            'UI设计师': ['Photoshop', 'Illustrator', 'Figma', 'Sketch', '用户体验', '交互设计', '视觉设计'],
            '销售': ['沟通能力', '销售技巧', '客户关系', '市场拓展', '谈判技巧', '业绩达成'],
            '人力资源': ['招聘', '培训', '薪酬福利', '绩效管理', '员工关系', 'HR系统']
        }
        
        # 学历层次映射
        self.education_levels = {
            '小学': 1,
            '初中': 2,
            '高中': 3,
            '中专': 4,
            '大专': 5,
            '本科': 6,
            '硕士': 7,
            '博士': 8
        }
    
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
        if not resume_info or not job_description:
            raise ValueError("简历信息或职位描述为空")
        
        # 提取职位要求关键词
        job_keywords = self._extract_job_keywords(job_description)
        
        # 提取简历关键词
        resume_keywords = self._extract_resume_keywords(resume_info, resume_text)
        
        # 识别职位类型
        position_type = self._identify_position_type(job_description)
        
        # 计算各维度匹配度
        dimension_scores = self._calculate_dimension_scores(
            resume_keywords, 
            job_keywords, 
            position_type
        )
        
        # 计算总体匹配度
        match_score = self._calculate_overall_match_score(dimension_scores)
        
        # 分析优势
        strengths = self._analyze_strengths(dimension_scores, resume_keywords, job_keywords)
        
        # 分析劣势
        weaknesses = self._analyze_weaknesses(dimension_scores, resume_keywords, job_keywords)
        
        # 分析技能匹配情况
        skill_match = self._analyze_skill_match(resume_info.get('skills', {}), job_keywords.get('skills', []))
        
        # 生成详细分析报告
        analysis_report = self._generate_analysis_report(
            match_score, 
            dimension_scores, 
            strengths, 
            weaknesses, 
            skill_match
        )
        
        return analysis_report
    
    def _extract_job_keywords(self, job_description: str) -> Dict[str, List[str]]:
        """
        提取职位描述关键词
        """
        keywords = {
            'skills': [],
            'experience': [],
            'education': [],
            'certifications': [],
            'responsibilities': []
        }
        
        # 提取技能关键词
        skill_patterns = [
            r'技能要求[：:][\s\S]*?(?=经验要求|学历要求|职责|$)',
            r'Skills[：:][\s\S]*?(?=Experience|Education|Responsibilities|$)',
            r'熟练[掌握|使用][\s\S]*?[,，]',
            r'熟悉[\s\S]*?[,，]',
            r'精通[\s\S]*?[,，]',
            r'需要[\s\S]*?[,，]',
            r'具备[\s\S]*?[,，]'
        ]
        
        for pattern in skill_patterns:
            matches = re.finditer(pattern, job_description)
            for match in matches:
                text = match.group(0)
                # 提取技能词
                skill_words = self._extract_keywords_from_text(text)
                keywords['skills'].extend(skill_words)
        
        # 提取经验要求
        exp_patterns = [
            r'经验要求[：:][\s\S]*?(?=技能要求|学历要求|职责|$)',
            r'Experience[：:][\s\S]*?(?=Skills|Education|Responsibilities|$)',
            r'(\d+年以上|\d+年经验|\d+年相关经验)',
            r'工作经验[：:][\s\S]*?(?=技能要求|学历要求|职责|$)'
        ]
        
        for pattern in exp_patterns:
            matches = re.finditer(pattern, job_description)
            for match in matches:
                keywords['experience'].append(match.group(0))
        
        # 提取学历要求
        edu_patterns = [
            r'学历要求[：:][\s\S]*?(?=技能要求|经验要求|职责|$)',
            r'Education[：:][\s\S]*?(?=Skills|Experience|Responsibilities|$)',
            r'(本科及以上|硕士及以上|博士|专科及以上|大专及以上|高中及以上)',
            r'学历[：:][\s\S]*?(?=技能要求|经验要求|职责|$)'
        ]
        
        for pattern in edu_patterns:
            matches = re.finditer(pattern, job_description)
            for match in matches:
                keywords['education'].append(match.group(0))
        
        # 提取证书要求
        cert_patterns = [
            r'证书要求[：:][\s\S]*?(?=技能要求|经验要求|学历要求|$)',
            r'Certifications[：:][\s\S]*?(?=Skills|Experience|Education|$)',
            r'(\w+证书|\w+资格证|\w+认证)',
            r'需要[\s\S]*?证书'
        ]
        
        for pattern in cert_patterns:
            matches = re.finditer(pattern, job_description)
            for match in matches:
                keywords['certifications'].append(match.group(0))
        
        # 提取职责要求
        resp_patterns = [
            r'职责[：:][\s\S]*?(?=技能要求|经验要求|学历要求|$)',
            r'Responsibilities[：:][\s\S]*?(?=Skills|Experience|Education|$)',
            r'工作内容[：:][\s\S]*?(?=技能要求|经验要求|学历要求|$)',
            r'岗位职责[：:][\s\S]*?(?=技能要求|经验要求|学历要求|$)'
        ]
        
        for pattern in resp_patterns:
            matches = re.finditer(pattern, job_description)
            for match in matches:
                text = match.group(0)
                resp_words = self._extract_keywords_from_text(text)
                keywords['responsibilities'].extend(resp_words)
        
        # 去重
        for key in keywords:
            keywords[key] = list(set(keywords[key]))
        
        return keywords
    
    def _extract_resume_keywords(self, resume_info: Dict[str, Any], resume_text: str) -> Dict[str, List[str]]:
        """
        提取简历关键词
        """
        keywords = {
            'skills': [],
            'experience': [],
            'education': [],
            'certifications': [],
            'responsibilities': []
        }
        
        # 提取技能
        skills = resume_info.get('skills', {})
        if '专业技能' in skills:
            keywords['skills'].extend(skills['专业技能'])
        if '语言能力' in skills:
            keywords['skills'].extend(skills['语言能力'])
        if '资格证书' in skills:
            keywords['certifications'].extend(skills['资格证书'])
        
        # 提取工作经验
        work_experience = resume_info.get('work_experience', [])
        for exp in work_experience:
            # 提取公司
            if '公司名称' in exp and exp['公司名称']:
                keywords['experience'].append(exp['公司名称'])
            # 提取职位
            if '职位' in exp and exp['职位']:
                keywords['experience'].append(exp['职位'])
            # 提取职责
            if '核心职责' in exp and exp['核心职责']:
                keywords['responsibilities'].extend(exp['核心职责'])
            # 提取工作成果
            if '工作成果' in exp and exp['工作成果']:
                keywords['responsibilities'].extend(exp['工作成果'])
        
        # 提取教育背景
        education = resume_info.get('education', [])
        for edu in education:
            if '院校' in edu and edu['院校']:
                keywords['education'].append(edu['院校'])
            if '专业' in edu and edu['专业']:
                keywords['education'].append(edu['专业'])
            if '学历' in edu and edu['学历']:
                keywords['education'].append(edu['学历'])
        
        # 从原文中提取更多关键词
        text_keywords = self._extract_keywords_from_text(resume_text)
        keywords['skills'].extend([kw for kw in text_keywords if kw in self._get_all_skills()])
        
        # 去重
        for key in keywords:
            keywords[key] = list(set(keywords[key]))
        
        return keywords
    
    def _calculate_dimension_scores(self, resume_keywords: Dict[str, List[str]], job_keywords: Dict[str, List[str]], position_type: str) -> Dict[str, float]:
        """
        计算各维度的匹配度得分
        """
        dimension_scores = {}
        
        for dimension, config in self.match_dimensions.items():
            if dimension == 'skills':
                # 技能匹配度计算
                score = self._calculate_skill_match(resume_keywords.get('skills', []), job_keywords.get('skills', []), position_type)
            elif dimension == 'education':
                # 学历匹配度计算
                score = self._calculate_education_match(resume_keywords.get('education', []), job_keywords.get('education', []))
            elif dimension == 'experience':
                # 经验匹配度计算
                score = self._calculate_experience_match(resume_keywords.get('experience', []), job_keywords.get('experience', []))
            elif dimension == 'certifications':
                # 证书匹配度计算
                score = self._calculate_certification_match(resume_keywords.get('certifications', []), job_keywords.get('certifications', []))
            elif dimension == 'responsibilities':
                # 职责匹配度计算
                score = self._calculate_responsibility_match(resume_keywords.get('responsibilities', []), job_keywords.get('responsibilities', []))
            else:
                score = 0.0
            
            dimension_scores[dimension] = round(score, 1)
        
        return dimension_scores
    
    def _calculate_skill_match(self, resume_skills: List[str], job_skills: List[str], position_type: str) -> float:
        """
        计算技能匹配度
        """
        if not job_skills:
            # 如果职位描述中没有技能要求，检查是否有职位类型对应的技能要求
            if position_type in self.position_skills:
                job_skills = self.position_skills[position_type]
            else:
                return 100.0
        
        if not resume_skills:
            return 0.0
        
        # 计算技能匹配度
        matched_skills = []
        for job_skill in job_skills:
            for resume_skill in resume_skills:
                if job_skill in resume_skill or resume_skill in job_skill:
                    matched_skills.append(job_skill)
                    break
        
        match_rate = len(matched_skills) / len(job_skills)
        return match_rate * 100
    
    def _calculate_education_match(self, resume_education: List[str], job_education: List[str]) -> float:
        """
        计算学历匹配度
        """
        if not job_education:
            return 100.0
        
        if not resume_education:
            return 0.0
        
        # 提取简历中的最高学历
        resume_highest_edu = self._get_highest_education(resume_education)
        
        # 提取职位要求的最低学历
        job_min_edu = self._get_min_required_education(job_education)
        
        if not resume_highest_edu or not job_min_edu:
            return 50.0
        
        # 计算学历匹配度
        if resume_highest_edu >= job_min_edu:
            return 100.0
        else:
            # 学历不匹配，根据差距计算得分
            edu_gap = job_min_edu - resume_highest_edu
            return max(0, 100 - edu_gap * 20)
    
    def _calculate_experience_match(self, resume_experience: List[str], job_experience: List[str]) -> float:
        """
        计算经验匹配度
        """
        if not job_experience:
            return 100.0
        
        if not resume_experience:
            return 0.0
        
        # 简单的经验匹配度计算
        matched_exp = 0
        for job_exp in job_experience:
            for resume_exp in resume_experience:
                if job_exp in resume_exp or resume_exp in job_exp:
                    matched_exp += 1
                    break
        
        match_rate = matched_exp / len(job_experience)
        return match_rate * 100
    
    def _calculate_certification_match(self, resume_certs: List[str], job_certs: List[str]) -> float:
        """
        计算证书匹配度
        """
        if not job_certs:
            return 100.0
        
        if not resume_certs:
            return 0.0
        
        matched_certs = 0
        for job_cert in job_certs:
            for resume_cert in resume_certs:
                if job_cert in resume_cert or resume_cert in job_cert:
                    matched_certs += 1
                    break
        
        match_rate = matched_certs / len(job_certs)
        return match_rate * 100
    
    def _calculate_responsibility_match(self, resume_resp: List[str], job_resp: List[str]) -> float:
        """
        计算职责匹配度
        """
        if not job_resp:
            return 100.0
        
        if not resume_resp:
            return 0.0
        
        # 使用TF-IDF计算语义相似度
        all_texts = resume_resp + job_resp
        if len(all_texts) < 2:
            return 50.0
        
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform(all_texts)
        
        # 计算简历职责与职位职责的平均相似度
        resume_vectors = tfidf_matrix[:len(resume_resp)]
        job_vectors = tfidf_matrix[len(resume_resp):]
        
        similarities = []
        for r_vec in resume_vectors:
            for j_vec in job_vectors:
                similarity = cosine_similarity(r_vec, j_vec)[0][0]
                similarities.append(similarity)
        
        if similarities:
            avg_similarity = sum(similarities) / len(similarities)
            return avg_similarity * 100
        else:
            return 0.0
    
    def _calculate_overall_match_score(self, dimension_scores: Dict[str, float]) -> float:
        """
        计算总体匹配度得分
        """
        total_score = 0
        total_weight = 0
        
        for dimension, score in dimension_scores.items():
            if dimension in self.match_dimensions:
                weight = self.match_dimensions[dimension]['weight']
                total_score += score * weight
                total_weight += weight
        
        if total_weight == 0:
            return 0.0
        
        return round(total_score / total_weight, 1)
    
    def _identify_position_type(self, job_description: str) -> str:
        """
        识别职位类型
        """
        for position in self.position_skills:
            if position in job_description:
                return position
        return '其他'
    
    def _analyze_strengths(self, dimension_scores: Dict[str, float], resume_keywords: Dict[str, List[str]], job_keywords: Dict[str, List[str]]) -> List[str]:
        """
        分析优势
        """
        strengths = []
        
        # 找出得分较高的维度
        high_score_dimensions = [dim for dim, score in dimension_scores.items() if score >= 80]
        
        for dimension in high_score_dimensions:
            if dimension == 'skills':
                matched_skills = [skill for skill in job_keywords.get('skills', []) 
                                if any(skill in rs for rs in resume_keywords.get('skills', []))]
                if matched_skills:
                    strengths.append(f"具备职位要求的核心技能：{', '.join(matched_skills[:3])}")
            elif dimension == 'education':
                strengths.append("教育背景符合职位要求")
            elif dimension == 'experience':
                strengths.append("工作经验与职位要求匹配度高")
            elif dimension == 'certifications':
                strengths.append("具备相关资格证书")
            elif dimension == 'responsibilities':
                strengths.append("工作职责与职位要求匹配度高")
        
        return strengths
    
    def _analyze_weaknesses(self, dimension_scores: Dict[str, float], resume_keywords: Dict[str, List[str]], job_keywords: Dict[str, List[str]]) -> List[str]:
        """
        分析劣势
        """
        weaknesses = []
        
        # 找出得分较低的维度
        low_score_dimensions = [dim for dim, score in dimension_scores.items() if score < 60]
        
        for dimension in low_score_dimensions:
            if dimension == 'skills':
                missing_skills = [skill for skill in job_keywords.get('skills', []) 
                                 if not any(skill in rs for rs in resume_keywords.get('skills', []))]
                if missing_skills:
                    weaknesses.append(f"缺少以下技能：{', '.join(missing_skills[:3])}")
            elif dimension == 'education':
                weaknesses.append("教育背景可能不符合职位要求")
            elif dimension == 'experience':
                weaknesses.append("工作经验与职位要求匹配度较低")
            elif dimension == 'certifications':
                weaknesses.append("缺少相关资格证书")
            elif dimension == 'responsibilities':
                weaknesses.append("工作职责与职位要求匹配度较低")
        
        return weaknesses
    
    def _analyze_skill_match(self, resume_skills: Dict[str, List[str]], job_skills: List[str]) -> Dict[str, float]:
        """
        分析技能匹配情况
        """
        skill_match = {}
        
        all_resume_skills = []
        if '专业技能' in resume_skills:
            all_resume_skills.extend(resume_skills['专业技能'])
        if '语言能力' in resume_skills:
            all_resume_skills.extend(resume_skills['语言能力'])
        
        for skill in job_skills:
            if any(skill in rs for rs in all_resume_skills):
                skill_match[skill] = 100.0
            else:
                skill_match[skill] = 0.0
        
        return skill_match
    
    def _generate_analysis_report(self, match_score: float, dimension_scores: Dict[str, float], strengths: List[str], weaknesses: List[str], skill_match: Dict[str, float]) -> Dict[str, Any]:
        """
        生成详细的分析报告
        """
        report = {
            'match_score': match_score,
            'dimension_scores': {},
            'strengths': strengths,
            'weaknesses': weaknesses,
            'skill_match': skill_match,
            'match_level': self._get_match_level(match_score),
            'recommendation': self._generate_recommendation(match_score, strengths, weaknesses)
        }
        
        # 格式化维度得分
        for dimension, score in dimension_scores.items():
            if dimension in self.match_dimensions:
                report['dimension_scores'][self.match_dimensions[dimension]['name']] = score
        
        return report
    
    def _get_match_level(self, match_score: float) -> str:
        """
        获取匹配等级
        """
        if match_score >= 90:
            return '优秀'
        elif match_score >= 80:
            return '良好'
        elif match_score >= 70:
            return '中等'
        elif match_score >= 60:
            return '一般'
        else:
            return '较差'
    
    def _generate_recommendation(self, match_score: float, strengths: List[str], weaknesses: List[str]) -> str:
        """
        生成推荐意见
        """
        if match_score >= 80:
            return '推荐面试：简历与职位要求匹配度高，具备核心技能和经验'
        elif match_score >= 70:
            return '可考虑面试：简历与职位要求有一定匹配度，有发展潜力'
        elif match_score >= 60:
            return '需要进一步评估：简历与职位要求匹配度一般，建议详细了解'
        else:
            return '不推荐：简历与职位要求匹配度较低，建议考虑其他候选人'
    
    def _extract_keywords_from_text(self, text: str) -> List[str]:
        """
        从文本中提取关键词
        """
        # 使用jieba分词
        words = jieba.cut(text)
        
        # 过滤关键词
        keywords = []
        for word in words:
            # 过滤太短的词
            if len(word) >= 2:
                # 过滤停用词
                if word not in ['的', '了', '和', '与', '或', '是', '在', '有', '为', '以', '我们', '你', '他', '她', '它']:
                    keywords.append(word)
        
        return list(set(keywords))
    
    def _get_highest_education(self, education_list: List[str]) -> int:
        """
        获取最高学历层次
        """
        highest_level = 0
        
        for edu in education_list:
            for edu_name, level in self.education_levels.items():
                if edu_name in edu:
                    if level > highest_level:
                        highest_level = level
        
        return highest_level
    
    def _get_min_required_education(self, education_requirements: List[str]) -> int:
        """
        获取最低学历要求层次
        """
        min_level = float('inf')
        
        for req in education_requirements:
            for edu_name, level in self.education_levels.items():
                if edu_name in req:
                    if level < min_level:
                        min_level = level
        
        if min_level == float('inf'):
            return 0
        return min_level
    
    def _get_all_skills(self) -> List[str]:
        """
        获取所有技能列表
        """
        all_skills = []
        for skills in self.position_skills.values():
            all_skills.extend(skills)
        return list(set(all_skills))
    
    def get_match_consistency(self, model_match_score: float, human_match_score: float) -> float:
        """
        计算匹配结果与人工评估的一致性
        
        Args:
            model_match_score: 模型评估的匹配度得分
            human_match_score: 人工评估的匹配度得分
            
        Returns:
            float: 一致性百分比
        """
        # 计算得分差异
        difference = abs(model_match_score - human_match_score)
        # 转换为一致性百分比
        consistency = max(0, 100 - difference)
        return round(consistency, 1)
