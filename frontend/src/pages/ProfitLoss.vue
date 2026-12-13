<template>
  <div class="profit-loss-page">
    <header class="page-header">
      <div>
        <h1>Profit & Loss Calculator</h1>
        <p>Analyze business profit, loss and financial performance.</p>
      </div>

      <span class="module-badge">Financial Module</span>
    </header>

    <section class="calculator-card">
      <h2>Profit & Loss Analysis</h2>
      <p>Enter the cost price and selling price to calculate your result.</p>

      <div class="form-group">
        <label>Calculation Type</label>

        <select v-model="selectedOperation" @change="clearCalculator">
          <option value="analyze">Automatic Analysis</option>
          <option value="profit">Calculate Profit</option>
          <option value="loss">Calculate Loss</option>
        </select>
      </div>

      <div class="input-grid">
        <div class="form-group">
          <label>Cost Price (₹)</label>

          <input
            v-model="costPrice"
            type="number"
            min="0"
            step="any"
            placeholder="Enter cost price"
          />
        </div>

        <div class="form-group">
          <label>Selling Price (₹)</label>

          <input
            v-model="sellingPrice"
            type="number"
            min="0"
            step="any"
            placeholder="Enter selling price"
          />
        </div>
      </div>

      <div class="button-group">
        <button @click="performCalculation" :disabled="isCalculating">
          {{ isCalculating ? 'Calculating...' : 'Calculate' }}
        </button>

        <button class="clear-button" @click="clearCalculator">
          Clear
        </button>
      </div>

      <p v-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </p>

      <section v-if="result" class="result-section">
        <h2>Financial Analysis</h2>

        <div class="status-badge" :class="result.status">
          {{ formatStatus(result.status) }}
        </div>

        <div class="result-grid">
          <div class="result-item">
            <span>Cost Price</span>
            <strong>{{ formatCurrency(result.cost_price) }}</strong>
          </div>

          <div class="result-item">
            <span>Selling Price</span>
            <strong>{{ formatCurrency(result.selling_price) }}</strong>
          </div>

          <div v-if="result.status === 'profit' || result.profit !== undefined"
               class="result-item">
            <span>Profit</span>
            <strong>{{ formatCurrency(result.profit) }}</strong>
          </div>

          <div v-if="result.status === 'loss' || result.loss !== undefined"
               class="result-item">
            <span>Loss</span>
            <strong>{{ formatCurrency(result.loss) }}</strong>
          </div>

          <div v-if="result.profit_percentage !== undefined"
               class="result-item">
            <span>Profit Percentage</span>
            <strong>{{ formatPercentage(result.profit_percentage) }}</strong>
          </div>

          <div v-if="result.loss_percentage !== undefined"
               class="result-item">
            <span>Loss Percentage</span>
            <strong>{{ formatPercentage(result.loss_percentage) }}</strong>
          </div>

          <div v-if="result.status === 'no_profit_no_loss'"
               class="result-item">
            <span>Profit / Loss</span>
            <strong>₹0.00</strong>
          </div>

          <div v-if="result.percentage !== undefined"
               class="result-item">
            <span>Percentage</span>
            <strong>{{ formatPercentage(result.percentage) }}</strong>
          </div>
        </div>
      </section>
    </section>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { calculateProfitLoss } from '../services/profitLossService'

const selectedOperation = ref('analyze')

const costPrice = ref('')
const sellingPrice = ref('')

const result = ref(null)
const errorMessage = ref('')
const isCalculating = ref(false)

async function performCalculation() {
  errorMessage.value = ''
  result.value = null

  const cost = String(costPrice.value).trim()
  const selling = String(sellingPrice.value).trim()

  if (
    cost === '' ||
    !Number.isFinite(Number(cost)) ||
    Number(cost) <= 0
  ) {
    errorMessage.value = 'Please enter a valid cost price greater than zero.'
    return
  }

  if (
    selling === '' ||
    !Number.isFinite(Number(selling)) ||
    Number(selling) < 0
  ) {
    errorMessage.value = 'Please enter a valid non-negative selling price.'
    return
  }

  try {
    isCalculating.value = true

    const response = await calculateProfitLoss(selectedOperation.value, {
      cost_price: Number(cost),
      selling_price: Number(selling)
    })

    result.value = response.result

  } catch (error) {
    errorMessage.value = error.message

  } finally {
    isCalculating.value = false
  }
}

function clearCalculator() {
  costPrice.value = ''
  sellingPrice.value = ''
  result.value = null
  errorMessage.value = ''
}

function formatCurrency(value) {
  return '₹' + Number(value).toLocaleString('en-IN', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2
  })
}

function formatPercentage(value) {
  return Number(value).toFixed(2) + '%'
}

function formatStatus(status) {
  const labels = {
    profit: 'PROFIT',
    loss: 'LOSS',
    no_profit_no_loss: 'NO PROFIT / NO LOSS'
  }

  return labels[status] || status
}
</script>

<style scoped>
.margin-page {
  max-width: 1400px;
  margin: 0 auto;
  padding: 35px 30px;
}

/* Page Header */

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  margin-bottom: 28px;
  padding-bottom: 22px;
  border-bottom: 1px solid var(--border);
}

.page-header h1 {
  font-size: 30px;
  margin-bottom: 8px;
}

.page-header p {
  color: var(--text-secondary);
}

.module-badge {
  display: inline-block;
  padding: 8px 15px;
  background: var(--primary-light);
  color: var(--primary);
  border-radius: 20px;
  font-size: 13px;
  font-weight: 600;
  white-space: nowrap;
}

/* Calculator Card */

.calculator-card {
  background: var(--surface);
  padding: 30px;
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
}

.calculator-card > h2 {
  font-size: 22px;
  margin-bottom: 8px;
}

.calculator-card > p {
  color: var(--text-secondary);
}

/* Form Elements */

.form-group {
  display: flex;
  flex-direction: column;
  gap: 9px;
  margin: 22px 0;
}

.form-group label {
  color: var(--text-primary);
  font-weight: 600;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 12px 14px;
  color: var(--text-primary);
  background: var(--background);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  transition: border-color 0.2s ease;
}

.form-group input:focus,
.form-group select:focus {
  border-color: var(--primary);
}

/* Input Grid */

.input-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 0 20px;
}

/* Buttons */

.button-group {
  display: flex;
  gap: 12px;
  margin-top: 25px;
}

button {
  padding: 12px 26px;
  border: 1px solid var(--primary);
  border-radius: var(--radius-md);
  background: var(--primary);
  color: #ffffff;
  font-weight: 600;
  cursor: pointer;
  transition: opacity 0.2s ease;
}

button:hover {
  opacity: 0.88;
}

.clear-button {
  background: var(--surface);
  color: var(--text-primary);
  border: 1px solid var(--border);
}

button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* Error Message */

.error-message {
  margin-top: 18px;
  padding: 12px;
  color: var(--danger);
  background: var(--background);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
}

/* Result Display */

.result-display {
  margin-top: 30px;
  padding: 25px;
  background: var(--primary-light);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
}

.result-display span {
  color: var(--text-secondary);
  font-size: 14px;
}

.result-display h2 {
  margin-top: 12px;
  color: var(--primary);
  font-size: 30px;
  overflow-wrap: anywhere;
}

.result-display p {
  margin-top: 10px;
  color: var(--text-secondary);
}

/* Responsive Design */

@media (max-width: 768px) {
  .margin-page {
    padding: 22px 18px;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .calculator-card {
    padding: 22px;
  }

  .input-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .margin-page {
    padding: 16px 12px;
  }

  .calculator-card {
    padding: 18px;
  }

  .button-group {
    flex-direction: column;
  }

  button {
    width: 100%;
  }

  .result-display h2 {
    font-size: 25px;
  }
}
</style>