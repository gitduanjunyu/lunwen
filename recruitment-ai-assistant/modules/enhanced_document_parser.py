import os
import sys
import fitz  # PyMuPDF
from docx import Document
import pdfplumber
import PyPDF2
from typing import Optional, Dict, Any

class EnhancedDocumentParser:
    """
    增强版文档解析模块
    支持PDF、DOC格式，处理复杂排版
    """
    
    def __init__(self):
        """
        初始化解析器
        """
        self.parsers = {
            'pdf': [
                self._parse_pdf_pymupdf,
                self._parse_pdf_pdfplumber,
                self._parse_pdf_pypdf2
            ],
            'doc': [
                self._parse_doc_docx
            ],
            'docx': [
                self._parse_doc_docx
            ]
        }
    
    def parse_document(self, file_path: str) -> str:
        """
        解析文档并提取文本
        
        Args:
            file_path: 文件路径
            
        Returns:
            str: 提取的文本内容
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        file_extension = os.path.splitext(file_path)[1].lower().lstrip('.')
        
        if file_extension not in self.parsers:
            raise ValueError(f"不支持的文件格式: {file_extension}")
        
        # 尝试使用不同的解析器
        for parser_func in self.parsers[file_extension]:
            try:
                text = parser_func(file_path)
                if text and len(text.strip()) > 0:
                    # 优化文本内容
                    text = self._optimize_text(text)
                    return text
            except Exception as e:
                print(f"解析器 {parser_func.__name__} 失败: {e}")
                continue
        
        # 所有解析器都失败
        raise Exception(f"无法解析文件: {file_path}")
    
    def _parse_pdf_pymupdf(self, pdf_path: str) -> str:
        """
        使用PyMuPDF解析PDF文档
        优势：速度快，支持复杂排版
        """
        text = []
        
        with fitz.open(pdf_path) as doc:
            for page_num in range(len(doc)):
                page = doc[page_num]
                # 提取文本，使用排序功能确保文本顺序正确
                page_text = page.get_text("text", sort=True)
                if page_text:
                    text.append(page_text)
        
        return '\n'.join(text)
    
    def _parse_pdf_pdfplumber(self, pdf_path: str) -> str:
        """
        使用pdfplumber解析PDF文档
        优势：提取准确率高，支持表格识别
        """
        text = []
        
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                # 提取文本
                page_text = page.extract_text()
                if page_text:
                    text.append(page_text)
                
                # 提取表格内容
                tables = page.extract_tables()
                for table in tables:
                    for row in table:
                        row_text = [cell for cell in row if cell]
                        if row_text:
                            text.append(' | '.join(row_text))
        
        return '\n'.join(text)
    
    def _parse_pdf_pypdf2(self, pdf_path: str) -> str:
        """
        使用PyPDF2解析PDF文档
        作为备用解析器
        """
        text = []
        
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page_num in range(len(reader.pages)):
                page = reader.pages[page_num]
                page_text = page.extract_text()
                if page_text:
                    text.append(page_text)
        
        return '\n'.join(text)
    
    def _parse_doc_docx(self, doc_path: str) -> str:
        """
        解析DOC/DOCX文档
        """
        text = []
        
        doc = Document(doc_path)
        
        # 提取段落文本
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
    
    def _optimize_text(self, text: str) -> str:
        """
        优化提取的文本
        
        Args:
            text: 原始提取的文本
            
        Returns:
            str: 优化后的文本
        """
        # 移除多余的空行
        lines = text.split('\n')
        optimized_lines = []
        
        for line in lines:
            # 移除行首行尾空白
            line = line.strip()
            # 移除空白行
            if line:
                optimized_lines.append(line)
        
        # 处理多栏排版导致的文本混乱
        # 这里可以添加更复杂的排版分析逻辑
        
        return '\n'.join(optimized_lines)
    
    def analyze_document_layout(self, file_path: str) -> Dict[str, Any]:
        """
        分析文档布局，用于处理复杂排版
        
        Args:
            file_path: 文件路径
            
        Returns:
            dict: 文档布局分析结果
        """
        layout_info = {
            'file_type': '',
            'page_count': 0,
            'has_tables': False,
            'has_columns': False,
            'text_blocks': []
        }
        
        file_extension = os.path.splitext(file_path)[1].lower().lstrip('.')
        layout_info['file_type'] = file_extension
        
        if file_extension == 'pdf':
            # 使用PyMuPDF分析PDF布局
            with fitz.open(file_path) as doc:
                layout_info['page_count'] = len(doc)
                
                for page_num in range(len(doc)):
                    page = doc[page_num]
                    # 获取文本块
                    blocks = page.get_text_blocks()
                    layout_info['text_blocks'].append(len(blocks))
                    
                    # 简单判断是否有多栏布局
                    if len(blocks) > 5:  # 假设超过5个文本块可能是多栏
                        layout_info['has_columns'] = True
                    
                    # 检查是否有表格
                    tables = page.find_tables()
                    if tables:
                        layout_info['has_tables'] = True
        
        return layout_info
    
    def get_parsing_stats(self) -> Dict[str, Any]:
        """
        获取解析统计信息
        
        Returns:
            dict: 解析统计信息
        """
        stats = {
            'supported_formats': list(self.parsers.keys()),
            'parsers': {
                'pdf': [p.__name__ for p in self.parsers['pdf']],
                'doc': [p.__name__ for p in self.parsers['doc']],
                'docx': [p.__name__ for p in self.parsers['docx']]
            }
        }
        return stats
