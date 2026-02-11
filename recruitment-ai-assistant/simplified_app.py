#!/usr/bin/env python3
# 简化版人事招聘AI助手

import os
import sys
from docx import Document

class SimplifiedDocumentParser:
    """
    简化版文档解析器
    仅支持DOCX格式
    """
    
    def parse_document(self, file_path):
        """
        解析文档
        """
        if file_path.endswith('.docx'):
            return self._parse_docx(file_path)
        else:
            raise ValueError("仅支持DOCX格式")
    
    def _parse_docx(self, docx_path):
        """
        解析DOCX文档
        """
        doc = Document(docx_path)
        text = []
        
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text.append(paragraph.text)
        
        # 提取表格内容
        for table in doc.tables:
            for row in table.rows:
                row_text = []
                for cell in row.cells:
                    if cell.text.strip():
                        row_text.append(cell.text)
                if row_text:
                    text.append(' | '.join(row_text))
        
        return '\n'.join(text)

class SimplifiedInfoExtractor:
    """
    简化版信息提取器
    """
    
    def extract_info(self, text):
        """
        提取简历信息
        """
        info = {
            "基本信息": {},
            "教育背景": [],
            "工作经历": [],
            "技能证书": []
        }
        
        # 提取基本信息
        lines = text.split('\n')
        for line in lines:
            if '姓名' in line:
                info["基本信息"]["姓名"] = line.split(':', 1)[1].strip()
            elif '电话' in line:
                info["基本信息"]["电话"] = line.split(':', 1)[1].strip()
            elif '邮箱' in line:
                info["基本信息"]["邮箱"] = line.split(':', 1)[1].strip()
        
        # 提取技能
        skill_keywords = ['Python', 'Java', 'JavaScript', 'HTML', 'CSS', 'React', 'Vue']
        for keyword in skill_keywords:
            if keyword in text:
                info["技能证书"].append(keyword)
        
        return info

class SimplifiedMatchAnalyzer:
    """
    简化版匹配度分析器
    """
    
    def analyze_match(self, resume_info, resume_text, job_description):
        """
        分析匹配度
        """
        # 提取简历技能
        resume_skills = resume_info.get("技能证书", [])
        
        # 提取职位技能要求
        job_skills = []
        skill_keywords = ['Python', 'Java', 'JavaScript', 'HTML', 'CSS', 'React', 'Vue']
        for keyword in skill_keywords:
            if keyword in job_description:
                job_skills.append(keyword)
        
        # 计算匹配度
        if job_skills:
            matched_skills = [skill for skill in job_skills if skill in resume_skills]
            match_score = (len(matched_skills) / len(job_skills)) * 100
        else:
            match_score = 0
        
        # 生成分析结果
        result = {
            "match_score": round(match_score, 1),
            "strengths": [f"具备技能: {', '.join(resume_skills)}"] if resume_skills else [],
            "weaknesses": [f"缺少技能: {', '.join([skill for skill in job_skills if skill not in resume_skills])}"] if job_skills else [],
            "skill_match": {skill: 100 if skill in resume_skills else 0 for skill in job_skills}
        }
        
        return result

class SimplifiedSuggestionGenerator:
    """
    简化版优化建议生成器
    """
    
    def generate_suggestions(self, resume_info, resume_text, target_position):
        """
        生成优化建议
        """
        suggestions = {
            "技能提升": [],
            "表述优化": [],
            "结构调整": []
        }
        
        # 技能提升建议
        resume_skills = resume_info.get("技能证书", [])
        if target_position == "前端开发工程师":
            required_skills = ['HTML', 'CSS', 'JavaScript', 'React', 'Vue']
            missing_skills = [skill for skill in required_skills if skill not in resume_skills]
            if missing_skills:
                suggestions["技能提升"].append(f"建议学习: {', '.join(missing_skills)}")
        
        # 表述优化建议
        suggestions["表述优化"].append("建议使用量化指标描述工作成果，如'提升效率20%'")
        
        # 结构调整建议
        if not resume_info.get("工作经历"):
            suggestions["结构调整"].append("建议添加详细的工作经历描述")
        
        # 过滤空建议
        for key in list(suggestions.keys()):
            if not suggestions[key]:
                del suggestions[key]
        
        return suggestions

def main():
    """
    主函数
    """
    print("🧠 简化版人事招聘AI助手")
    print("=" * 60)
    
    # 创建实例
    parser = SimplifiedDocumentParser()
    extractor = SimplifiedInfoExtractor()
    analyzer = SimplifiedMatchAnalyzer()
    generator = SimplifiedSuggestionGenerator()
    
    # 测试文件路径
    test_file = "test_resume.docx"
    
    if not os.path.exists(test_file):
        # 尝试使用绝对路径
        test_file = os.path.join(os.path.dirname(__file__), "test_resume.docx")
        if not os.path.exists(test_file):
            print(f"文件不存在: {test_file}")
            return
    
    try:
        # 1. 解析文档
        print("\n1. 解析简历...")
        text = parser.parse_document(test_file)
        print(f"✓ 解析成功，提取文本长度: {len(text)}")
        
        # 2. 提取信息
        print("\n2. 提取关键信息...")
        resume_info = extractor.extract_info(text)
        print(f"✓ 信息提取成功")
        print(f"基本信息: {resume_info.get('基本信息')}")
        print(f"技能证书: {resume_info.get('技能证书')}")
        
        # 3. 人岗匹配分析
        print("\n3. 人岗匹配分析...")
        job_description = "前端开发工程师，需要掌握HTML、CSS、JavaScript、React、Vue等技能"
        match_result = analyzer.analyze_match(resume_info, text, job_description)
        print(f"✓ 匹配分析完成")
        print(f"匹配度得分: {match_result.get('match_score')}%")
        print(f"优势: {match_result.get('strengths')}")
        print(f"劣势: {match_result.get('weaknesses')}")
        
        # 4. 生成优化建议
        print("\n4. 生成优化建议...")
        suggestions = generator.generate_suggestions(resume_info, text, "前端开发工程师")
        print(f"✓ 建议生成完成")
        for category, items in suggestions.items():
            print(f"{category}: {items}")
        
        print("\n" + "=" * 60)
        print("任务完成！")
        
    except Exception as e:
        print(f"✗ 错误: {e}")

if __name__ == "__main__":
    main()
