from typing import Dict, List, Any
import re

class SuggestionGenerator:
    """
    简历优化建议生成模块
    针对简历内容的不足，生成个性化、可操作的优化建议
    """
    
    def generate_suggestions(self, resume_info: Dict[str, Any], resume_text: str, target_position: str = "") -> Dict[str, List[str]]:
        """
        生成简历优化建议
        
        Args:
            resume_info: 提取的简历信息
            resume_text: 简历原文
            target_position: 目标职位（可选）
            
        Returns:
            dict: 优化建议
        """
        suggestions = {
            "技能提升": [],
            "表述优化": [],
            "结构调整": [],
            "关键词优化": []
        }
        
        # 分析技能提升建议
        suggestions["技能提升"] = self._analyze_skill_gaps(resume_info, target_position)
        
        # 分析表述优化建议
        suggestions["表述优化"] = self._analyze_expression_issues(resume_info, resume_text)
        
        # 分析结构调整建议
        suggestions["结构调整"] = self._analyze_structure_issues(resume_info)
        
        # 分析关键词优化建议
        suggestions["关键词优化"] = self._analyze_keyword_issues(resume_info, target_position)
        
        # 过滤空建议
        for key in list(suggestions.keys()):
            if not suggestions[key]:
                del suggestions[key]
        
        return suggestions
    
    def _analyze_skill_gaps(self, resume_info: Dict[str, Any], target_position: str) -> List[str]:
        """
        分析技能差距并生成提升建议
        """
        suggestions = []
        
        # 获取现有技能
        existing_skills = resume_info.get("技能证书", [])
        
        # 常见职位技能要求映射
        position_skills = {
            "前端开发": ["HTML", "CSS", "JavaScript", "React", "Vue", "Node.js", "Git"],
            "后端开发": ["Java", "Python", "C++", "MySQL", "PostgreSQL", "Linux", "Docker"],
            "数据分析师": ["Python", "SQL", "Excel", "Tableau", "统计学", "机器学习"],
            "产品经理": ["需求分析", "项目管理", "用户研究", "原型设计", "数据分析"],
            "UI设计师": ["Photoshop", "Illustrator", "Figma", "Sketch", "用户体验", "交互设计"]
        }
        
        # 根据目标职位分析技能差距
        if target_position:
            # 匹配目标职位
            matched_position = None
            for pos in position_skills:
                if pos in target_position:
                    matched_position = pos
                    break
            
            if matched_position:
                required_skills = position_skills[matched_position]
                # 找出缺失的技能
                missing_skills = [skill for skill in required_skills if skill not in existing_skills]
                
                if missing_skills:
                    suggestions.append(f"针对{matched_position}职位，建议补充以下技能：{', '.join(missing_skills[:3])}")
        
        # 通用技能建议
        common_skills = ["英语", "沟通能力", "团队协作", "问题解决"]
        for skill in common_skills:
            if skill not in existing_skills:
                suggestions.append(f"建议在简历中突出{skill}能力，这是职场通用竞争力")
                break
        
        # 证书建议
        cert_suggestions = ["PMP", "AWS认证", "Oracle认证", "思科认证"]
        cert_count = sum(1 for skill in existing_skills if "证书" in skill or "认证" in skill)
        if cert_count < 2:
            suggestions.append("建议考取与目标职位相关的专业证书，提升竞争力")
        
        return suggestions
    
    def _analyze_expression_issues(self, resume_info: Dict[str, Any], resume_text: str) -> List[str]:
        """
        分析表述问题并生成优化建议
        """
        suggestions = []
        
        # 分析工作经历表述
        work_experience = resume_info.get("工作经历", [])
        for i, exp in enumerate(work_experience):
            duties = exp.get("职责", [])
            
            # 检查职责描述是否具体
            if not duties:
                suggestions.append(f"第{i+1}段工作经历缺少具体职责描述，建议添加量化的工作成果")
            else:
                # 检查是否使用了量化指标
                has_numbers = any(re.search(r'\d+', duty) for duty in duties)
                if not has_numbers:
                    suggestions.append(f"第{i+1}段工作经历的职责描述建议使用量化指标，如'提升效率20%'、'管理10人团队'等")
                
                # 检查是否使用了行动动词
                action_verbs = ["负责", "主导", "参与", "开发", "设计", "优化", "实现", "完成", "提升"]
                has_action_verbs = any(any(verb in duty for verb in action_verbs) for duty in duties)
                if not has_action_verbs:
                    suggestions.append(f"第{i+1}段工作经历建议使用行动动词开头，如'负责...'、'主导...'等，增强表述力度")
        
        # 分析简历长度
        text_length = len(resume_text)
        if text_length < 500:
            suggestions.append("简历内容过于简洁，建议详细描述工作经历和项目经验，突出个人贡献")
        elif text_length > 3000:
            suggestions.append("简历内容过长，建议精简表述，突出重点信息，控制在2页以内")
        
        # 分析是否有错别字
        # 这里可以添加拼写检查逻辑
        suggestions.append("建议仔细检查简历中的错别字和语法错误，确保专业形象")
        
        return suggestions
    
    def _analyze_structure_issues(self, resume_info: Dict[str, Any]) -> List[str]:
        """
        分析结构问题并生成调整建议
        """
        suggestions = []
        
        # 检查基本信息完整性
        basic_info = resume_info.get("基本信息", {})
        required_fields = ["姓名", "电话", "邮箱"]
        missing_fields = [field for field in required_fields if field not in basic_info]
        if missing_fields:
            suggestions.append(f"建议补充以下基本信息：{', '.join(missing_fields)}")
        
        # 检查教育背景完整性
        education = resume_info.get("教育背景", [])
        if not education:
            suggestions.append("建议添加教育背景信息，包括学校、专业、学历和毕业时间")
        else:
            for edu in education:
                missing_edu_fields = []
                if not edu.get("学校"):
                    missing_edu_fields.append("学校")
                if not edu.get("专业"):
                    missing_edu_fields.append("专业")
                if not edu.get("学历"):
                    missing_edu_fields.append("学历")
                if not edu.get("起止时间"):
                    missing_edu_fields.append("时间")
                
                if missing_edu_fields:
                    suggestions.append(f"建议补充教育背景中的{', '.join(missing_edu_fields)}信息")
        
        # 检查工作经历完整性
        work_experience = resume_info.get("工作经历", [])
        if not work_experience:
            suggestions.append("建议添加工作经历信息，包括公司名称、职位、工作时间和具体职责")
        else:
            for exp in work_experience:
                missing_exp_fields = []
                if not exp.get("公司"):
                    missing_exp_fields.append("公司名称")
                if not exp.get("职位"):
                    missing_exp_fields.append("职位")
                if not exp.get("起止时间"):
                    missing_exp_fields.append("工作时间")
                
                if missing_exp_fields:
                    suggestions.append(f"建议补充工作经历中的{', '.join(missing_exp_fields)}信息")
        
        # 检查项目经验
        projects = resume_info.get("项目经验", [])
        if not projects and work_experience:
            suggestions.append("建议添加项目经验部分，详细描述参与的重点项目及其成果")
        
        # 结构排序建议
        suggestions.append("建议按时间倒序排列教育背景和工作经历，最新的放在前面")
        
        return suggestions
    
    def _analyze_keyword_issues(self, resume_info: Dict[str, Any], target_position: str) -> List[str]:
        """
        分析关键词问题并生成优化建议
        """
        suggestions = []
        
        # 常见职位关键词映射
        position_keywords = {
            "前端开发": ["响应式设计", "移动端开发", "性能优化", "代码重构", "用户体验"],
            "后端开发": ["系统架构", "数据库设计", "API开发", "性能调优", "安全防护"],
            "数据分析师": ["数据挖掘", "统计分析", "可视化", "业务洞察", "预测模型"],
            "产品经理": ["需求文档", "用户故事", "敏捷开发", "竞品分析", "版本迭代"],
            "UI设计师": ["用户界面", "交互设计", "视觉设计", "原型设计", "设计规范"]
        }
        
        # 根据目标职位分析关键词
        if target_position:
            # 匹配目标职位
            matched_position = None
            for pos in position_keywords:
                if pos in target_position:
                    matched_position = pos
                    break
            
            if matched_position:
                # 提取简历文本
                resume_text = ""
                # 合并基本信息
                for value in resume_info.get("基本信息", {}).values():
                    resume_text += str(value) + " "
                # 合并工作经历
                for exp in resume_info.get("工作经历", []):
                    for value in exp.values():
                        if isinstance(value, list):
                            resume_text += " ".join(value) + " "
                        else:
                            resume_text += str(value) + " "
                # 合并技能
                resume_text += " ".join(resume_info.get("技能证书", []))
                
                # 检查关键词覆盖率
                keywords = position_keywords[matched_position]
                missing_keywords = [keyword for keyword in keywords if keyword not in resume_text]
                
                if missing_keywords:
                    suggestions.append(f"针对{matched_position}职位，建议在简历中添加以下关键词：{', '.join(missing_keywords[:3])}")
        
        # 行业通用关键词
        industry_keywords = ["团队协作", "沟通能力", "问题解决", "创新思维", "学习能力", "抗压能力"]
        # 提取简历文本
        resume_text = ""
        for value in resume_info.get("基本信息", {}).values():
            resume_text += str(value) + " "
        for exp in resume_info.get("工作经历", []):
            for value in exp.values():
                if isinstance(value, list):
                    resume_text += " ".join(value) + " "
                else:
                    resume_text += str(value) + " "
        
        # 检查通用关键词覆盖率
        missing_common_keywords = [keyword for keyword in industry_keywords if keyword not in resume_text]
        if missing_common_keywords:
            suggestions.append(f"建议在简历中融入以下通用能力关键词：{', '.join(missing_common_keywords[:3])}")
        
        # 关键词密度建议
        suggestions.append("建议在简历中合理分布关键词，避免过度堆砌，保持自然表述")
        
        return suggestions
