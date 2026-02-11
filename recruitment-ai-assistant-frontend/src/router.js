import { createRouter, createWebHistory } from 'vue-router'
import HomeView from './views/HomeView.vue'
import ResumeView from './views/ResumeView.vue'
import MatchView from './views/MatchView.vue'
import SuggestionView from './views/SuggestionView.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    component: HomeView
  },
  {
    path: '/resume',
    name: 'resume',
    component: ResumeView
  },
  {
    path: '/match',
    name: 'match',
    component: MatchView
  },
  {
    path: '/suggestion',
    name: 'suggestion',
    component: SuggestionView
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
