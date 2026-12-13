<script setup>
const calculatorModules = [
  {
    title: 'Standard Calculator',
    description: 'Perform basic arithmetic calculations.',
    route: '/standard',
    icon: '＋'
  },
  {
    title: 'Scientific Calculator',
    description: 'Advanced mathematical and scientific operations.',
    route: '/scientific',
    icon: '∑'
  },
  {
    title: 'Sales Calculator',
    description: 'Calculate revenue, cost, profit and commission.',
    route: '/sales',
    icon: '₹'
  },
  {
    title: 'GST Calculator',
    description: 'Calculate GST with tax breakdowns.',
    route: '/gst',
    icon: '%'
  },
  {
    title: 'Profit & Loss',
    description: 'Analyze business profit and loss.',
    route: '/profit-loss',
    icon: '↗'
  },
  {
    title: 'Margin & Markup',
    description: 'Calculate profit margins and markups.',
    route: '/margin-markup',
    icon: '◈'
  }
]

const dashboardStats = [
  {
    title: 'Calculator Modules',
    value: '6',
    description: 'Available calculation tools',
    icon: '▦'
  },
  {
    title: 'Backend APIs',
    value: '6',
    description: 'Calculation API modules',
    icon: '⌘'
  },
  {
    title: 'Calculation History',
    value: 'Coming Soon',
    description: 'Saved calculations',
    icon: '◷'
  },
  {
    title: 'Application Status',
    value: 'Ready',
    description: 'Frontend dashboard active',
    icon: '✓'
  }
]

const recentActivities = [
  {
    title: 'Standard Calculator',
    description: 'Basic arithmetic calculations',
    icon: '＋',
    status: 'Available'
  },
  {
    title: 'Scientific Calculator',
    description: 'Advanced mathematical operations',
    icon: '∑',
    status: 'Available'
  },
  {
    title: 'Sales Calculator',
    description: 'Revenue, profit and commission',
    icon: '₹',
    status: 'Available'
  },
  {
    title: 'GST Calculator',
    description: 'GST calculations and tax breakdowns',
    icon: '%',
    status: 'Available'
  }
]
</script>

<template>
  <main class="dashboard">

    <!-- Dashboard Header -->
    <header class="dashboard-header">
      <div>
        <h1>SALESCALCULATOR</h1>
        <p>Smart Calculations. Better Business Decisions.</p>
      </div>

      <div class="header-status">
        <span class="status-indicator"></span>
        System Ready
      </div>
    </header>

    <!-- Welcome Section -->
    <section class="welcome-section">
      <h2>Welcome to your Business Calculator</h2>
      <p>
        Choose a calculator to simplify your mathematical
        and business calculations.
      </p>
    </section>

    <!-- Statistics Section -->
    <section class="stats-section">

      <div
        v-for="stat in dashboardStats"
        :key="stat.title"
        class="stat-card"
      >
        <div class="stat-icon">
          {{ stat.icon }}
        </div>

        <div class="stat-content">
          <p>{{ stat.title }}</p>
          <h3>{{ stat.value }}</h3>
          <span>{{ stat.description }}</span>
        </div>
      </div>

    </section>

    <!-- Calculator Modules -->
    <section class="calculator-section">

      <div class="section-heading">
        <div>
          <h2>Calculator Modules</h2>
          <p>Select a module to start calculating.</p>
        </div>
      </div>

      <div class="calculator-grid">

        <RouterLink
          v-for="module in calculatorModules"
          :key="module.route"
          :to="module.route"
          class="calculator-card"
        >
          <div class="card-icon">
            {{ module.icon }}
          </div>

          <h3>{{ module.title }}</h3>

          <p>{{ module.description }}</p>

          <span class="card-link">
            Open Calculator →
          </span>
        </RouterLink>

      </div>

    </section>

    <!-- Recent Activity -->
    <section class="activity-section">

      <div class="section-heading">
        <div>
          <h2>Recent Activity</h2>
          <p>Your calculator workspace overview.</p>
        </div>
      </div>

      <div class="activity-list">

        <div
          v-for="activity in recentActivities"
          :key="activity.title"
          class="activity-item"
        >
          <div class="activity-icon">
            {{ activity.icon }}
          </div>

          <div class="activity-details">
            <h3>{{ activity.title }}</h3>
            <p>{{ activity.description }}</p>
          </div>

          <span class="activity-status">
            {{ activity.status }}
          </span>
        </div>

      </div>

    </section>

  </main>
</template>

<style scoped>

/* Main Dashboard */

.dashboard {
  max-width: 1400px;
  margin: 0 auto;
  padding: 35px 30px;
}

/* Header */

.dashboard-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 25px;
  border-bottom: 1px solid var(--border);
}

.dashboard-header h1 {
  color: var(--primary);
  font-size: 28px;
  font-weight: 700;
}

.dashboard-header p {
  margin-top: 5px;
  font-size: 14px;
}

.header-status {
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--success);
  font-size: 13px;
  font-weight: 600;
}

.status-indicator {
  width: 9px;
  height: 9px;
  background: var(--success);
  border-radius: 50%;
}

/* Welcome Section */

.welcome-section {
  margin: 35px 0;
}

.welcome-section h2 {
  font-size: 25px;
  margin-bottom: 10px;
}

.welcome-section p {
  font-size: 14px;
}

/* Common Section Heading */

.section-heading {
  margin-bottom: 20px;
}

.section-heading h2 {
  font-size: 23px;
  margin-bottom: 6px;
}

.section-heading p {
  font-size: 14px;
}

/* Statistics */

.stats-section {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 20px;
  margin: 30px 0 40px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 22px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  transition: transform 0.2s;
}

.stat-card:hover {
  transform: translateY(-3px);
}

.stat-icon {
  display: grid;
  place-items: center;
  min-width: 48px;
  height: 48px;
  background: var(--primary-light);
  color: var(--primary);
  border-radius: var(--radius-md);
  font-size: 23px;
}

.stat-content p {
  font-size: 12px;
  margin-bottom: 5px;
}

.stat-content h3 {
  font-size: 21px;
  margin-bottom: 4px;
}

.stat-content span {
  color: var(--text-secondary);
  font-size: 11px;
}

/* Calculator Modules */

.calculator-section {
  margin-top: 35px;
}

.calculator-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 22px;
  margin-top: 22px;
}

.calculator-card {
  display: block;
  padding: 25px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  transition: transform 0.2s, box-shadow 0.2s;
}

.calculator-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-md);
}

.card-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  margin-bottom: 18px;
  background: var(--primary-light);
  color: var(--primary);
  border-radius: var(--radius-md);
  font-size: 25px;
}

.calculator-card h3 {
  margin-bottom: 8px;
  font-size: 17px;
}

.calculator-card p {
  min-height: 45px;
  font-size: 14px;
}

.card-link {
  display: inline-block;
  margin-top: 18px;
  color: var(--primary);
  font-size: 14px;
  font-weight: 600;
}

/* Recent Activity */

.activity-section {
  margin-top: 45px;
}

.activity-list {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: var(--shadow-sm);
}

.activity-item {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 18px 22px;
  border-bottom: 1px solid var(--border);
}

.activity-item:last-child {
  border-bottom: none;
}

.activity-icon {
  display: grid;
  place-items: center;
  width: 42px;
  height: 42px;
  background: var(--primary-light);
  color: var(--primary);
  border-radius: var(--radius-md);
  font-size: 20px;
}

.activity-details {
  flex: 1;
}

.activity-details h3 {
  font-size: 15px;
  margin-bottom: 4px;
}

.activity-details p {
  font-size: 13px;
}

.activity-status {
  padding: 5px 11px;
  background: #dcfce7;
  color: #15803d;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
}

/* Responsive Design */

@media (max-width: 1100px) {
  .stats-section {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .calculator-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 650px) {
  .dashboard {
    padding: 25px 18px;
  }

  .dashboard-header {
    align-items: flex-start;
    flex-direction: column;
    gap: 15px;
  }

  .dashboard-header h1 {
    font-size: 23px;
  }

  .stats-section {
    grid-template-columns: 1fr;
  }

  .calculator-grid {
    grid-template-columns: 1fr;
  }

  .activity-item {
    padding: 15px;
    gap: 10px;
  }

  .activity-status {
    font-size: 10px;
  }
}

</style>