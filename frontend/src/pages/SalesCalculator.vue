<template>
  <div class="sales-page">
    <header class="page-header">
      <div>
        <h1>Sales Calculator</h1>
        <p>Calculate revenue, costs, profits, commissions and discounts.</p>
      </div>
      <span class="module-badge">Sales Module</span>
    </header>

    <section class="calculator-card">
      <h2>Sales & Business Calculations</h2>
      <p>Select an operation and enter the required values.</p>

      <div class="form-group">
        <label>Select Calculation</label>
        <select v-model="selectedOperation" @change="clearCalculator">
          <option v-for="op in operations" :key="op.value" :value="op.value">
            {{ op.label }}
          </option>
        </select>
      </div>

      <div class="input-grid">
        <div v-for="field in currentFields" :key="field.name" class="form-group">
          <label>{{ field.label }}</label>
          <input
            v-model="inputs[field.name]"
            type="number"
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

      <div class="result-display">
        <span>Calculation Result</span>
        <h2 v-if="result !== null">{{ formatResult(result) }}</h2>
        <h2 v-else>0</h2>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, computed, reactive } from 'vue'
import { calculateSales } from '../services/salesCalculatorService'

const operations = [
  { value: 'revenue', label: 'Revenue' },
  { value: 'cost', label: 'Total Cost' },
  { value: 'profit', label: 'Gross Profit' },
  { value: 'margin', label: 'Profit Margin' },
  { value: 'markup', label: 'Markup' },
  { value: 'commission', label: 'Commission' },
  { value: 'discount', label: 'Discount' },
  { value: 'successive_discount', label: 'Successive Discount' }
]

const selectedOperation = ref('revenue')

const inputs = reactive({
  price: '',
  quantity: '',
  cost_price: '',
  revenue: '',
  cost: '',
  profit: '',
  sales_amount: '',
  rate: '',
  first_rate: '',
  second_rate: ''
})

const result = ref(null)
const errorMessage = ref('')
const isCalculating = ref(false)

const fieldDefinitions = {
  revenue: [
    { name: 'price', label: 'Unit Price' },
    { name: 'quantity', label: 'Quantity' }
  ],
  cost: [
    { name: 'cost_price', label: 'Unit Cost Price' },
    { name: 'quantity', label: 'Quantity' }
  ],
  profit: [
    { name: 'revenue', label: 'Revenue' },
    { name: 'cost', label: 'Total Cost' }
  ],
  margin: [
    { name: 'profit', label: 'Profit' },
    { name: 'revenue', label: 'Revenue' }
  ],
  markup: [
    { name: 'profit', label: 'Profit' },
    { name: 'cost', label: 'Cost' }
  ],
  commission: [
    { name: 'sales_amount', label: 'Sales Amount' },
    { name: 'rate', label: 'Commission Rate (%)' }
  ],
  discount: [
    { name: 'price', label: 'Original Price' },
    { name: 'rate', label: 'Discount Rate (%)' }
  ],
  successive_discount: [
    { name: 'price', label: 'Original Price' },
    { name: 'first_rate', label: 'First Discount (%)' },
    { name: 'second_rate', label: 'Second Discount (%)' }
  ]
}

const currentFields = computed(() => fieldDefinitions[selectedOperation.value])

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

    const response = await calculateSales(selectedOperation.value, values)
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
  return Number(value).toLocaleString('en-IN', {
    maximumFractionDigits: 4
  })
}
</script>

<style scoped>
/* Main Sales Page */

.sales-page {
  max-width: 1400px;
  margin: 0 auto;
  padding: 35px 30px;
}

/* Page Header */

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 25px;
  margin-bottom: 30px;
  border-bottom: 1px solid var(--border);
}

.page-header h1 {
  color: var(--primary);
  font-size: 28px;
  font-weight: 700;
}

.page-header p {
  margin-top: 5px;
  font-size: 14px;
  color: var(--text-secondary);
}

.module-badge {
  display: inline-block;
  padding: 7px 14px;
  background: var(--primary-light);
  color: var(--primary);
  border-radius: 20px;
  font-size: 13px;
  font-weight: 600;
}

/* Calculator Card */

.calculator-card {
  background: var(--surface);
  padding: 28px;
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  transition: box-shadow 0.2s ease;
}

.calculator-card h2 {
  font-size: 22px;
  margin-bottom: 8px;
}

.calculator-card > p {
  color: var(--text-secondary);
  font-size: 14px;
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
  font-size: 14px;
  font-weight: 600;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 12px 14px;
  background: var(--background);
  color: var(--text-primary);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  transition: border-color 0.2s, box-shadow 0.2s;
}

.form-group input:focus,
.form-group select:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px var(--primary-light);
}

.form-group input::placeholder {
  color: var(--text-secondary);
}

/* Input Grid */

.input-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0 20px;
}

/* Buttons */

.button-group {
  display: flex;
  gap: 12px;
  margin-top: 25px;
}

.button-group button {
  padding: 12px 24px;
  border: 1px solid var(--primary);
  border-radius: var(--radius-md);
  background: var(--primary);
  color: #1843b0;
  font-weight: 600;
  transition: background 0.2s, transform 0.2s;
}

.button-group button:hover:not(:disabled) {
  background: var(--primary-dark);
  transform: translateY(-2px);
}

.button-group .clear-button {
  background: var(--surface);
  color: var(--text-primary);
  border: 1px solid var(--border);
}

.button-group .clear-button:hover {
  background: var(--background);
}

button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* Calculation Result */

.result-display {
  margin-top: 28px;
  padding: 24px;
  background: var(--primary-light);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
}

.result-display span {
  color: var(--text-secondary);
  font-size: 14px;
  font-weight: 600;
}

.result-display h2 {
  margin-top: 10px;
  color: var(--primary);
  font-size: 30px;
  overflow-wrap: anywhere;
}

/* Error Message */

.error-message {
  margin-top: 15px;
  padding: 12px;
  background: var(--background);
  border: 1px solid var(--danger);
  border-radius: var(--radius-md);
  color: var(--danger);
  font-size: 14px;
}

/* Responsive Design */

@media (max-width: 768px) {
  .sales-page {
    padding: 25px 18px;
  }

  .page-header {
    align-items: flex-start;
    flex-direction: column;
    gap: 15px;
  }

  .input-grid {
    grid-template-columns: 1fr;
  }

  .calculator-card {
    padding: 22px;
  }
}

@media (max-width: 480px) {
  .button-group {
    flex-direction: column;
  }

  .button-group button {
    width: 100%;
  }
}
</style>