<template>
  <div class="suggestion-container">
    <h2>💡 简历优化建议</h2>
    <p class="subtitle">输入目标职位，系统将分析简历并生成个性化的优化建议，提升简历质量和求职竞争力。</p>

    <div v-if="!resumeInfo" class="no-resume-section">
      <el-empty
        description="请先上传并解析简历"
        image-size="120"
      >
        <el-button type="primary" @click="navigateTo('/resume')">
          <el-icon><Upload /></el-icon>
          上传简历
        </el-button>
      </el-empty>
    </div>

    <div v-else class="suggestion-section">
      <div class="target-position-section">
        <h3>目标职位</h3>
        <el-input
          v-model="targetPosition"
          placeholder="例如：前端开发工程师"
        />
        <div class="suggestion-button">
          <el-button type="primary" size="large" @click="generateSuggestions">
            <el-icon><Lightbulb /></el-icon>
            生成优化建议
          </el-button>
        </div>
      </div>

      <el-divider />

      <div v-if="suggestions" class="result-section">
        <h3>优化建议</h3>
        <el-alert
          title="建议生成成功"
          type="success"
          show-icon
          :closable="false"
        />

        <div class="suggestions-tabs">
          <el-tabs type="border-card">
            <el-tab-pane label="技能提升">
              <div v-if="suggestions.技能提升 && suggestions.技能提升.length > 0">
                <ul class="suggestion-list">
                  <li v-for="(suggestion, index) in suggestions.技能提升" :key="index">
                    <el-tag type="primary" effect="light">技能提升</el-tag>
                    {{ suggestion }}
                  </li>
                </ul>
              </div>
              <div v-else>
                <el-empty description="暂无技能提升建议" />
              </div>
            </el-tab-pane>

            <el-tab-pane label="表述优化">
              <div v-if="suggestions.表述优化 && suggestions.表述优化.length > 0">
                <ul class="suggestion-list">
                  <li v-for="(suggestion, index) in suggestions.表述优化" :key="index">
                    <el-tag type="success" effect="light">表述优化</el-tag>
                    {{ suggestion }}
                  </li>
                </ul>
              </div>
              <div v-else>
                <el-empty description="暂无表述优化建议" />
              </div>
            </el-tab-pane>

            <el-tab-pane label="关键词优化">
              <div v-if="suggestions.关键词优化 && suggestions.关键词优化.length > 0">
                <ul class="suggestion-list">
                  <li v-for="(suggestion, index) in suggestions.关键词优化" :key="index">
                    <el-tag type="warning" effect="light">关键词优化</el-tag>
                    {{ suggestion }}
                  </li>
                </ul>
              </div>
              <div v-else>
                <el-empty description="暂无关键词优化建议" />
              </div>
            </el-tab-pane>

            <el-tab-pane label="结构优化">
              <div v-if="suggestions.结构优化 && suggestions.结构优化.length > 0">
                <ul class="suggestion-list">
                  <li v-for="(suggestion, index) in suggestions.结构优化" :key="index">
                    <el-tag type="info" effect="light">结构优化</el-tag>
                    {{ suggestion }}
                  </li>
                </ul>
              </div>
              <div v-else>
                <el-empty description="暂无结构优化建议" />
              </div>
            </el-tab-pane>

            <el-tab-pane label="内容增强">
              <div v-if="suggestions.内容增强 && suggestions.内容增强.length > 0">
                <ul class="suggestion-list">
                  <li v-for="(suggestion, index) in suggestions.内容增强" :key="index">
                    <el-tag type="danger" effect="light">内容增强</el-tag>
                    {{ suggestion }}
                  </li>
                </ul>
              </div>
              <div v-else>
                <el-empty description="暂无内容增强建议" />
              </div>
            </el-tab-pane>
          </el-tabs>
        </div>

        <div class="action-buttons">
          <el-button type="primary" @click="navigateTo('/resume')">
            <el-icon><Document /></el-icon>
            重新解析简历
          </el-button>
          <el-button type="success" @click="navigateTo('/match')">
            <el-icon><DataAnalysis /></el-icon>
            人岗匹配分析
          </el-button>
        </div>
      </div>
    </div>

    <el-loading v-if="loading" :fullscreen="true" text="正在生成优化建议..." />
  </div>
</template>

<script>
export default {
  name: 'SuggestionView',
  data() {
    return {
      targetPosition: '',
      suggestions: null,
      resumeInfo: null,
      loading: false
    }
  },
  mounted() {
    // 从sessionStorage获取简历信息
    const storedResumeInfo = sessionStorage.getItem('resumeInfo')
    if (storedResumeInfo) {
      this.resumeInfo = JSON.parse(storedResumeInfo)
    }
  },
  methods: {
    generateSuggestions() {
      this.loading = true
      // 模拟API调用
      setTimeout(() => {
        this.loading = false
        this.suggestions = {
          '技能提升': [
            '针对前端开发工程师职位，建议补充以下技能：Vue、Node.js、TypeScript',
            '建议提升通用技能：团队协作、沟通能力、问题解决'
          ],
          '表述优化': [
            '工作经历的职责描述建议使用量化指标，如"提升效率20%"、"管理10人团队"等，增强说服力',
            '建议使用行动动词开头，如"负责..."、"主导..."、"优化..."等，增强表述力度'
          ],
          '关键词优化': [
            '建议在简历中融入以下通用关键词：团队协作、沟通能力、问题解决、学习能力',
            '针对前端开发职位，建议添加以下关键词：React、Vue、JavaScript、前端框架'
          ],
          '结构优化': [
            '建议按时间倒序排列教育背景和工作经历，最新的放在前面',
            '建议将与目标职位最相关的信息放在简历前面，突出重点'
          ],
          '内容增强': [
            '建议添加项目经验信息，详细描述参与的项目、担任的角色和取得的成果',
            '建议添加具体的工作成果，使用量化指标展示工作业绩'
          ]
        }
        this.$message.success('优化建议生成成功')
      }, 2000)
    },
    navigateTo(path) {
      this.$router.push(path)
    }
  }
}
</script>

<style scoped>
.suggestion-container {
  background: white;
  padding: 30px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.subtitle {
  color: #666;
  margin-bottom: 30px;
}

.no-resume-section {
  padding: 60px 0;
  text-align: center;
}

.target-position-section {
  margin-bottom: 30px;
}

.target-position-section h3 {
  margin-bottom: 15px;
  color: #333;
}

.suggestion-button {
  margin-top: 20px;
  text-align: center;
}

.result-section {
  margin-top: 30px;
}

.suggestions-tabs {
  margin-top: 20px;
}

.suggestion-list {
  list-style: none;
  padding: 0;
}

.suggestion-list li {
  margin-bottom: 15px;
  padding: 15px;
  background: #f9fafc;
  border-radius: 8px;
  border-left: 4px solid #409EFF;
}

.action-buttons {
  margin-top: 30px;
  display: flex;
  gap: 15px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .suggestion-container {
    padding: 20px;
  }

  .action-buttons {
    flex-direction: column;
  }
}
</style>
