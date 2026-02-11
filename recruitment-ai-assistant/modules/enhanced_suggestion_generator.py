import re
from typing import Dict, List, Any

class EnhancedSuggestionGenerator:
    """
    增强版简历优化建议生成模块
    针对技能缺失、表述模糊、关键词不匹配等问题，提供个性化、可操作的改进建议
    """
    
    def __init__(self):
        """
        初始化优化建议生成器
        """
        # 行业招聘标准知识图谱
        self.industry_standards = {
            '互联网': {
                'skills': ['编程技能', '算法', '数据结构', '前端框架', '后端技术', '数据库', '云计算', 'DevOps'],
                'experience': ['项目经验', '团队协作', '技术创新', '问题解决', '代码质量', '性能优化'],
                'keywords': ['Python', 'Java', 'JavaScript', 'React', 'Vue', 'Spring', 'Docker', 'Kubernetes']
            },
            '金融': {
                'skills': ['金融知识', '数据分析', '风险管理', '合规意识', '财务分析', '投资分析'],
                'experience': ['客户服务', '团队协作', '压力处理', '沟通能力', '问题解决'],
                'keywords': ['金融', '银行', '证券', '保险', '风险管理', '合规', '财务分析', '投资']
            },
            '教育': {
                'skills': ['教学能力', '课程设计', '学生管理', '沟通能力', '团队协作', '学习能力'],
                'experience': ['教学经验', '课程开发', '学生辅导', '家长沟通', '教育创新'],
                'keywords': ['教育', '教学', '课程', '学生', '教师', '培训', '学习', '辅导']
            },
            '医疗': {
                'skills': ['专业知识', '临床技能', '沟通能力', '团队协作', '应急处理', '患者关怀'],
                'experience': ['临床经验', '患者管理', '团队合作', '医疗质量', '安全意识'],
                'keywords': ['医疗', '临床', '患者', '医生', '护士', '医院', '健康', '治疗']
            },
            '制造业': {
                'skills': ['专业技能', '质量管理', '生产管理', '设备维护', '团队协作', '安全意识'],
                'experience': ['生产经验', '质量管理', '设备维护', '团队管理', '成本控制'],
                'keywords': ['制造', '生产', '质量', '设备', '管理', '技术', '工程', '工艺']
            }
        }
        
        # 职位类型技能要求
        self.position_skills = {
            '前端开发': ['HTML', 'CSS', 'JavaScript', 'React', 'Vue', 'Node.js', 'Git', '前端框架', '响应式设计'],
            '后端开发': ['Java', 'Python', 'C++', 'MySQL', 'PostgreSQL', 'Linux', 'Docker', 'Spring', '微服务'],
            '数据分析师': ['Python', 'SQL', 'Excel', 'Tableau', '统计学', '机器学习', '数据分析', '数据可视化'],
            '产品经理': ['需求分析', '项目管理', '用户研究', '原型设计', '数据分析', '产品规划', '用户体验'],
            'UI设计师': ['Photoshop', 'Illustrator', 'Figma', 'Sketch', '用户体验', '交互设计', '视觉设计'],
            '销售': ['沟通能力', '销售技巧', '客户关系', '市场拓展', '谈判技巧', '业绩达成', '客户开发'],
            '人力资源': ['招聘', '培训', '薪酬福利', '绩效管理', '员工关系', 'HR系统', '人才发展']
        }
        
        # 简历优化维度
        self.optimization_dimensions = {
            'skill_enhancement': {
                'name': '技能提升',
                'description': '针对技能缺失问题提供提升建议'
            },
            'expression_optimization': {
                'name': '表述优化',
                'description': '针对表述模糊问题提供改进建议'
            },
            'keyword_optimization': {
                'name': '关键词优化',
                'description': '针对关键词不匹配问题提供优化建议'
            },
            'structure_optimization': {
                'name': '结构优化',
                'description': '针对简历结构问题提供调整建议'
            },
            'content_enhancement': {
                'name': '内容增强',
                'description': '针对内容不足问题提供补充建议'
            }
        }
    
    def generate_suggestions(self, resume_info: Dict[str, Any], resume_text: str, target_position: str = None, industry: str = None) -> Dict[str, List[str]]:
        """
        生成个性化简历优化建议
        
        Args:
            resume_info: 提取的简历信息
            resume_text: 简历原文
            target_position: 目标职位
            industry: 目标行业
            
        Returns:
            dict: 优化建议
        """
        if not resume_info:
            raise ValueError("简历信息为空")
        
        suggestions = {
            '技能提升': [],
            '表述优化': [],
            '关键词优化': [],
            '结构优化': [],
            '内容增强': []
        }
        
        # 分析技能提升建议
        suggestions['技能提升'] = self._analyze_skill_gaps(resume_info, target_position, industry)
        
        # 分析表述优化建议
        suggestions['表述优化'] = self._analyze_expression_issues(resume_info, resume_text)
        
        # 分析关键词优化建议
        suggestions['关键词优化'] = self._analyze_keyword_issues(resume_info, target_position, industry)
        
        # 分析结构优化建议
        suggestions['结构优化'] = self._analyze_structure_issues(resume_info)
        
        # 分析内容增强建议
        suggestions['内容增强'] = self._analyze_content_issues(resume_info)
        
        # 过滤空建议
        for key in list(suggestions.keys()):
            if not suggestions[key]:
                del suggestions[key]
        
        return suggestions
    
    def _analyze_skill_gaps(self, resume_info: Dict[str, Any], target_position: str, industry: str) -> List[str]:
        """
        分析技能差距并生成提升建议
        """
        suggestions = []
        
        # 获取现有技能
        existing_skills = []
        skills = resume_info.get('skills', {})
        if '专业技能' in skills:
            existing_skills.extend(skills['专业技能'])
        if '语言能力' in skills:
            existing_skills.extend(skills['语言能力'])
        
        # 根据目标职位分析技能差距
        if target_position:
            # 识别职位类型
            position_type = self._identify_position_type(target_position)
            
            if position_type in self.position_skills:
                required_skills = self.position_skills[position_type]
                # 找出缺失的技能
                missing_skills = [skill for skill in required_skills if skill not in existing_skills]
                
                if missing_skills:
                    suggestions.append(f"针对{position_type}职位，建议补充以下技能：{', '.join(missing_skills[:3])}")
                    
                    # 提供具体的学习建议
                    learning_resources = self._get_learning_resources(position_type, missing_skills[:2])
                    if learning_resources:
                        suggestions.append(f"学习资源推荐：{learning_resources}")
        
        # 根据目标行业分析技能差距
        if industry and industry in self.industry_standards:
            industry_skills = self.industry_standards[industry]['skills']
            missing_industry_skills = [skill for skill in industry_skills if skill not in existing_skills]
            
            if missing_industry_skills:
                suggestions.append(f"针对{industry}行业，建议提升以下技能：{', '.join(missing_industry_skills[:3])}")
        
        # 通用技能建议
        common_skills = ['沟通能力', '团队协作', '问题解决', '学习能力', '创新思维', '抗压能力']
        missing_common_skills = [skill for skill in common_skills if skill not in existing_skills]
        
        if missing_common_skills:
            suggestions.append(f"建议提升通用技能：{', '.join(missing_common_skills[:3])}")
        
        return suggestions
    
    def _analyze_expression_issues(self, resume_info: Dict[str, Any], resume_text: str) -> List[str]:
        """
        分析表述问题并生成优化建议
        """
        suggestions = []
        
        # 分析工作经历表述
        work_experience = resume_info.get('work_experience', [])
        for i, exp in enumerate(work_experience):
            # 检查职责描述是否具体
            if '核心职责' in exp and exp['核心职责']:
                duties = exp['核心职责']
                # 检查是否使用了量化指标
                has_numbers = any(re.search(r'\d+', duty) for duty in duties)
                if not has_numbers:
                    suggestions.append(f"第{i+1}段工作经历的职责描述建议使用量化指标，如'提升效率20%'、'管理10人团队'、'完成项目15个'等，增强说服力")
                
                # 检查是否使用了行动动词
                action_verbs = ['负责', '主导', '参与', '开发', '设计', '优化', '实现', '完成', '提升', '解决', '领导', '协调', '创新', '改进']
                has_action_verbs = any(any(verb in duty for verb in action_verbs) for duty in duties)
                if not has_action_verbs:
                    suggestions.append(f"第{i+1}段工作经历建议使用行动动词开头，如'负责...'、'主导...'、'优化...'等，增强表述力度")
                
                # 检查职责描述是否具体
                vague_phrases = ['参与', '负责', '协助', '处理', '完成', '进行', '实施']
                vague_duties = [duty for duty in duties if any(phrase in duty for phrase in vague_phrases) and len(duty) < 20]
                if vague_duties:
                    suggestions.append(f"第{i+1}段工作经历的职责描述较为模糊，建议具体描述工作内容和成果，如'负责开发公司官网，使用React技术栈，提升页面加载速度30%'")
            else:
                suggestions.append(f"第{i+1}段工作经历缺少核心职责描述，建议详细列出主要工作职责和成果")
            
            # 检查是否有工作成果
            if '工作成果' not in exp or not exp.get('工作成果'):
                suggestions.append(f"第{i+1}段工作经历缺少工作成果描述，建议添加具体的工作成果，如'提升销售额20%'、'降低成本15%'等")
        
        # 分析教育背景表述
        education = resume_info.get('education', [])
        for i, edu in enumerate(education):
            if '荣誉奖项' not in edu or not edu.get('荣誉奖项'):
                suggestions.append(f"第{i+1}段教育背景缺少荣誉奖项描述，如有相关奖项，建议添加以增强竞争力")
        
        # 分析简历长度
        text_length = len(resume_text)
        if text_length < 500:
            suggestions.append("简历内容过于简洁，建议详细描述工作经历和项目经验，突出个人贡献和成果")
        elif text_length > 3000:
            suggestions.append("简历内容过长，建议精简表述，突出重点信息，控制在2页以内")
        
        # 分析语言表达
        if '简历' in resume_text and '个人' in resume_text:
            suggestions.append("建议使用更专业的语言表达，避免使用过于口语化的表述")
        
        return suggestions
    
    def _analyze_keyword_issues(self, resume_info: Dict[str, Any], target_position: str, industry: str) -> List[str]:
        """
        分析关键词问题并生成优化建议
        """
        suggestions = []
        
        # 提取简历关键词
        resume_keywords = self._extract_resume_keywords(resume_info)
        
        # 根据目标职位分析关键词
        if target_position:
            # 识别职位类型
            position_type = self._identify_position_type(target_position)
            
            if position_type in self.position_skills:
                position_keywords = self.position_skills[position_type]
                missing_position_keywords = [keyword for keyword in position_keywords if keyword not in resume_keywords]
                
                if missing_position_keywords:
                    suggestions.append(f"针对{position_type}职位，建议在简历中添加以下关键词：{', '.join(missing_position_keywords[:5])}")
        
        # 根据目标行业分析关键词
        if industry and industry in self.industry_standards:
            industry_keywords = self.industry_standards[industry]['keywords']
            missing_industry_keywords = [keyword for keyword in industry_keywords if keyword not in resume_keywords]
            
            if missing_industry_keywords:
                suggestions.append(f"针对{industry}行业，建议在简历中添加以下关键词：{', '.join(missing_industry_keywords[:5])}")
        
        # 分析通用关键词覆盖率
        common_keywords = ['团队协作', '沟通能力', '问题解决', '学习能力', '创新思维', '抗压能力', '责任感', '专业技能']
        missing_common_keywords = [keyword for keyword in common_keywords if keyword not in resume_keywords]
        
        if missing_common_keywords:
            suggestions.append(f"建议在简历中融入以下通用关键词：{', '.join(missing_common_keywords[:3])}")
        
        return suggestions
    
    def _analyze_structure_issues(self, resume_info: Dict[str, Any]) -> List[str]:
        """
        分析结构问题并生成调整建议
        """
        suggestions = []
        
        # 检查基本信息完整性
        basic_info = resume_info.get('basic_info', {})
        required_basic_fields = ['姓名', '电话', '邮箱', '求职意向']
        missing_basic_fields = [field for field in required_basic_fields if field not in basic_info or not basic_info[field]]
        
        if missing_basic_fields:
            suggestions.append(f"建议补充以下基本信息：{', '.join(missing_basic_fields)}")
        
        # 检查教育背景完整性
        education = resume_info.get('education', [])
        if not education:
            suggestions.append("建议添加教育背景信息，包括院校、专业、学历和毕业时间")
        else:
            for i, edu in enumerate(education):
                required_edu_fields = ['院校', '专业', '学历', '毕业时间']
                missing_edu_fields = [field for field in required_edu_fields if field not in edu or not edu[field]]
                
                if missing_edu_fields:
                    suggestions.append(f"第{i+1}段教育背景建议补充：{', '.join(missing_edu_fields)}")
        
        # 检查工作经历完整性
        work_experience = resume_info.get('work_experience', [])
        if not work_experience:
            suggestions.append("建议添加工作经历信息，包括公司名称、职位、工作时间和具体职责")
        else:
            for i, exp in enumerate(work_experience):
                required_exp_fields = ['公司名称', '职位', '起止时间', '核心职责']
                missing_exp_fields = [field for field in required_exp_fields if field not in exp or not exp[field]]
                
                if missing_exp_fields:
                    suggestions.append(f"第{i+1}段工作经历建议补充：{', '.join(missing_exp_fields)}")
        
        # 检查技能证书完整性
        skills = resume_info.get('skills', {})
        if not skills:
            suggestions.append("建议添加技能证书信息，包括专业技能、语言能力和资格证书")
        else:
            if '专业技能' not in skills or not skills['专业技能']:
                suggestions.append("建议添加专业技能信息，突出与目标职位相关的技能")
            if '语言能力' not in skills or not skills['语言能力']:
                suggestions.append("建议添加语言能力信息，包括语言类型和熟练程度")
        
        # 结构排序建议
        suggestions.append("建议按时间倒序排列教育背景和工作经历，最新的放在前面")
        suggestions.append("建议将与目标职位最相关的信息放在简历前面，突出重点")
        
        return suggestions
    
    def _analyze_content_issues(self, resume_info: Dict[str, Any]) -> List[str]:
        """
        分析内容问题并生成增强建议
        """
        suggestions = []
        
        # 检查项目经验
        skills = resume_info.get('skills', {})
        work_experience = resume_info.get('work_experience', [])
        
        has_projects = False
        if '项目经验' in skills and skills['项目经验']:
            has_projects = True
        for exp in work_experience:
            if '核心职责' in exp and exp['核心职责']:
                if any('项目' in duty for duty in exp['核心职责']):
                    has_projects = True
                    break
        
        if not has_projects:
            suggestions.append("建议添加项目经验信息，详细描述参与的项目、担任的角色和取得的成果")
        
        # 检查工作成果
        has_achievements = False
        for exp in work_experience:
            if '工作成果' in exp and exp['工作成果']:
                has_achievements = True
                break
            if '核心职责' in exp and exp['核心职责']:
                if any(re.search(r'\d+', duty) for duty in exp['核心职责']):
                    has_achievements = True
                    break
        
        if not has_achievements:
            suggestions.append("建议添加具体的工作成果，使用量化指标展示工作业绩")
        
        # 检查专业证书
        has_certifications = False
        if '资格证书' in skills and skills['资格证书']:
            has_certifications = True
        
        if not has_certifications:
            suggestions.append("建议添加相关的专业资格证书，提升简历的竞争力")
        
        # 检查求职意向
        basic_info = resume_info.get('basic_info', {})
        if '求职意向' not in basic_info or not basic_info['求职意向']:
            suggestions.append("建议明确求职意向，包括目标职位、期望薪资和工作地点等")
        
        return suggestions
    
    def _identify_position_type(self, target_position: str) -> str:
        """
        识别职位类型
        """
        for position in self.position_skills:
            if position in target_position:
                return position
        return '其他'
    
    def _extract_resume_keywords(self, resume_info: Dict[str, Any]) -> List[str]:
        """
        提取简历关键词
        """
        keywords = []
        
        # 提取基本信息关键词
        basic_info = resume_info.get('basic_info', {})
        for value in basic_info.values():
            if value and isinstance(value, str):
                keywords.extend(re.findall(r'[\u4e00-\u9fa5]{2,}|[a-zA-Z0-9+#]{2,}', value))
        
        # 提取教育背景关键词
        education = resume_info.get('education', [])
        for edu in education:
            for value in edu.values():
                if value and isinstance(value, str):
                    keywords.extend(re.findall(r'[\u4e00-\u9fa5]{2,}|[a-zA-Z0-9+#]{2,}', value))
        
        # 提取工作经历关键词
        work_experience = resume_info.get('work_experience', [])
        for exp in work_experience:
            for value in exp.values():
                if value:
                    if isinstance(value, str):
                        keywords.extend(re.findall(r'[\u4e00-\u9fa5]{2,}|[a-zA-Z0-9+#]{2,}', value))
                    elif isinstance(value, list):
                        for item in value:
                            if isinstance(item, str):
                                keywords.extend(re.findall(r'[\u4e00-\u9fa5]{2,}|[a-zA-Z0-9+#]{2,}', item))
        
        # 提取技能关键词
        skills = resume_info.get('skills', {})
        for value in skills.values():
            if value:
                if isinstance(value, list):
                    keywords.extend(value)
                elif isinstance(value, str):
                    keywords.extend(re.findall(r'[\u4e00-\u9fa5]{2,}|[a-zA-Z0-9+#]{2,}', value))
        
        # 去重
        return list(set(keywords))
    
    def _get_learning_resources(self, position_type: str, skills: List[str]) -> str:
        """
        获取学习资源推荐
        """
        resources = {
            '前端开发': {
                'HTML': 'W3Schools HTML教程、MDN Web Docs',
                'CSS': 'W3Schools CSS教程、CSS-Tricks',
                'JavaScript': 'JavaScript.info、MDN Web Docs JavaScript',
                'React': 'React官方文档、React教程',
                'Vue': 'Vue官方文档、Vue Mastery'
            },
            '后端开发': {
                'Java': 'Oracle Java教程、Java官方文档',
                'Python': 'Python官方文档、Real Python',
                'MySQL': 'MySQL官方文档、W3Schools MySQL教程',
                'Spring': 'Spring官方文档、Baeldung'
            },
            '数据分析师': {
                'Python': 'Python官方文档、Real Python',
                'SQL': 'SQLZoo、W3Schools SQL教程',
                '统计学': 'Coursera统计学课程、Khan Academy',
                'Tableau': 'Tableau官方教程、Tableau Public'
            }
        }
        
        resource_list = []
        if position_type in resources:
            for skill in skills:
                if skill in resources[position_type]:
                    resource_list.append(f"{skill}：{resources[position_type][skill]}")
        
        return '; '.join(resource_list)
    
    def get_industry_list(self) -> List[str]:
        """
        获取支持的行业列表
        
        Returns:
            list: 行业列表
        """
        return list(self.industry_standards.keys())
    
    def get_position_list(self) -> List[str]:
        """
        获取支持的职位列表
        
        Returns:
            list: 职位列表
        """
        return list(self.position_skills.keys())
