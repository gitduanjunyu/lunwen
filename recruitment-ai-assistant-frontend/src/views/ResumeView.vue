<template>
  <div class="resume-container">
    <h2>📄 简历解析</h2>
    <p class="subtitle">上传PDF或DOC格式的简历，系统将自动解析并提取关键信息。</p>

    <div class="upload-section">
      <el-upload
        class="upload-demo"
        action="/api/resumes/upload"
        :on-success="handleUploadSuccess"
        :on-error="handleUploadError"
        :on-change="handleFileChange"
        :file-list="fileList"
        :auto-upload="false"
        :limit="1"
        accept=".pdf,.doc,.docx"
        ref="upload"
      >
        <el-button type="primary">
          <el-icon><Upload /></el-icon>
          选择文件
        </el-button>
        <template #tip>
          <div class="el-upload__tip">
            支持PDF、DOC、DOCX格式文件，单个文件大小不超过10MB
          </div>
        </template>
      </el-upload>
      <div class="upload-buttons">
        <el-button type="success" @click="submitUpload" :disabled="!fileList.length">
          <el-icon><Document /></el-icon>
          开始解析
        </el-button>
        <el-button type="info" @click="downloadTemplate">
          <el-icon><Download /></el-icon>
          导出简历模板
        </el-button>
      </div>
    </div>

    <el-divider />

    <div v-if="resumeInfo" class="result-section">
      <h3>解析结果</h3>
      <el-alert
        title="解析成功"
        type="success"
        show-icon
        :closable="false"
      />

      <div class="info-tabs">
        <el-tabs type="border-card">
          <el-tab-pane label="基本信息">
            <el-descriptions :column="3" border>
              <el-descriptions-item label="姓名">{{ resumeInfo.basicInfo?.name || '-' }}</el-descriptions-item>
              <el-descriptions-item label="性别">{{ resumeInfo.basicInfo?.gender || '-' }}</el-descriptions-item>
              <el-descriptions-item label="年龄">{{ resumeInfo.basicInfo?.age || '-' }}</el-descriptions-item>
              <el-descriptions-item label="电话">{{ resumeInfo.basicInfo?.phone || '-' }}</el-descriptions-item>
              <el-descriptions-item label="邮箱">{{ resumeInfo.basicInfo?.email || '-' }}</el-descriptions-item>
              <el-descriptions-item label="求职意向">{{ resumeInfo.basicInfo?.jobIntention || '-' }}</el-descriptions-item>
              <el-descriptions-item label="期望薪资">{{ resumeInfo.basicInfo?.expectedSalary || '-' }}</el-descriptions-item>
              <el-descriptions-item label="所在地">{{ resumeInfo.basicInfo?.location || '-' }}</el-descriptions-item>
            </el-descriptions>
          </el-tab-pane>

          <el-tab-pane label="教育背景">
            <div v-if="resumeInfo.educations && resumeInfo.educations.length > 0">
              <el-timeline>
                <el-timeline-item
                  v-for="(edu, index) in resumeInfo.educations"
                  :key="index"
                  :timestamp="edu.graduationTime || '未知'"
                  type="primary"
                  placement="top"
                >
                  <el-card>
                    <h4>{{ edu.school }} - {{ edu.major }}</h4>
                    <p>学历：{{ edu.degree || '-' }}</p>
                    <p v-if="edu.honors">荣誉奖项：{{ edu.honors }}</p>
                  </el-card>
                </el-timeline-item>
              </el-timeline>
            </div>
            <div v-else>
              <el-empty description="暂无教育背景信息" />
            </div>
          </el-tab-pane>

          <el-tab-pane label="工作经历">
            <div v-if="resumeInfo.workExperiences && resumeInfo.workExperiences.length > 0">
              <el-timeline>
                <el-timeline-item
                  v-for="(exp, index) in resumeInfo.workExperiences"
                  :key="index"
                  :timestamp="exp.startEndTime || '未知'"
                  type="success"
                  placement="top"
                >
                  <el-card>
                    <h4>{{ exp.companyName }} - {{ exp.position }}</h4>
                    <p v-if="exp.workYears">工作年限：{{ exp.workYears }}</p>
                    <div v-if="exp.coreResponsibilities">
                      <p><strong>核心职责：</strong></p>
                      <p>{{ exp.coreResponsibilities }}</p>
                    </div>
                    <div v-if="exp.workAchievements">
                      <p><strong>工作成果：</strong></p>
                      <p>{{ exp.workAchievements }}</p>
                    </div>
                  </el-card>
                </el-timeline-item>
              </el-timeline>
            </div>
            <div v-else>
              <el-empty description="暂无工作经历信息" />
            </div>
          </el-tab-pane>

          <el-tab-pane label="技能证书">
            <div v-if="resumeInfo.skills && resumeInfo.skills.length > 0">
              <!-- 专业技能 -->
              <div v-if="resumeInfo.skills.filter(s => s.skillType === '专业技能').length > 0">
                <h4>专业技能</h4>
                <el-tag
                  v-for="(skill, index) in resumeInfo.skills.filter(s => s.skillType === '专业技能')"
                  :key="index"
                  type="primary"
                  effect="light"
                  style="margin: 5px"
                >
                  {{ skill.skillName }} ({{ skill.skillLevel }})
                </el-tag>
              </div>
              
              <!-- 语言能力 -->
              <div v-if="resumeInfo.skills.filter(s => s.skillType === '语言能力').length > 0">
                <h4 style="margin-top: 20px">语言能力</h4>
                <el-tag
                  v-for="(skill, index) in resumeInfo.skills.filter(s => s.skillType === '语言能力')"
                  :key="index"
                  type="success"
                  effect="light"
                  style="margin: 5px"
                >
                  {{ skill.skillName }} ({{ skill.skillLevel }})
                </el-tag>
              </div>
              
              <!-- 资格证书 -->
              <div v-if="resumeInfo.skills.filter(s => s.skillType === '资格证书').length > 0">
                <h4 style="margin-top: 20px">资格证书</h4>
                <el-tag
                  v-for="(skill, index) in resumeInfo.skills.filter(s => s.skillType === '资格证书')"
                  :key="index"
                  type="warning"
                  effect="light"
                  style="margin: 5px"
                >
                  {{ skill.skillName }} ({{ skill.skillLevel }})
                </el-tag>
              </div>
              
              <!-- 项目经验 -->
              <div v-if="resumeInfo.skills.filter(s => s.skillType === '项目经验').length > 0">
                <h4 style="margin-top: 20px">项目经验</h4>
                <el-tag
                  v-for="(skill, index) in resumeInfo.skills.filter(s => s.skillType === '项目经验')"
                  :key="index"
                  type="info"
                  effect="light"
                  style="margin: 5px"
                >
                  {{ skill.skillName }} ({{ skill.skillLevel }})
                </el-tag>
              </div>
            </div>
            <div v-else>
              <el-empty description="暂无技能证书信息" />
            </div>
          </el-tab-pane>
        </el-tabs>
      </div>

      <div class="action-buttons">
        <el-button type="primary" @click="navigateTo('/match')">
          <el-icon><DataAnalysis /></el-icon>
          人岗匹配分析
        </el-button>
        <el-button type="success" @click="navigateTo('/suggestion')">
          <el-icon><Lightbulb /></el-icon>
          简历优化建议
        </el-button>
      </div>
    </div>

    <el-loading v-if="loading" :fullscreen="true" text="正在解析简历..." />
  </div>
</template>

<script>
export default {
  name: 'ResumeView',
  data() {
    return {
      fileList: [],
      resumeInfo: null,
      loading: false
    }
  },
  methods: {
    handleFileChange(file, fileList) {
      this.fileList = fileList
    },
    submitUpload() {
      this.loading = true
      this.$refs.upload.submit()
    },
    handleUploadSuccess(response, file) {
      this.loading = false
      this.resumeInfo = response
      this.$message.success('简历解析成功')
    },
    handleUploadError(err) {
      this.loading = false
      console.error('上传错误:', err)
      let errorMessage = '简历解析失败，请重试'
      if (err && err.response) {
        errorMessage = `上传失败: ${err.response.data || '服务器内部错误'}`
      } else if (err && err.message) {
        errorMessage = `上传失败: ${err.message}`
      }
      this.$message.error(errorMessage)
    },
    downloadTemplate() {
      // 下载简历模板
      window.open('/api/templates/resume-template.docx', '_blank')
    },
    navigateTo(path) {
      // 保存简历信息到sessionStorage，供其他页面使用
      if (this.resumeInfo) {
        sessionStorage.setItem('resumeInfo', JSON.stringify(this.resumeInfo))
      }
      this.$router.push(path)
    }
  }
}
</script>

<style scoped>
.resume-container {
  background: white;
  padding: 30px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.subtitle {
  color: #666;
  margin-bottom: 30px;
}

.upload-section {
  margin-bottom: 30px;
  padding: 30px;
  background: #f9fafc;
  border-radius: 8px;
  border: 2px dashed #dcdfe6;
  text-align: center;
}

.upload-demo {
  margin-bottom: 20px;
}

.upload-buttons {
  display: flex;
  justify-content: center;
  gap: 15px;
  margin-top: 20px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .upload-buttons {
    flex-direction: column;
    align-items: center;
  }
}

.result-section {
  margin-top: 30px;
}

.info-tabs {
  margin-top: 20px;
}

.action-buttons {
  margin-top: 30px;
  display: flex;
  gap: 15px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .resume-container {
    padding: 20px;
  }

  .upload-section {
    padding: 20px;
  }

  .action-buttons {
    flex-direction: column;
  }
}
</style>
