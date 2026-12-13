<script setup>
import { ref, onMounted } from 'vue'

import {
  getCalculationHistory,
  deleteCalculation,
  clearCalculationHistory
} from '../services/historyService'


const history = ref([])
const loading = ref(false)
const error = ref('')
const successMessage = ref('')


// Load calculation history
async function loadHistory() {
  loading.value = true
  error.value = ''
  successMessage.value = ''

  try {
    const data = await getCalculationHistory()

    history.value = data.history || []

  } catch (err) {
    error.value = err.message

  } finally {
    loading.value = false
  }
}


// Format calculator operation
function formatOperation(operation) {
  return String(operation)
    .replaceAll('_', ' ')
    .replace(/ b w/g, char => char.toUpperCase())
}


// Format input values
function formatInputs(inputs) {
  return Object.entries(inputs)
    .filter(([, value]) => value !== null && value !== undefined)
    .map(([key, value]) => `${formatOperation(key)}: ${value}`)
    .join(' | ')
}


// Format calculation result
function formatResult(result) {
  if (typeof result === 'number') {
    return result.toLocaleString('en-IN')
  }

  if (typeof result === 'object' && result !== null) {
    return Object.entries(result)
      .map(([key, value]) => {
        if (typeof value === 'number') {
          value = value.toLocaleString('en-IN')
        }

        return `${formatOperation(key)}: ${value}`
      })
      .join(' | ')
  }

  return String(result)
}


// Format date and time
function formatDate(date) {
  return new Date(date.replace(' ', 'T') + 'Z')
    .toLocaleString('en-IN', {
      dateStyle: 'medium',
      timeStyle: 'short'
    })
}


// Delete individual calculation
async function removeCalculation(id) {
  const confirmed = window.confirm(
    'Are you sure you want to delete this calculation?'
  )

  if (!confirmed) return

  try {
    await deleteCalculation(id)

    history.value = history.value.filter(
      item => item.id !== id
    )

    successMessage.value = 'Calculation deleted successfully.'

  } catch (err) {
    error.value = err.message
  }
}


// Clear all history
async function clearHistory() {
  if (history.value.length === 0) return

  const confirmed = window.confirm(
    'Are you sure you want to delete all calculation history? This action cannot be undone.'
  )

  if (!confirmed) return

  try {
    await clearCalculationHistory()

    history.value = []

    successMessage.value = 'All calculation history cleared successfully.'

  } catch (err) {
    error.value = err.message
  }
}


// Load history when page opens
onMounted(() => {
  loadHistory()
})
</script>


<template>
  <div class="history-page">

    <div class="page-header">

      <div>
        <h1>Calculation History</h1>

        <p>
          View and manage your previous calculations.
        </p>
      </div>

      <div class="header-actions">

        <button
          class="refresh-btn"
          @click="loadHistory"
          :disabled="loading"
        >
          Refresh
        </button>

        <button
          class="clear-btn"
          @click="clearHistory"
          :disabled="loading || history.length === 0"
        >
          Clear All
        </button>

      </div>

    </div>


    <div class="history-summary">

      <div class="summary-card">

        <span>Total Calculations</span>

        <h2>{{ history.length }}</h2>

      </div>

      <div class="summary-card">

        <span>Calculator Modules</span>

        <h2>
          {{ new Set(history.map(item => item.calculator_type)).size }}
        </h2>

      </div>

    </div>


    <div v-if="successMessage" class="success-message">
      {{ successMessage }}
    </div>


    <div v-if="error" class="error-message">
      {{ error }}
    </div>


    <div v-if="loading" class="empty-state">
      Loading calculation history...
    </div>


    <div
      v-else-if="history.length === 0"
      class="empty-state"
    >
      <h3>No Calculation History</h3>

      <p>
        Your completed calculations will appear here.
      </p>
    </div>


    <div v-else class="history-list">

      <div
        v-for="item in history"
        :key="item.id"
        class="history-card"
      >

        <div class="card-header">

          <div>
            <span class="calculator-type">
              {{ item.calculator_type }}
            </span>

            <h3>
              {{ formatOperation(item.operation) }}
            </h3>
          </div>

          <button
            class="delete-btn"
            @click="removeCalculation(item.id)"
          >
            Delete
          </button>

        </div>


        <div class="card-details">

          <div class="detail-item">

            <span>Inputs</span>

            <p>
              {{ formatInputs(item.input_data) }}
            </p>

          </div>


          <div class="detail-item">

            <span>Result</span>

            <p class="result-text">
              {{ formatResult(item.result_data) }}
            </p>

          </div>

        </div>


        <div class="card-footer">

          <span>
            Record #{{ item.id }}
          </span>

          <span>
            {{ formatDate(item.created_at) }}
          </span>

        </div>

      </div>

    </div>

  </div>
</template>


<style scoped>

.history-page {
  padding: 35px;
  max-width: 1200px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  margin-bottom: 30px;
}

.page-header h1 {
  font-size: 28px;
  margin-bottom: 8px;
}

.page-header p {
  color: var(--text-secondary);
}

.header-actions {
  display: flex;
  gap: 10px;
}

button {
  border: none;
  padding: 10px 18px;
  border-radius: var(--radius-md);
  font-weight: 600;
  transition: 0.2s;
}

button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.refresh-btn {
  background: var(--primary-light);
  color: var(--primary);
}

.refresh-btn:hover:not(:disabled) {
  background: #dbeafe;
}

.clear-btn,
.delete-btn {
  background: #811a1a;
  color: var(--danger);
}

.clear-btn:hover:not(:disabled),
.delete-btn:hover {
  background: #fecaca;
}

.history-summary {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
  margin-bottom: 25px;
}

.summary-card {
  background: var(--surface);
  padding: 22px;
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
}

.summary-card span {
  color: var(--text-secondary);
  font-size: 14px;
}

.summary-card h2 {
  font-size: 28px;
  margin-top: 8px;
  color: var(--primary);
}

.history-list {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.history-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 22px;
  box-shadow: var(--shadow-sm);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.calculator-type {
  color: var(--primary);
  font-size: 13px;
  font-weight: 700;
  text-transform: uppercase;
}

.card-header h3 {
  margin-top: 5px;
  font-size: 18px;
}

.card-details {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.detail-item span {
  color: var(--text-secondary);
  font-size: 13px;
  font-weight: 600;
}

.detail-item p {
  margin-top: 7px;
  color: var(--text-primary);
  overflow-wrap: anywhere;
}

.result-text {
  color: var(--success) !important;
  font-weight: 600;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  border-top: 1px solid var(--border);
  margin-top: 20px;
  padding-top: 15px;
  color: var(--text-secondary);
  font-size: 12px;
}

.empty-state {
  text-align: center;
  padding: 55px 20px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  margin-top: 20px;
}

.empty-state h3 {
  margin-bottom: 10px;
}

.success-message,
.error-message {
  padding: 13px 16px;
  border-radius: var(--radius-md);
  margin-bottom: 20px;
}

.success-message {
  background: #28c65f;
  color: #166534;
}

.error-message {
  background: #3093d0;
  color: #991b1b;
}

@media (max-width: 768px) {

  .history-page {
    padding: 20px;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .history-summary {
    grid-template-columns: 1fr;
  }

  .card-details {
    grid-template-columns: 1fr;
  }

  .card-footer {
    flex-direction: column;
  }

}

</style>