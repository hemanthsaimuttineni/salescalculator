import { createApp } from 'vue'
import router from './router'
import './style.css'
import App from './App.vue'

// Restore saved application theme
const savedTheme = localStorage.getItem('theme') || 'light'

document.documentElement.setAttribute('data-theme', savedTheme)

// Initialize Vue application
const app = createApp(App)

app.use(router)
app.mount('#app')