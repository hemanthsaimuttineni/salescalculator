<script setup>
import { ref } from 'vue'

const theme = ref(localStorage.getItem('theme') || 'light')

function changeTheme(selectedTheme) {
  theme.value = selectedTheme

  document.documentElement.setAttribute('data-theme', selectedTheme)

  localStorage.setItem('theme', selectedTheme)
}
</script>

<template>
  <div class="settings-page">

    <div class="page-header">
      <h1>Application Settings</h1>
      <p>Customize your SALESCALCULATOR experience.</p>
    </div>

    <!-- Appearance Settings -->
    <section class="settings-card">

      <div class="section-heading">
        <h2>Appearance</h2>
        <p>Customize the visual appearance of the application.</p>
      </div>

      <div class="setting-row">
        <div>
          <h3>Application Theme</h3>
          <p>Choose your preferred application theme.</p>
        </div>

        <div class="theme-options">
          <button
            :class="{ active: theme === 'light' }"
            @click="changeTheme('light')"
          >
            Light
          </button>

          <button
            :class="{ active: theme === 'dark' }"
            @click="changeTheme('dark')"
          >
            Dark
          </button>
        </div>
      </div>

    </section>

    <!-- Currency Settings -->
    <section class="settings-card">

      <div class="section-heading">
        <h2>Currency Preferences</h2>
        <p>Manage your preferred currency settings.</p>
      </div>

      <div class="setting-row">
        <div>
          <h3>Default Currency</h3>
          <p>Default currency for displaying monetary values.</p>
        </div>

        <span class="setting-value">INR (₹)</span>
      </div>

    </section>

    <!-- Calculation Settings -->
    <section class="settings-card">

      <div class="section-heading">
        <h2>Calculation Preferences</h2>
        <p>Manage calculation display preferences.</p>
      </div>

      <div class="setting-row">
        <div>
          <h3>Decimal Precision</h3>
          <p>Default decimal precision for calculation results.</p>
        </div>

        <span class="setting-value">2 Decimal Places</span>
      </div>

    </section>

    <!-- Application Information -->
    <section class="settings-card">

      <div class="section-heading">
        <h2>Application Information</h2>
        <p>Project information and details.</p>
      </div>

      <div class="info-row">
        <span>Application Name</span>
        <strong>SALESCALCULATOR</strong>
      </div>

      <div class="info-row">
        <span>Description</span>
        <strong>Advanced Calculator Suite for Salesman</strong>
      </div>

      <div class="info-row">
        <span>Frontend</span>
        <strong>Vue 3</strong>
      </div>

      <div class="info-row">
        <span>Backend</span>
        <strong>Python Flask</strong>
      </div>

      <div class="info-row">
        <span>Database</span>
        <strong>SQLite</strong>
      </div>

    </section>

  </div>
</template>

<style scoped>
.settings-page {
  padding: 35px;
  max-width: 1100px;
  margin: 0 auto;
}

.page-header {
  margin-bottom: 30px;
}

.page-header h1 {
  font-size: 28px;
  margin-bottom: 8px;
}

.page-header p {
  color: var(--text-secondary);
}

.settings-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 25px;
  margin-bottom: 22px;
  box-shadow: var(--shadow-sm);
}

.section-heading {
  margin-bottom: 22px;
}

.section-heading h2 {
  font-size: 19px;
  margin-bottom: 5px;
}

.section-heading p {
  font-size: 14px;
  color: var(--text-secondary);
}

.setting-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
}

.setting-row h3 {
  font-size: 15px;
  margin-bottom: 5px;
}

.setting-row p {
  font-size: 13px;
  color: var(--text-secondary);
}

.theme-options {
  display: flex;
  gap: 8px;
}

.theme-options button {
  padding: 9px 18px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background: var(--background);
  color: var(--text-primary);
  cursor: pointer;
}

.theme-options button.active {
  background: var(--primary);
  color: white;
  border-color: var(--primary);
}

.setting-value {
  font-weight: 600;
  font-size: 14px;
}

.info-row {
  display: flex;
  justify-content: space-between;
  gap: 15px;
  padding: 12px 0;
  border-bottom: 1px solid var(--border);
  font-size: 14px;
}

.info-row:last-child {
  border-bottom: none;
}

.info-row span {
  color: var(--text-secondary);
}

.info-row strong {
  text-align: right;
}

@media (max-width: 600px) {
  .settings-page {
    padding: 20px;
  }

  .setting-row {
    align-items: flex-start;
    flex-direction: column;
  }

  .info-row {
    flex-direction: column;
    gap: 5px;
  }

  .info-row strong {
    text-align: left;
  }
}
</style>