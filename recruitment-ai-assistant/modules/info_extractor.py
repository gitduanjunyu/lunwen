import re
import jieba
from typing import Dict, List, Any

class InfoExtractor:
    """
    关键信息提取模块
    从解析的文本中提取简历关键信息
    """
    
    def extract_info(self, text: str) -> Dict[str, Any]:
        """
        提取简历关键信息
        
        Args:
            text: 解析的文本内容
            
        Returns:
            dict: 提取的关键信息
        """
        info = {
            "基本信息": {},
            "教育背景": [],
            "工作经历": [],
            "技能证书": [],
            "项目经验": []
        }
        
        # 提取基本信息
        info["基本信息"] = self._extract_basic_info(text)
        
        # 提取教育背景
        info["教育背景"] = self._extract_education(text)
        
        # 提取工作经历
        info["工作经历"] = self._extract_work_experience(text)
        
        # 提取技能证书
        info["技能证书"] = self._extract_skills(text)
        
        # 提取项目经验
        info["项目经验"] = self._extract_projects(text)
        
        return info
    
    def _extract_basic_info(self, text: str) -> Dict[str, str]:
        """
        提取基本信息
        """
        basic_info = {}
        
        # 提取姓名
        name_patterns = [
            r'姓名[：:]\s*(.+?)\s*',
            r'Name[：:]\s*(.+?)\s*',
            r'\n([\u4e00-\u9fa5]{2,4})\s*\n'
        ]
        for pattern in name_patterns:
            match = re.search(pattern, text)
            if match:
                basic_info["姓名"] = match.group(1).strip()
                break
        
        # 提取电话
        phone_pattern = r'1[3-9]\d{9}'
        match = re.search(phone_pattern, text)
        if match:
            basic_info["电话"] = match.group(0)
        
        # 提取邮箱
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        match = re.search(email_pattern, text)
        if match:
            basic_info["邮箱"] = match.group(0)
        
        # 提取性别
        gender_pattern = r'性别[：:]\s*(.+?)\s*'
        match = re.search(gender_pattern, text)
        if match:
            basic_info["性别"] = match.group(1).strip()
        
        # 提取年龄
        age_pattern = r'年龄[：:]\s*(\d+)\s*岁'
        match = re.search(age_pattern, text)
        if match:
            basic_info["年龄"] = match.group(1)
        
        # 提取籍贯
        native_pattern = r'籍贯[：:]\s*(.+?)\s*'
        match = re.search(native_pattern, text)
        if match:
            basic_info["籍贯"] = match.group(1).strip()
        
        return basic_info
    
    def _extract_education(self, text: str) -> List[Dict[str, str]]:
        """
        提取教育背景
        """
        education_list = []
        
        # 匹配教育背景段落
        education_patterns = [
            r'教育背景[\s\S]*?(?=工作经历|项目经验|技能证书|$)',
            r'Education[\s\S]*?(?=Experience|Projects|Skills|$)'
        ]
        
        edu_text = text
        for pattern in education_patterns:
            match = re.search(pattern, text)
            if match:
                edu_text = match.group(0)
                break
        
        # 提取教育条目
        edu_pattern = r'(.+?)[\s\S]*?(\d{4}年?[\s-]*\d{4}年?|\d{4}年?[\s-]*至今)[\s\S]*?(本科|硕士|博士|专科|大专|高中)'
        matches = re.finditer(edu_pattern, edu_text)
        
        for match in matches:
            edu_info = {
                "学校": match.group(1).strip(),
                "起止时间": match.group(2).strip(),
                "学历": match.group(3).strip()
            }
            education_list.append(edu_info)
        
        # 如果没有匹配到，尝试简单模式
        if not education_list:
            simple_pattern = r'(.+?大学|.+?学院)[\s\S]*?(\d{4}年?[\s-]*\d{4}年?)'
            matches = re.finditer(simple_pattern, edu_text)
            for match in matches:
                edu_info = {
                    "学校": match.group(1).strip(),
                    "起止时间": match.group(2).strip(),
                    "学历": "本科"
                }
                education_list.append(edu_info)
        
        return education_list
    
    def _extract_work_experience(self, text: str) -> List[Dict[str, Any]]:
        """
        提取工作经历
        """
        work_list = []
        
        # 匹配工作经历段落
        work_patterns = [
            r'工作经历[\s\S]*?(?=项目经验|技能证书|教育背景|$)',
            r'Experience[\s\S]*?(?=Projects|Skills|Education|$)'
        ]
        
        work_text = text
        for pattern in work_patterns:
            match = re.search(pattern, text)
            if match:
                work_text = match.group(0)
                break
        
        # 提取工作条目
        work_pattern = r'(.+?)[\s\S]*?(\d{4}年?[\s-]*\d{4}年?|\d{4}年?[\s-]*至今)[\s\S]*?(\S+职位|\S+工程师|\S+经理)'
        matches = re.finditer(work_pattern, work_text)
        
        for match in matches:
            # 提取职责
            duty_pattern = r'(职责|工作内容|负责|主要工作)[：:]*[\s\S]*?(?=\d{4}年|$)'
            duty_match = re.search(duty_pattern, work_text[match.end():])
            duties = []
            if duty_match:
                duty_text = duty_match.group(0)
                # 提取职责列表
                duty_items = re.findall(r'[-·]\s*(.+?)\s*(?=[-·]|$)', duty_text)
                if duty_items:
                    duties = duty_items
                else:
                    duties = [duty_text.strip()]
            
            work_info = {
                "公司": match.group(1).strip(),
                "起止时间": match.group(2).strip(),
                "职位": match.group(3).strip(),
                "职责": duties
            }
            work_list.append(work_info)
        
        return work_list
    
    def _extract_skills(self, text: str) -> List[str]:
        """
        提取技能证书
        """
        skills = []
        
        # 匹配技能段落
        skill_patterns = [
            r'技能[\s\S]*?(?=工作经历|项目经验|教育背景|$)',
            r'Skills[\s\S]*?(?=Experience|Projects|Education|$)',
            r'证书[\s\S]*?(?=工作经历|项目经验|教育背景|$)',
            r'Certifications[\s\S]*?(?=Experience|Projects|Education|$)'
        ]
        
        skill_text = text
        for pattern in skill_patterns:
            match = re.search(pattern, text)
            if match:
                skill_text = match.group(0)
                break
        
        # 提取技能关键词
        skill_keywords = [
            'Python', 'Java', 'C++', 'JavaScript', 'HTML', 'CSS',
            'React', 'Vue', 'Angular', 'Node.js', 'Django', 'Flask',
            'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'Docker', 'Kubernetes',
            'AWS', 'Azure', 'Git', 'Linux', '算法', '数据结构',
            '英语', 'CET4', 'CET6', 'TOEIC', 'TOEFL', 'IELTS',
            'PMP', 'ACP', 'Scrum', 'CPA', 'ACCA', '律师资格证'
        ]
        
        for keyword in skill_keywords:
            if keyword in skill_text:
                skills.append(keyword)
        
        # 提取证书
        cert_pattern = r'(\w+证书|\w+资格证|\w+认证|\w+考试)' 
        matches = re.finditer(cert_pattern, skill_text)
        for match in matches:
            cert = match.group(1).strip()
            if cert not in skills:
                skills.append(cert)
        
        return skills
    
    def _extract_projects(self, text: str) -> List[Dict[str, Any]]:
        """
        提取项目经验
        """
        projects = []
        
        # 匹配项目经验段落
        project_patterns = [
            r'项目经验[\s\S]*?(?=工作经历|教育背景|技能证书|$)',
            r'Projects[\s\S]*?(?=Experience|Education|Skills|$)'
        ]
        
        project_text = text
        for pattern in project_patterns:
            match = re.search(pattern, text)
            if match:
                project_text = match.group(0)
                break
        
        # 提取项目条目
        project_pattern = r'(.+?)[\s\S]*?(\d{4}年?[\s-]*\d{4}年?|\d{4}年?[\s-]*至今)'
        matches = re.finditer(project_pattern, project_text)
        
        for match in matches:
            project_info = {
                "项目名称": match.group(1).strip(),
                "起止时间": match.group(2).strip()
            }
            projects.append(project_info)
        
        return projects
