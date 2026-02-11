#!/usr/bin/env python3
"""
测试核心功能的脚本
"""

import os
import sys
from modules.enhanced_document_parser import EnhancedDocumentParser
from modules.ai_info_extractor import AIIntelligenceExtractor
from modules.enhanced_match_analyzer import EnhancedMatchAnalyzer
from modules.enhanced_suggestion_generator import EnhancedSuggestionGenerator


def test_document_parser():
    """
    测试文档解析功能
    """
    print("=== 测试文档解析功能 ===")
    
    # 测试PDF解析
    test_pdf_path = "test_resume.pdf"
    if os.path.exists(test_pdf_path):
        parser = EnhancedDocumentParser()
        text = parser.parse_pdf(test_pdf_path)
        print(f"PDF解析成功，提取文本长度: {len(text)}")
    else:
        print(f"测试文件不存在: {test_pdf_path}")
    
    # 测试DOC解析
    test_doc_path = "test_resume.docx"
    if os.path.exists(test_doc_path):
        parser = EnhancedDocumentParser()
        text = parser.parse_doc(test_doc_path)
        print(f"DOC解析成功，提取文本长度: {len(text)}")
    else:
        print(f"测试文件不存在: {test_doc_path}")


def test_info_extractor():
    """
    测试信息提取功能
    """
    print("\n=== 测试信息提取功能 ===")
    
    # 测试文本
    test_text = """
    张三
    电话：13800138000
    邮箱：zhangsan@example.com
    求职意向：前端开发工程师
    
    教育背景：
    北京大学，计算机科学与技术，本科，2020-2024
    
    工作经历：
    ABC公司，前端开发，2024-2026
    负责公司官网开发，使用React技术栈
    
    技能：
    HTML, CSS, JavaScript, React, Vue
    """
    
    extractor = AIIntelligenceExtractor()
    info = extractor.extract_info(test_text)
    print(f"信息提取成功: {info}")


def test_match_analyzer():
    """
    测试匹配分析功能
    """
    print("\n=== 测试匹配分析功能 ===")
    
    # 测试简历信息
    resume_info = {
        "basic_info": {
            "name": "张三",
            "phone": "13800138000",
            "email": "zhangsan@example.com",
            "job_intention": "前端开发工程师"
        },
        "education": [
            {
                "school": "北京大学",
                "major": "计算机科学与技术",
                "degree": "本科",
                "graduation_time": "2024"
            }
        ],
        "work_experience": [
            {
                "company_name": "ABC公司",
                "position": "前端开发",
                "start_end_time": "2024-2026",
                "core_responsibilities": ["负责公司官网开发", "使用React技术栈"]
            }
        ],
        "skills": {
            "专业技能": ["HTML", "CSS", "JavaScript", "React", "Vue"],
            "语言能力": ["英语四级"]
        }
    }
    
    # 职位描述
    job_description = "前端开发工程师，要求熟悉HTML、CSS、JavaScript，会使用React或Vue框架，有2年以上工作经验"
    
    analyzer = EnhancedMatchAnalyzer()
    result = analyzer.analyze_match(resume_info, job_description)
    print(f"匹配分析结果: {result}")


def test_suggestion_generator():
    """
    测试建议生成功能
    """
    print("\n=== 测试建议生成功能 ===")
    
    # 测试简历信息
    resume_info = {
        "basic_info": {
            "name": "张三",
            "phone": "13800138000",
            "email": "zhangsan@example.com",
            "job_intention": "前端开发工程师"
        },
        "education": [
            {
                "school": "北京大学",
                "major": "计算机科学与技术",
                "degree": "本科",
                "graduation_time": "2024"
            }
        ],
        "work_experience": [
            {
                "company_name": "ABC公司",
                "position": "前端开发",
                "start_end_time": "2024-2026",
                "core_responsibilities": ["负责公司官网开发", "使用React技术栈"]
            }
        ],
        "skills": {
            "专业技能": ["HTML", "CSS", "JavaScript", "React"],
            "语言能力": ["英语四级"]
        }
    }
    
    generator = EnhancedSuggestionGenerator()
    suggestions = generator.generate_suggestions(resume_info, "前端开发工程师", "互联网")
    print(f"建议生成成功: {suggestions}")


def test_performance():
    """
    测试系统性能
    """
    print("\n=== 测试系统性能 ===")
    
    # 测试文档解析速度
    import time
    
    test_pdf_path = "test_resume.pdf"
    if os.path.exists(test_pdf_path):
        parser = EnhancedDocumentParser()
        start_time = time.time()
        text = parser.parse_pdf(test_pdf_path)
        end_time = time.time()
        print(f"PDF解析时间: {end_time - start_time:.2f}秒")
    
    # 测试信息提取速度
    test_text = "张三，电话13800138000，邮箱zhangsan@example.com，求职意向前端开发工程师"
    extractor = AIIntelligenceExtractor()
    start_time = time.time()
    info = extractor.extract_info(test_text)
    end_time = time.time()
    print(f"信息提取时间: {end_time - start_time:.2f}秒")


if __name__ == "__main__":
    print("=== 测试核心功能 ===")
    
    # 测试文档解析
    test_document_parser()
    
    # 测试信息提取
    test_info_extractor()
    
    # 测试匹配分析
    test_match_analyzer()
    
    # 测试建议生成
    test_suggestion_generator()
    
    # 测试性能
    test_performance()
    
    print("\n=== 测试完成 ===")
