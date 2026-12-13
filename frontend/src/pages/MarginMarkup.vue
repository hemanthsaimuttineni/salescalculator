<template>
  <div class="margin-page">
    <header class="page-header">
      <div>
        <h1>Margin & Markup Calculator</h1>
        <p>Calculate profit margins, markups and selling prices.</p>
      </div>

      <span class="module-badge">Business Module</span>
    </header>

    <section class="calculator-card">
      <h2>Margin & Markup Analysis</h2>
      <p>Select an operation and enter the required values.</p>

      <div class="form-group">
        <label>Calculation Type</label>

        <select v-model="selectedOperation" @change="clearCalculator">
          <option value="margin">Profit Margin</option>
          <option value="markup">Markup Percentage</option>
          <option value="selling_price_margin">Selling Price from Margin</option>
          <option value="selling_price_markup">Selling Price from Markup</option>
          <option value="cost_price_margin">Cost Price from Margin</option>
        </select>
      </div>

      <div class="input-grid">
        <div
          v-for="field in currentFields"
          :key="field.name"
          class="form-group"
        >
          <label>{{ field.label }}</label>

          <input
            v-model="inputs[field.name]"
            type="number"
            min="0"
            step="any"
            :placeholder="field.label"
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

      <div v-if="result !== null" class="result-display">
        <span>Calculation Result</span>

        <h2>{{ formatResult(result) }}</h2>

        <p>{{ resultDescription }}</p>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import { calculateMarginMarkup } from '../services/marginMarkupService'

const selectedOperation = ref('margin')

const inputs = reactive({
  cost_price: '',
  selling_price: '',
  margin: '',
  markup: ''
})

const result = ref(null)
const errorMessage = ref('')
const isCalculating = ref(false)

const fieldDefinitions = {
  margin: [
    { name: 'cost_price', label: 'Cost Price (₹)' },
    { name: 'selling_price', label: 'Selling Price (₹)' }
  ],

  markup: [
    { name: 'cost_price', label: 'Cost Price (₹)' },
    { name: 'selling_price', label: 'Selling Price (₹)' }
  ],

  selling_price_margin: [
    { name: 'cost_price', label: 'Cost Price (₹)' },
    { name: 'margin', label: 'Desired Margin (%)' }
  ],

  selling_price_markup: [
    { name: 'cost_price', label: 'Cost Price (₹)' },
    { name: 'markup', label: 'Desired Markup (%)' }
  ],

  cost_price_margin: [
    { name: 'selling_price', label: 'Selling Price (₹)' },
    { name: 'margin', label: 'Profit Margin (%)' }
  ]
}

const currentFields = computed(
  () => fieldDefinitions[selectedOperation.value]
)

const resultDescription = computed(() => {
  const descriptions = {
    margin: 'Profit Margin Percentage',
    markup: 'Markup Percentage',
    selling_price_margin: 'Required Selling Price',
    selling_price_markup: 'Required Selling Price',
    cost_price_margin: 'Calculated Cost Price'
  }

  return descriptions[selectedOperation.value]
})

async function performCalculation() {
  errorMessage.value = ''
  result.value = null

  const values = {}

  for (const field of currentFields.value) {
    const value = String(inputs[field.name]).trim()

    if (value === '' || !Number.isFinite(Number(value))) {
      errorMessage.value = `Please enter a valid ${field.label}.`
      return
    }

    values[field.name] = Number(value)
  }

  try {
    isCalculating.value = true

    const response = await calculateMarginMarkup(
      selectedOperation.value,
      values
    )

    result.value = response.result

  } catch (error) {
    errorMessage.value = error.message

  } finally {
    isCalculating.value = false
  }
}

function clearCalculator() {
  Object.keys(inputs).forEach(key => {
    inputs[key] = ''
  })

  result.value = null
  errorMessage.value = ''
}

function formatResult(value) {
  const isPercentage = [
    'margin',
    'markup'
  ].includes(selectedOperation.value)

  const formatted = Number(value).toLocaleString('en-IN', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2
  })

  return isPercentage ? `${formatted}%` : `₹${formatted}`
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