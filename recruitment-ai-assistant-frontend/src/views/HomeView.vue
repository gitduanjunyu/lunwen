<template>
  <div class="home-container">
    <section class="hero-section">
      <h2>智能招聘，助力企业精准选人</h2>
      <p>基于AI技术的人事招聘助手，提供简历解析、人岗匹配和简历优化等核心功能，让招聘流程更高效、更精准。</p>
      <div class="hero-buttons">
        <el-button type="primary" size="large" @click="navigateTo('/resume')">
          <el-icon><UploadFilled /></el-icon>
          上传简历
        </el-button>
        <el-button type="success" size="large" @click="navigateTo('/match')">
          <el-icon><DataAnalysis /></el-icon>
          人岗匹配分析
        </el-button>
      </div>
    </section>

    <section class="features-section">
      <h3>核心功能</h3>
      <div class="features-grid">
        <div class="feature-card">
          <div class="feature-icon">
            <el-icon size="48"><Document /></el-icon>
          </div>
          <h4>智能文档解析</h4>
          <p>支持PDF、DOC格式简历上传，处理复杂排版，确保文本提取的完整性和准确性。</p>
          <el-button type="primary" @click="navigateTo('/resume')">了解更多</el-button>
        </div>

        <div class="feature-card">
          <div class="feature-icon">
            <el-icon size="48"><MagicStick /></el-icon>
          </div>
          <h4>AI信息提取</h4>
          <p>基于通义、DeepSeek、豆包等大模型，实现关键信息结构化提取，准确率≥85%。</p>
          <el-button type="primary" @click="navigateTo('/resume')">了解更多</el-button>
        </div>

        <div class="feature-card">
          <div class="feature-icon">
            <el-icon size="48"><DataAnalysis /></el-icon>
          </div>
          <h4>人岗匹配分析</h4>
          <p>多维度匹配评分体系，语义匹配与关键词匹配相结合，匹配一致性≥80%。</p>
          <el-button type="primary" @click="navigateTo('/match')">了解更多</el-button>
        </div>

        <div class="feature-card">
          <div class="feature-icon">
            <el-icon size="48"><Lightbulb /></el-icon>
          </div>
          <h4>简历优化建议</h4>
          <p>行业特定的优化建议，针对技能缺失、表述模糊等问题，提供个性化改进方案。</p>
          <el-button type="primary" @click="navigateTo('/suggestion')">了解更多</el-button>
        </div>
      </div>
    </section>

    <section class="how-it-works-section">
      <h3>工作流程</h3>
      <div class="workflow-steps">
        <div class="step">
          <div class="step-number">1</div>
          <h4>上传简历</h4>
          <p>支持PDF、DOC格式简历上传，系统自动解析并提取关键信息。</p>
        </div>
        <div class="step-arrow">→</div>
        <div class="step">
          <div class="step-number">2</div>
          <h4>信息提取</h4>
          <p>AI大模型自动提取结构化信息，包括基本信息、教育背景、工作经历和技能证书。</p>
        </div>
        <div class="step-arrow">→</div>
        <div class="step">
          <div class="step-number">3</div>
          <h4>人岗匹配</h4>
          <p>输入职位描述，系统计算匹配度并分析优势劣势。</p>
        </div>
        <div class="step-arrow">→</div>
        <div class="step">
          <div class="step-number">4</div>
          <h4>优化建议</h4>
          <p>系统生成个性化简历优化建议，提升简历质量和匹配度。</p>
        </div>
      </div>
    </section>

    <section class="stats-section">
      <h3>系统性能</h3>
      <div class="stats-grid">
        <div class="stat-item">
          <div class="stat-number">90%</div>
          <div class="stat-label">文档解析成功率</div>
        </div>
        <div class="stat-item">
          <div class="stat-number">85%</div>
          <div class="stat-label">信息提取准确率</div>
        </div>
        <div class="stat-item">
          <div class="stat-number">80%</div>
          <div class="stat-label">匹配一致性</div>
        </div>
        <div class="stat-item">
          <div class="stat-number">60s</div>
          <div class="stat-label">平均响应时间</div>
        </div>
      </div>
    </section>
  </div>
</template>

<script>
export default {
  name: 'HomeView',
  methods: {
    navigateTo(path) {
      this.$router.push(path)
    }
  }
}
</script>

<style scoped>
.home-container {
  padding: 20px 0;
}

.hero-section {
  text-align: center;
  padding: 60px 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 12px;
  margin-bottom: 40px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.hero-section h2 {
  font-size: 2.5rem;
  margin-bottom: 20px;
  font-weight: 600;
}

.hero-section p {
  font-size: 1.2rem;
  margin-bottom: 40px;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
}

.hero-buttons {
  display: flex;
  gap: 20px;
  justify-content: center;
}

.features-section {
  margin-bottom: 40px;
}

.features-section h3 {
  text-align: center;
  font-size: 2rem;
  margin-bottom: 40px;
  color: #333;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 30px;
}

.feature-card {
  background: white;
  padding: 30px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  text-align: center;
  transition: transform 0.3s, box-shadow 0.3s;
}

.feature-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
}

.feature-icon {
  color: #409EFF;
  margin-bottom: 20px;
}

.feature-card h4 {
  font-size: 1.3rem;
  margin-bottom: 15px;
  color: #333;
}

.feature-card p {
  color: #666;
  margin-bottom: 20px;
  line-height: 1.6;
}

.how-it-works-section {
  margin-bottom: 40px;
}

.how-it-works-section h3 {
  text-align: center;
  font-size: 2rem;
  margin-bottom: 40px;
  color: #333;
}

.workflow-steps {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 20px;
  margin: 0 20px;
}

.step {
  flex: 1;
  min-width: 200px;
  background: white;
  padding: 30px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  text-align: center;
  position: relative;
}

.step-number {
  width: 40px;
  height: 40px;
  background: #409EFF;
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  margin: 0 auto 20px;
}

.step h4 {
  font-size: 1.1rem;
  margin-bottom: 10px;
  color: #333;
}

.step p {
  color: #666;
  font-size: 0.9rem;
}

.step-arrow {
  font-size: 2rem;
  color: #409EFF;
  font-weight: bold;
  margin: 0 10px;
}

.stats-section {
  background: white;
  padding: 40px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.stats-section h3 {
  text-align: center;
  font-size: 2rem;
  margin-bottom: 40px;
  color: #333;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 30px;
}

.stat-item {
  text-align: center;
}

.stat-number {
  font-size: 2.5rem;
  font-weight: bold;
  color: #409EFF;
  margin-bottom: 10px;
}

.stat-label {
  color: #666;
  font-size: 1rem;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .hero-section h2 {
    font-size: 2rem;
  }

  .hero-buttons {
    flex-direction: column;
    align-items: center;
  }

  .workflow-steps {
    flex-direction: column;
  }

  .step-arrow {
    transform: rotate(90deg);
    margin: 20px 0;
  }
}
</style>
