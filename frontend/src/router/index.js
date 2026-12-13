import { createRouter, createWebHistory } from 'vue-router'
import MainLayout from '../components/layout/MainLayout.vue'

const routes = [
  {
    path: '/',
    component: MainLayout,
    children: [
      {
        path: '',
        name: 'Dashboard',
        component: () => import('../pages/Dashboard.vue')
      },
      {
        path: 'standard',
        name: 'StandardCalculator',
        component: () => import('../pages/StandardCalculator.vue')
      },
      {
        path: 'scientific',
        name: 'ScientificCalculator',
        component: () => import('../pages/ScientificCalculator.vue')
      },
      {
        path: 'sales',
        name: 'SalesCalculator',
        component: () => import('../pages/SalesCalculator.vue')
      },
      {
        path: 'gst',
        name: 'GSTCalculator',
        component: () => import('../pages/GSTCalculator.vue')
      },
      {
        path: 'profit-loss',
        name: 'ProfitLoss',
        component: () => import('../pages/ProfitLoss.vue')
      },
      {
        path: 'margin-markup',
        name: 'MarginMarkup',
        component: () => import('../pages/MarginMarkup.vue')
      },
      {
        path: 'currency',
        name: 'CurrencyConverter',
        component: () => import('../pages/CurrencyConverter.vue')
      },
      {
        path: 'history',
        name: 'History',
        component: () => import('../pages/History.vue')
      },
      {
        path: 'settings',
        name: 'Settings',
        component: () => import('../pages/Settings.vue')
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router