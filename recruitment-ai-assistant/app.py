import streamlit as st
import os
import tempfile
from modules.document_parser import DocumentParser
from modules.info_extractor import InfoExtractor
from modules.match_analyzer import MatchAnalyzer
from modules.suggestion_generator import SuggestionGenerator

# 设置页面配置
st.set_page_config(
    page_title="人事招聘AI助手",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 创建模块实例
parser = DocumentParser()
extractor = InfoExtractor()
match_analyzer = MatchAnalyzer()
suggestion_generator = SuggestionGenerator()

# 页面标题
st.title("🧠 人事招聘AI助手")
st.markdown("---")

# 侧边栏导航
with st.sidebar:
    st.header("功能导航")
    menu_option = st.radio(
        "选择功能",
        ["简历解析", "人岗匹配分析", "简历优化建议"]
    )
    st.markdown("---")
    st.info("支持PDF、DOC格式简历上传\n\n系统将自动提取关键信息并提供分析结果")

# 简历解析功能
if menu_option == "简历解析":
    st.header("📄 简历解析")
    
    # 文件上传
    uploaded_file = st.file_uploader("上传简历文件", type=["pdf", "doc", "docx"])
    
    if uploaded_file:
        with st.spinner("正在解析简历..."):
            # 保存上传的文件到临时目录
            with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as temp_file:
                temp_file.write(uploaded_file.getvalue())
                temp_file_path = temp_file.name
            
            try:
                # 解析文档
                text = parser.parse_document(temp_file_path)
                
                # 提取关键信息
                resume_info = extractor.extract_info(text)
                
                # 显示解析结果
                st.success("简历解析成功！")
                
                # 显示关键信息
                with st.expander("📋 提取的关键信息"):
                    if resume_info.get("基本信息"):
                        st.subheader("基本信息")
                        for key, value in resume_info["基本信息"].items():
                            st.write(f"**{key}**: {value}")
                    
                    if resume_info.get("教育背景"):
                        st.subheader("教育背景")
                        for edu in resume_info["教育背景"]:
                            st.write(f"**{edu.get('学校')}** - {edu.get('专业')} ({edu.get('学历')})")
                            st.write(f"时间：{edu.get('起止时间', '未知')}")
                            st.write("---")
                    
                    if resume_info.get("工作经历"):
                        st.subheader("工作经历")
                        for exp in resume_info["工作经历"]:
                            st.write(f"**{exp.get('公司')}** - {exp.get('职位')}")
                            st.write(f"时间：{exp.get('起止时间', '未知')}")
                            if exp.get('职责'):
                                st.write("职责：")
                                for duty in exp['职责']:
                                    st.write(f"- {duty}")
                            st.write("---")
                    
                    if resume_info.get("技能证书"):
                        st.subheader("技能证书")
                        for skill in resume_info["技能证书"]:
                            st.write(f"- {skill}")
                
                # 保存解析结果到会话状态
                st.session_state.resume_info = resume_info
                st.session_state.resume_text = text
                
            finally:
                # 删除临时文件
                if os.path.exists(temp_file_path):
                    os.unlink(temp_file_path)

# 人岗匹配分析功能
elif menu_option == "人岗匹配分析":
    st.header("🎯 人岗匹配分析")
    
    # 检查是否已有解析的简历信息
    if 'resume_info' not in st.session_state or not st.session_state.resume_info:
        st.warning("请先上传并解析简历")
    else:
        # 职位要求输入
        job_description = st.text_area("输入职位描述", height=300, placeholder="请输入职位的详细要求，包括职责、技能要求、经验要求等...")
        
        if st.button("开始匹配分析"):
            if not job_description:
                st.error("请输入职位描述")
            else:
                with st.spinner("正在分析匹配度..."):
                    # 执行匹配分析
                    match_result = match_analyzer.analyze_match(
                        st.session_state.resume_info,
                        st.session_state.resume_text,
                        job_description
                    )
                    
                    # 显示匹配结果
                    st.success("匹配分析完成！")
                    
                    # 匹配度得分
                    st.subheader(f"匹配度得分: {match_result['match_score']}%")
                    
                    # 匹配详情
                    with st.expander("📊 匹配详情"):
                        # 优势分析
                        if match_result.get("strengths"):
                            st.subheader("优势")
                            for strength in match_result["strengths"]:
                                st.write(f"✅ {strength}")
                        
                        # 劣势分析
                        if match_result.get("weaknesses"):
                            st.subheader("劣势")
                            for weakness in match_result["weaknesses"]:
                                st.write(f"❌ {weakness}")
                        
                        # 技能匹配情况
                        if match_result.get("skill_match"):
                            st.subheader("技能匹配情况")
                            for skill, match in match_result["skill_match"].items():
                                st.progress(match / 100, text=f"{skill}: {match}%")
                    
                    # 保存匹配结果到会话状态
                    st.session_state.match_result = match_result

# 简历优化建议功能
elif menu_option == "简历优化建议":
    st.header("💡 简历优化建议")
    
    # 检查是否已有解析的简历信息
    if 'resume_info' not in st.session_state or not st.session_state.resume_info:
        st.warning("请先上传并解析简历")
    else:
        # 可选：输入目标职位
        target_position = st.text_input("目标职位（可选）", placeholder="例如：前端开发工程师")
        
        if st.button("生成优化建议"):
            with st.spinner("正在生成优化建议..."):
                # 生成优化建议
                suggestions = suggestion_generator.generate_suggestions(
                    st.session_state.resume_info,
                    st.session_state.resume_text,
                    target_position
                )
                
                # 显示优化建议
                st.success("优化建议生成完成！")
                
                # 按类别显示建议
                with st.expander("📋 详细优化建议"):
                    if suggestions.get("技能提升"):
                        st.subheader("技能提升")
                        for suggestion in suggestions["技能提升"]:
                            st.write(f"- {suggestion}")
                    
                    if suggestions.get("表述优化"):
                        st.subheader("表述优化")
                        for suggestion in suggestions["表述优化"]:
                            st.write(f"- {suggestion}")
                    
                    if suggestions.get("结构调整"):
                        st.subheader("结构调整")
                        for suggestion in suggestions["结构调整"]:
                            st.write(f"- {suggestion}")
                    
                    if suggestions.get("关键词优化"):
                        st.subheader("关键词优化")
                        for suggestion in suggestions["关键词优化"]:
                            st.write(f"- {suggestion}")
                
                # 保存建议到会话状态
                st.session_state.suggestions = suggestions

# 页脚
st.markdown("---")
st.markdown("© 2026 人事招聘AI助手 | 版本 1.0.0")
