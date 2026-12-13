<script setup>
import { useRoute } from 'vue-router'

const route = useRoute()

const navigation = [
  {
    title: 'Dashboard',
    path: '/',
    icon: '⌂'
  },
  {
    title: 'Standard Calculator',
    path: '/standard',
    icon: '＋'
  },
  {
    title: 'Scientific Calculator',
    path: '/scientific',
    icon: '∑'
  },
  {
    title: 'Sales Calculator',
    path: '/sales',
    icon: '₹'
  },
  {
    title: 'GST Calculator',
    path: '/gst',
    icon: '%'
  },
  {
    title: 'Profit & Loss',
    path: '/profit-loss',
    icon: '↗'
  },
  {
    title: 'Margin & Markup',
    path: '/margin-markup',
    icon: '◈'
  },
  {
    title: 'Currency Converter',
    path: '/currency',
    icon: '⇄'
  }
]
</script>

<template>
  <aside class="sidebar">
    <div class="sidebar-brand">
      <div class="brand-icon">SC</div>

      <div>
        <h2>SALESCALCULATOR</h2>
        <p>Business Suite</p>
      </div>
    </div>

    <nav class="sidebar-navigation">
      <p class="navigation-label">MAIN MENU</p>

      <RouterLink
        v-for="item in navigation"
        :key="item.path"
        :to="item.path"
        class="navigation-item"
        :class="{ active: route.path === item.path }"
      >
        <span class="navigation-icon">{{ item.icon }}</span>
        <span>{{ item.title }}</span>
      </RouterLink>

      <p class="navigation-label tools-label">TOOLS</p>

      <RouterLink
        to="/history"
        class="navigation-item"
        :class="{ active: route.path === '/history' }"
      >
        <span class="navigation-icon">◷</span>
        <span>History</span>
      </RouterLink>

      <RouterLink
        to="/settings"
        class="navigation-item"
        :class="{ active: route.path === '/settings' }"
      >
        <span class="navigation-icon">⚙</span>
        <span>Settings</span>
      </RouterLink>
    </nav>

    <div class="sidebar-footer">
      <p>Smart Calculations.</p>
      <p>Better Business Decisions.</p>
    </div>
  </aside>
</template>

<style scoped>
.sidebar {
  width: 260px;
  min-height: 100vh;
  background: var(--surface);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  padding: 25px 16px;
}

.sidebar-brand {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 5px 8px 30px;
  border-bottom: 1px solid var(--border);
}

.brand-icon {
  width: 42px;
  height: 42px;
  display: grid;
  place-items: center;
  background: var(--primary);
  color: white;
  font-weight: 700;
  border-radius: 10px;
}

.sidebar-brand h2 {
  font-size: 13px;
  color: var(--primary);
}

.sidebar-brand p {
  font-size: 12px;
}

.sidebar-navigation {
  padding-top: 25px;
}

.navigation-label {
  color: var(--text-secondary);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 1px;
  padding: 0 10px;
  margin-bottom: 12px;
}

.navigation-item {
  display: flex;
  align-items: center;
  gap: 13px;
  padding: 12px;
  margin-bottom: 5px;
  border-radius: var(--radius-md);
  color: var(--text-secondary);
  font-size: 14px;
  transition: 0.2s;
}

.navigation-item:hover {
  background: var(--primary-light);
  color: var(--primary);
}

.navigation-item.active {
  background: var(--primary-light);
  color: var(--primary);
  font-weight: 600;
}

.navigation-icon {
  width: 22px;
  text-align: center;
  font-size: 19px;
}

.tools-label {
  margin-top: 30px;
}

.sidebar-footer {
  margin-top: auto;
  padding: 18px 10px 5px;
  border-top: 1px solid var(--border);
  font-size: 12px;
}

@media (max-width: 768px) {
  .sidebar {
    width: 100%;
    min-height: auto;
  }
}
</style>