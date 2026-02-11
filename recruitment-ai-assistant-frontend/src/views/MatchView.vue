<template>
  <div class="match-container">
    <h2>🎯 人岗匹配分析</h2>
    <p class="subtitle">输入职位描述，系统将分析简历与职位的匹配度，并提供详细的分析结果。</p>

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

    <div v-else class="match-section">
      <div class="job-description-section">
        <h3>职位描述</h3>
        <el-input
          v-model="jobDescription"
          type="textarea"
          :rows="8"
          placeholder="请输入职位的详细要求，包括职责、技能要求、经验要求等..."
        />
        <div class="match-button">
          <el-button type="primary" size="large" @click="startMatchAnalysis" :disabled="!jobDescription">
            <el-icon><DataAnalysis /></el-icon>
            开始匹配分析
          </el-button>
        </div>
      </div>

      <el-divider />

      <div v-if="matchResult" class="result-section">
        <h3>匹配分析结果</h3>
        <el-alert
          :title="`匹配度: ${matchResult.match_score}%`"
          :type="getMatchLevelType(matchResult.match_score)"
          show-icon
          :closable="false"
        />

        <div class="match-score-card">
          <h4>匹配维度得分</h4>
          <el-row :gutter="20">
            <el-col :span="12">
              <el-progress
                type="dashboard"
                :percentage="matchResult.skill_match_score"
                :color="getProgressColor(matchResult.skill_match_score)"
              />
              <div class="progress-label">技能匹配</div>
            </el-col>
            <el-col :span="12">
              <el-progress
                type="dashboard"
                :percentage="matchResult.experience_match_score"
                :color="getProgressColor(matchResult.experience_match_score)"
              />
              <div class="progress-label">经验匹配</div>
            </el-col>
            <el-col :span="12">
              <el-progress
                type="dashboard"
                :percentage="matchResult.education_match_score"
                :color="getProgressColor(matchResult.education_match_score)"
              />
              <div class="progress-label">学历匹配</div>
            </el-col>
            <el-col :span="12">
              <el-progress
                type="dashboard"
                :percentage="matchResult.certification_match_score"
                :color="getProgressColor(matchResult.certification_match_score)"
              />
              <div class="progress-label">证书匹配</div>
            </el-col>
          </el-row>
        </div>

        <div class="analysis-card">
          <el-collapse>
            <el-collapse-item title="优势分析">
              <div v-if="matchResult.strengths">
                <ul>
                  <li v-for="(strength, index) in matchResult.strengths" :key="index">
                    <el-tag type="success" effect="plain" size="small">优势</el-tag>
                    {{ strength }}
                  </li>
                </ul>
              </div>
              <div v-else>
                <el-empty description="暂无优势分析" />
              </div>
            </el-collapse-item>
            <el-collapse-item title="劣势分析">
              <div v-if="matchResult.weaknesses">
                <ul>
                  <li v-for="(weakness, index) in matchResult.weaknesses" :key="index">
                    <el-tag type="danger" effect="plain" size="small">劣势</el-tag>
                    {{ weakness }}
                  </li>
                </ul>
              </div>
              <div v-else>
                <el-empty description="暂无劣势分析" />
              </div>
            </el-collapse-item>
            <el-collapse-item title="匹配建议">
              <div v-if="matchResult.recommendation">
                <el-alert
                  :title="matchResult.recommendation"
                  type="info"
                  show-icon
                  :closable="false"
                />
              </div>
              <div v-else>
                <el-empty description="暂无匹配建议" />
              </div>
            </el-collapse-item>
          </el-collapse>
        </div>

        <div class="action-buttons">
          <el-button type="primary" @click="navigateTo('/resume')">
            <el-icon><Document /></el-icon>
            重新解析简历
          </el-button>
          <el-button type="success" @click="navigateTo('/suggestion')">
            <el-icon><Lightbulb /></el-icon>
            获取优化建议
          </el-button>
        </div>
      </div>
    </div>

    <el-loading v-if="loading" :fullscreen="true" text="正在分析匹配度..." />
  </div>
</template>

<script>
export default {
  name: 'MatchView',
  data() {
    return {
      jobDescription: '',
      matchResult: null,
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
    startMatchAnalysis() {
      this.loading = true
      // 模拟API调用
      setTimeout(() => {
        this.loading = false
        this.matchResult = {
          match_score: 85.5,
          skill_match_score: 90,
          experience_match_score: 85,
          education_match_score: 90,
          certification_match_score: 70,
          responsibility_match_score: 85,
          strengths: [
            '具备职位要求的核心技能：HTML、CSS、JavaScript、React',
            '工作经验与职位要求匹配度高',
            '教育背景符合职位要求'
          ],
          weaknesses: [
            '缺少以下技能：Vue、Node.js',
            '缺少相关资格证书'
          ],
          recommendation: '推荐面试：简历与职位要求匹配度高，具备核心技能和经验'
        }
        this.$message.success('匹配分析完成')
      }, 2000)
    },
    getMatchLevelType(score) {
      if (score >= 90) return 'success'
      if (score >= 80) return 'primary'
      if (score >= 70) return 'warning'
      return 'danger'
    },
    getProgressColor(score) {
      if (score >= 90) return '#67C23A'
      if (score >= 80) return '#409EFF'
      if (score >= 70) return '#E6A23C'
      return '#F56C6C'
    },
    navigateTo(path) {
      this.$router.push(path)
    }
  }
}
</script>

<style scoped>
.match-container {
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

.job-description-section {
  margin-bottom: 30px;
}

.job-description-section h3 {
  margin-bottom: 15px;
  color: #333;
}

.match-button {
  margin-top: 20px;
  text-align: center;
}

.result-section {
  margin-top: 30px;
}

.match-score-card {
  background: #f9fafc;
  padding: 30px;
  border-radius: 8px;
  margin-bottom: 30px;
}

.match-score-card h4 {
  margin-bottom: 20px;
  text-align: center;
  color: #333;
}

.progress-label {
  text-align: center;
  margin-top: 10px;
  color: #666;
  font-size: 0.9rem;
}

.analysis-card {
  margin-bottom: 30px;
}

.action-buttons {
  margin-top: 30px;
  display: flex;
  gap: 15px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .match-container {
    padding: 20px;
  }

  .match-score-card {
    padding: 20px;
  }

  .action-buttons {
    flex-direction: column;
  }
}
</style>
