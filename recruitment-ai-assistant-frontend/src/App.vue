<template>
  <div class="app-container">
    <!-- 顶部导航栏 -->
    <header class="app-header">
      <h1>人事招聘AI助手</h1>
      <nav>
        <router-link to="/" class="nav-link">首页</router-link>
        <router-link to="/resume" class="nav-link">简历解析</router-link>
        <router-link to="/match" class="nav-link">人岗匹配分析</router-link>
        <router-link to="/suggestion" class="nav-link">简历优化建议</router-link>
      </nav>
    </header>

    <!-- 主要内容区域 -->
    <main class="app-main">
      <router-view></router-view>
    </main>

    <!-- 页脚 -->
    <footer class="app-footer">
      <p>© 2026 人事招聘AI助手 | 版本 1.0.0</p>
    </footer>
  </div>
</template>

<script>
export default {
  name: 'App'
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  line-height: 1.6;
  color: #333;
  background-color: #f5f7fa;
}

.app-container {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.app-header {
  background-color: #409EFF;
  color: white;
  padding: 0 20px;
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.app-header h1 {
  font-size: 1.5rem;
  font-weight: 600;
}

nav {
  display: flex;
  gap: 20px;
}

.nav-link {
  color: white;
  text-decoration: none;
  font-size: 1rem;
  padding: 8px 12px;
  border-radius: 4px;
  transition: background-color 0.3s;
}

.nav-link:hover {
  background-color: rgba(255, 255, 255, 0.2);
}

.app-main {
  flex: 1;
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
  width: 100%;
}

.app-footer {
  background-color: #f0f2f5;
  padding: 10px 20px;
  text-align: center;
  border-top: 1px solid #e4e7ed;
  margin-top: auto;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .app-header {
    flex-direction: column;
    height: auto;
    padding: 10px;
  }

  nav {
    margin-top: 10px;
    gap: 10px;
  }

  .app-main {
    padding: 10px;
  }
}
</style>
