# 人事招聘AI助手系统部署指南

## 系统架构

本系统采用前后端分离架构，主要包含以下组件：

- **前端**：Vue.js 应用（待开发）
- **后端**：Spring Boot 应用
- **数据库**：MySQL
- **AI 服务**：集成通义、DeepSeek、豆包等大模型API

## 部署前准备

### 环境要求

- **Python**：3.8+（用于运行Streamlit应用和核心处理模块）
- **Java**：17+（用于运行Spring Boot后端）
- **MySQL**：8.0+（用于数据存储）
- **Node.js**：16+（用于Vue.js前端开发，可选）

### 依赖安装

1. **Python依赖**
   ```bash
   cd recruitment-ai-assistant
   pip install -r requirements.txt
   ```

2. **Java依赖**
   ```bash
   cd recruitment-ai-assistant-backend
   mvn clean install
   ```

### 数据库配置

1. **创建数据库**
   ```sql
   CREATE DATABASE recruitment_ai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

2. **配置数据库连接**
   修改 `recruitment-ai-assistant-backend/src/main/resources/application.properties` 文件中的数据库连接信息：
   ```properties
   spring.datasource.url=jdbc:mysql://localhost:3306/recruitment_ai?useSSL=false&serverTimezone=UTC&allowPublicKeyRetrieval=true
   spring.datasource.username=root
   spring.datasource.password=Root@123456
   ```

### AI模型API配置

1. **获取API密钥**
   从通义、DeepSeek、豆包等AI模型提供商处获取API密钥。

2. **配置API密钥**
   创建 `.env` 文件，添加API密钥：
   ```
   TONGYI_API_KEY=your_tongyi_api_key
   DEEPSEEK_API_KEY=your_deepseek_api_key
   DOUBAO_API_KEY=your_doubao_api_key
   ```

## 部署步骤

### 1. 启动后端服务

```bash
cd recruitment-ai-assistant-backend
mvn spring-boot:run
```

后端服务默认运行在 `http://localhost:8080/api`。

### 2. 启动Streamlit前端应用

```bash
cd recruitment-ai-assistant
streamlit run app.py
```

Streamlit应用默认运行在 `http://localhost:8501`。

### 3. 部署Vue.js前端（可选）

```bash
cd recruitment-ai-assistant-frontend
npm install
npm run build
```

构建完成后，将 `dist` 目录下的文件部署到Web服务器。

## 系统使用

### 1. 简历解析

1. 访问 `http://localhost:8501`
2. 在「简历解析」页面上传PDF或DOC格式的简历文件
3. 系统将自动解析简历并提取关键信息
4. 查看提取的结构化信息，包括基本信息、教育背景、工作经历和技能证书

### 2. 人岗匹配分析

1. 在「人岗匹配分析」页面输入职位描述
2. 点击「开始匹配分析」按钮
3. 系统将计算简历与职位的匹配度，并分析优势和劣势
4. 查看匹配得分和详细分析结果

### 3. 简历优化建议

1. 在「简历优化建议」页面输入目标职位（可选）
2. 点击「生成优化建议」按钮
3. 系统将生成针对技能提升、表述优化、关键词优化等方面的建议
4. 查看详细的优化建议，提升简历质量

## 系统功能特性

### 1. 文档解析

- 支持PDF、DOC格式简历上传
- 处理复杂排版，包括多栏布局、图文混排
- 多种解析引擎，确保文本提取的完整性和准确性

### 2. 信息提取

- 基于AI大模型的结构化信息提取
- 支持通义、DeepSeek、豆包等多种模型
- 核心字段提取准确率≥85%

### 3. 人岗匹配

- 多维度匹配评分体系
- 语义匹配与关键词匹配相结合
- 匹配结果与人工评估的一致性≥80%

### 4. 简历优化

- 行业特定的优化建议
- 技能缺失、表述模糊等问题的针对性建议
- 个性化、可操作的改进方案

## 系统性能

- 单份简历处理响应时间≤60秒
- 文档解析成功率≥90%
- 支持并发处理多个简历

## 故障排查

### 常见问题

1. **PDF解析失败**
   - 检查PDF文件是否损坏
   - 尝试使用不同的解析引擎

2. **API调用失败**
   - 检查API密钥是否正确
   - 检查网络连接是否正常

3. **数据库连接失败**
   - 检查MySQL服务是否运行
   - 检查数据库连接配置是否正确

4. **系统响应缓慢**
   - 检查服务器资源使用情况
   - 优化AI模型调用参数

### 日志查看

- **Python应用日志**：Streamlit控制台输出
- **Java应用日志**：Spring Boot控制台输出或日志文件
- **MySQL日志**：MySQL错误日志

## 系统维护

### 定期维护

1. **数据库备份**
   定期备份MySQL数据库，防止数据丢失。

2. **依赖更新**
   定期更新Python和Java依赖，确保系统安全和稳定性。

3. **模型优化**
   根据实际使用情况，优化AI模型参数和Prompt工程。

### 性能优化

1. **缓存策略**
   对频繁访问的数据实施缓存，减少重复计算。

2. **异步处理**
   对耗时的操作（如AI模型调用）采用异步处理，提升系统响应速度。

3. **资源配置**
   根据系统负载，适当调整服务器资源配置。

## 总结

本系统通过集成AI大模型技术，实现了简历解析、信息提取、人岗匹配和简历优化等核心功能，为人事招聘提供了智能化的辅助工具。系统采用模块化设计，具有良好的可扩展性和可维护性，可根据实际需求进行定制和优化。

---

**版本**：1.0.0
**发布日期**：2026-01-28
