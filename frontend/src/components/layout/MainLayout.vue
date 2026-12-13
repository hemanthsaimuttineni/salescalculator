<script setup>
import Sidebar from './Sidebar.vue'
</script>

<template>
  <div class="app-layout">
    <Sidebar />

    <main class="main-content">
      <RouterView />
    </main>
  </div>
</template>

<style scoped>
.app-layout {
  display: flex;
  min-height: 100vh;
  width: 100%;
}

.main-content {
  flex: 1;
  min-width: 0;
  min-height: 100vh;
  background: var(--background);
}

@media (max-width: 768px) {
  .app-layout {
    flex-direction: column;
  }
}
</style>