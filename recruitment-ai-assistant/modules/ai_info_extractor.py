import os
import json
import requests
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class AIIntelligenceExtractor:
    """
    AI大模型信息提取模块
    基于通义、deepseek、豆包等AI大模型实现简历关键信息结构化提取
    """
    
    def __init__(self):
        """
        初始化AI信息提取器
        """
        self.models = {
            'tongyi': {
                'name': '通义千问',
                'api_key': os.getenv('TONGYI_API_KEY'),
                'api_url': 'https://ark.cn-beijing.volces.com/api/v3/chat/completions'
            },
            'deepseek': {
                'name': 'DeepSeek',
                'api_key': os.getenv('DEEPSEEK_API_KEY'),
                'api_url': 'https://api.deepseek.com/v1/chat/completions'
            },
            'doubao': {
                'name': '豆包',
                'api_key': os.getenv('DOUBAO_API_KEY'),
                'api_url': 'https://ark.cn-beijing.volces.com/api/v3/chat/completions'
            }
        }
        
        # 默认使用的模型
        self.default_model = 'tongyi'
        
        # 定义简历关键信息字段体系
        self.resume_fields = {
            'basic_info': {
                'name': '基本信息',
                'fields': ['姓名', '性别', '年龄', '电话', '邮箱', '求职意向', '期望薪资', '所在地']
            },
            'education': {
                'name': '教育背景',
                'fields': ['院校', '专业', '学历', '毕业时间', 'GPA', '荣誉奖项']
            },
            'work_experience': {
                'name': '工作经历',
                'fields': ['公司名称', '职位', '工作年限', '起止时间', '核心职责', '工作成果']
            },
            'skills': {
                'name': '技能证书',
                'fields': ['专业技能', '语言能力', '资格证书', '项目经验']
            }
        }
    
    def extract_info(self, text: str, model: str = None) -> Dict[str, Any]:
        """
        使用AI大模型提取简历关键信息
        
        Args:
            text: 简历文本内容
            model: 使用的AI模型名称
            
        Returns:
            dict: 结构化的简历信息
        """
        if not text or len(text.strip()) == 0:
            raise ValueError("简历文本内容为空")
        
        # 选择模型
        if not model or model not in self.models:
            model = self.default_model
        
        # 检查模型配置
        model_config = self.models[model]
        if not model_config['api_key']:
            raise ValueError(f"模型 {model} 的API密钥未配置")
        
        # 生成提取Prompt
        prompt = self._generate_extraction_prompt(text)
        
        # 调用AI模型
        response = self._call_ai_model(model, prompt)
        
        # 解析模型响应
        extracted_info = self._parse_model_response(response)
        
        # 验证和后处理
        extracted_info = self._validate_and_postprocess(extracted_info)
        
        return extracted_info
    
    def _generate_extraction_prompt(self, text: str) -> str:
        """
        生成信息提取Prompt
        """
        prompt_template = f"""你是一个专业的简历信息提取助手，请从以下简历文本中提取结构化信息。

简历文本:\n{text}\n
请按照以下格式提取信息，确保信息准确完整：\n
```json
{
  "basic_info": {
    "姓名": "",
    "性别": "",
    "年龄": "",
    "电话": "",
    "邮箱": "",
    "求职意向": "",
    "期望薪资": "",
    "所在地": ""
  },
  "education": [
    {
      "院校": "",
      "专业": "",
      "学历": "",
      "毕业时间": "",
      "GPA": "",
      "荣誉奖项": ""
    }
  ],
  "work_experience": [
    {
      "公司名称": "",
      "职位": "",
      "工作年限": "",
      "起止时间": "",
      "核心职责": [],
      "工作成果": []
    }
  ],
  "skills": {
    "专业技能": [],
    "语言能力": [],
    "资格证书": [],
    "项目经验": []
  }
}
```

注意事项：
1. 仅提取简历中明确提到的信息，不要臆测
2. 保持信息的准确性和完整性
3. 对于多个教育背景或工作经历，请分别提取为数组元素
4. 核心职责和工作成果请提取为数组形式
5. 如果某些字段不存在，请留空字符串
6. 确保输出格式为有效的JSON格式
"""
        
        return prompt_template
    
    def _call_ai_model(self, model: str, prompt: str) -> str:
        """
        调用AI模型API
        """
        model_config = self.models[model]
        
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {model_config["api_key"]}'
        }
        
        payload = {
            'model': self._get_model_name(model),
            'messages': [
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
            'temperature': 0.1,  # 降低温度，提高准确性
            'max_tokens': 2000,  # 足够的tokens以确保完整响应
            'response_format': {
                'type': 'json_object'
            }
        }
        
        try:
            response = requests.post(
                model_config['api_url'],
                headers=headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            
            # 解析响应
            result = response.json()
            if 'choices' in result and len(result['choices']) > 0:
                return result['choices'][0]['message']['content']
            else:
                raise Exception(f"模型响应格式错误: {result}")
                
        except Exception as e:
            raise Exception(f"调用AI模型失败: {e}")
    
    def _get_model_name(self, model: str) -> str:
        """
        获取模型名称
        """
        model_mapping = {
            'tongyi': 'ep-20241214193840-xjrvf',  # 通义千问模型
            'deepseek': 'deepseek-chat',  # DeepSeek模型
            'doubao': 'ep-20241214193840-xjrvf'  # 豆包模型
        }
        return model_mapping.get(model, 'ep-20241214193840-xjrvf')
    
    def _parse_model_response(self, response: str) -> Dict[str, Any]:
        """
        解析AI模型的响应
        """
        try:
            # 提取JSON部分
            if '```json' in response:
                json_str = response.split('```json')[1].split('```')[0]
            else:
                json_str = response
            
            # 解析JSON
            extracted_info = json.loads(json_str)
            return extracted_info
        except json.JSONDecodeError as e:
            raise Exception(f"解析模型响应失败: {e}")
    
    def _validate_and_postprocess(self, extracted_info: Dict[str, Any]) -> Dict[str, Any]:
        """
        验证和后处理提取的信息
        """
        # 确保返回的信息结构完整
        validated_info = {
            'basic_info': extracted_info.get('basic_info', {}),
            'education': extracted_info.get('education', []),
            'work_experience': extracted_info.get('work_experience', []),
            'skills': extracted_info.get('skills', {})
        }
        
        # 验证基本信息
        for field in self.resume_fields['basic_info']['fields']:
            if field not in validated_info['basic_info']:
                validated_info['basic_info'][field] = ''
        
        # 验证教育背景
        for edu in validated_info['education']:
            for field in self.resume_fields['education']['fields']:
                if field not in edu:
                    edu[field] = ''
        
        # 验证工作经历
        for exp in validated_info['work_experience']:
            for field in self.resume_fields['work_experience']['fields']:
                if field not in exp:
                    if field in ['核心职责', '工作成果']:
                        exp[field] = []
                    else:
                        exp[field] = ''
        
        # 验证技能证书
        for field in self.resume_fields['skills']['fields']:
            if field not in validated_info['skills']:
                validated_info['skills'][field] = []
        
        # 后处理：清理空白值
        validated_info = self._clean_empty_values(validated_info)
        
        return validated_info
    
    def _clean_empty_values(self, data: Any) -> Any:
        """
        清理空白值
        """
        if isinstance(data, dict):
            return {
                k: self._clean_empty_values(v) 
                for k, v in data.items() 
                if v not in ['', None, [], {}]
            }
        elif isinstance(data, list):
            cleaned_list = []
            for item in data:
                cleaned_item = self._clean_empty_values(item)
                if cleaned_item not in ['', None, [], {}]:
                    cleaned_list.append(cleaned_item)
            return cleaned_list
        else:
            return data
    
    def evaluate_extraction_accuracy(self, extracted_info: Dict[str, Any], ground_truth: Dict[str, Any]) -> float:
        """
        评估信息提取准确率
        
        Args:
            extracted_info: 提取的信息
            ground_truth: 真实信息
            
        Returns:
            float: 准确率 (0-100)
        """
        # 计算核心字段的准确率
        total_fields = 0
        correct_fields = 0
        
        # 基本信息
        basic_fields = ['姓名', '电话', '邮箱']
        for field in basic_fields:
            total_fields += 1
            if field in extracted_info.get('basic_info', {}) and \
               field in ground_truth.get('basic_info', {}) and \
               extracted_info['basic_info'][field] == ground_truth['basic_info'][field]:
                correct_fields += 1
        
        # 教育背景
        for i, edu in enumerate(extracted_info.get('education', [])):
            if i < len(ground_truth.get('education', [])):
                edu_fields = ['院校', '专业', '学历']
                for field in edu_fields:
                    total_fields += 1
                    if field in edu and field in ground_truth['education'][i] and \
                       edu[field] == ground_truth['education'][i][field]:
                        correct_fields += 1
        
        # 工作经历
        for i, exp in enumerate(extracted_info.get('work_experience', [])):
            if i < len(ground_truth.get('work_experience', [])):
                exp_fields = ['公司名称', '职位']
                for field in exp_fields:
                    total_fields += 1
                    if field in exp and field in ground_truth['work_experience'][i] and \
                       exp[field] == ground_truth['work_experience'][i][field]:
                        correct_fields += 1
        
        # 技能证书
        skill_fields = ['专业技能', '语言能力']
        for field in skill_fields:
            total_fields += 1
            if field in extracted_info.get('skills', {}) and \
               field in ground_truth.get('skills', {}) and \
               set(extracted_info['skills'][field]) == set(ground_truth['skills'][field]):
                correct_fields += 1
        
        if total_fields == 0:
            return 0.0
        
        return (correct_fields / total_fields) * 100
    
    def get_supported_models(self) -> List[str]:
        """
        获取支持的AI模型列表
        
        Returns:
            list: 支持的模型名称列表
        """
        return list(self.models.keys())
    
    def set_default_model(self, model: str):
        """
        设置默认使用的AI模型
        
        Args:
            model: 模型名称
        """
        if model in self.models:
            self.default_model = model
        else:
            raise ValueError(f"不支持的模型: {model}")
