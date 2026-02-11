import os
import PyPDF2
from docx import Document
import pdfplumber

class DocumentParser:
    """
    文档解析模块
    支持PDF、DOC、DOCX格式文档的文本提取
    """
    
    def parse_document(self, file_path):
        """
        解析文档并提取文本
        
        Args:
            file_path: 文件路径
            
        Returns:
            str: 提取的文本内容
        """
        file_extension = os.path.splitext(file_path)[1].lower()
        
        if file_extension == '.pdf':
            return self._parse_pdf(file_path)
        elif file_extension in ['.doc', '.docx']:
            return self._parse_doc(file_path)
        else:
            raise ValueError(f"不支持的文件格式: {file_extension}")
    
    def _parse_pdf(self, pdf_path):
        """
        解析PDF文档
        
        Args:
            pdf_path: PDF文件路径
            
        Returns:
            str: 提取的文本内容
        """
        text = []
        
        # 尝试使用pdfplumber解析（更准确）
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text.append(page_text)
            
            if text:
                return '\n'.join(text)
        except Exception as e:
            print(f"pdfplumber解析失败: {e}")
        
        # 如果pdfplumber失败，使用PyPDF2作为备用
        try:
            with open(pdf_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                for page_num in range(len(reader.pages)):
                    page = reader.pages[page_num]
                    page_text = page.extract_text()
                    if page_text:
                        text.append(page_text)
            
            if text:
                return '\n'.join(text)
        except Exception as e:
            print(f"PyPDF2解析失败: {e}")
        
        return ""
    
    def _parse_doc(self, doc_path):
        """
        解析DOC/DOCX文档
        
        Args:
            doc_path: DOC/DOCX文件路径
            
        Returns:
            str: 提取的文本内容
        """
        text = []
        
        try:
            doc = Document(doc_path)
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
        except Exception as e:
            print(f"DOC解析失败: {e}")
            return ""
