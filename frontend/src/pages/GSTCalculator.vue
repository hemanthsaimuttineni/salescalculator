<template>
  <div class="gst-page">
    <header class="page-header">
      <div>
        <h1>GST Calculator</h1>
        <p>Calculate GST, CGST, SGST and IGST accurately.</p>
      </div>

      <span class="module-badge">GST Module</span>
    </header>

    <section class="calculator-card">
      <h2>GST Calculation</h2>
      <p>Select your calculation type and enter the required details.</p>

      <div class="form-group">
        <label>Calculation Type</label>

        <select v-model="selectedOperation" @change="clearCalculator">
          <option value="exclusive">GST Exclusive</option>
          <option value="inclusive">GST Inclusive</option>
        </select>
      </div>

      <div class="input-grid">
        <div class="form-group">
          <label>
            {{ selectedOperation === 'exclusive' ? 'Base Amount' : 'Total Amount' }}
          </label>

          <input
            v-model="amount"
            type="number"
            min="0"
            step="any"
            placeholder="Enter amount"
          />
        </div>

        <div class="form-group">
          <label>GST Rate (%)</label>

          <select v-model="rate">
            <option value="">Select GST Rate</option>
            <option value="0">0%</option>
            <option value="5">5%</option>
            <option value="12">12%</option>
            <option value="18">18%</option>
            <option value="28">28%</option>
          </select>
        </div>
      </div>

      <div class="button-group">
        <button @click="performCalculation" :disabled="isCalculating">
          {{ isCalculating ? 'Calculating...' : 'Calculate GST' }}
        </button>

        <button class="clear-button" @click="clearCalculator">
          Clear
        </button>
      </div>

      <p v-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </p>

      <section v-if="result" class="result-section">
        <h2>Calculation Breakdown</h2>

        <div class="result-grid">
          <div class="result-item">
            <span>Base Amount</span>
            <strong>{{ formatCurrency(result.base_amount) }}</strong>
          </div>

          <div class="result-item">
            <span>GST Rate</span>
            <strong>{{ result.gst_rate }}%</strong>
          </div>

          <div class="result-item">
            <span>GST Amount</span>
            <strong>{{ formatCurrency(result.gst_amount) }}</strong>
          </div>

          <div class="result-item">
            <span>CGST</span>
            <strong>{{ formatCurrency(result.cgst) }}</strong>
          </div>

          <div class="result-item">
            <span>SGST</span>
            <strong>{{ formatCurrency(result.sgst) }}</strong>
          </div>

          <div class="result-item">
            <span>IGST</span>
            <strong>{{ formatCurrency(result.igst) }}</strong>
          </div>
        </div>

        <div class="total-result">
          <span>Total Amount</span>
          <h2>{{ formatCurrency(result.total_amount) }}</h2>
        </div>
      </section>
    </section>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { calculateGST } from '../services/gstCalculatorService'

const selectedOperation = ref('exclusive')
const amount = ref('')
const rate = ref('')

const result = ref(null)
const errorMessage = ref('')
const isCalculating = ref(false)

async function performCalculation() {
  errorMessage.value = ''
  result.value = null

  const amountValue = String(amount.value).trim()
  const rateValue = String(rate.value).trim()

  if (
    amountValue === '' ||
    !Number.isFinite(Number(amountValue)) ||
    Number(amountValue) < 0
  ) {
    errorMessage.value = 'Please enter a valid non-negative amount.'
    return
  }

  if (
    rateValue === '' ||
    !Number.isFinite(Number(rateValue)) ||
    Number(rateValue) < 0
  ) {
    errorMessage.value = 'Please select a valid GST rate.'
    return
  }

  try {
    isCalculating.value = true

    const response = await calculateGST(selectedOperation.value, {
      amount: Number(amountValue),
      rate: Number(rateValue)
    })

    result.value = response.result

  } catch (error) {
    errorMessage.value = error.message

  } finally {
    isCalculating.value = false
  }
}

function clearCalculator() {
  amount.value = ''
  rate.value = ''
  result.value = null
  errorMessage.value = ''
}

function formatCurrency(value) {
  return '₹' + Number(value).toLocaleString('en-IN', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2
  })
}
</script>

<style scoped>

/* Main Page */

.gst-page {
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
  padding-bottom: 20px;
  border-bottom: 1px solid var(--border);
}

.page-header h1 {
  font-size: 30px;
  margin-bottom: 8px;
}

.page-header p {
  color: var(--text-secondary);
}


/* Module Badge */

.module-badge {
  background: var(--primary-light);
  color: var(--primary);
  padding: 8px 14px;
  border-radius: 20px;
  font-size: 13px;
  font-weight: 600;
  white-space: nowrap;
}


/* Calculator Card */

.calculator-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 28px;
  box-shadow: var(--shadow-sm);
}

.calculator-card > h2 {
  font-size: 21px;
  margin-bottom: 7px;
}

.calculator-card > p:not(.error-message) {
  color: var(--text-secondary);
}


/* Form Groups */

.form-group {
  display: flex;
  flex-direction: column;
  gap: 9px;
  margin: 22px 0;
}

.form-group label {
  font-size: 14px;
  font-weight: 600;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 12px 14px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background: var(--background);
  color: var(--text-primary);
  transition: border-color 0.2s ease;
}

.form-group input:focus,
.form-group select:focus {
  border-color: var(--primary);
  outline: none;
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
  margin-top: 8px;
}

.button-group button {
  padding: 12px 24px;
  border: none;
  border-radius: var(--radius-md);
  background: var(--primary);
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s ease;
}

.button-group button:first-child:hover {
  background: var(--primary-dark);
}

.button-group button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.button-group .clear-button {
  background: var(--surface);
  color: var(--text-primary);
  border: 1px solid var(--border);
}

.button-group .clear-button:hover {
  background: var(--background);
}


/* Error Message */

.error-message {
  margin-top: 18px;
  padding: 12px;
  background: var(--surface);
  color: var(--danger);
  border: 1px solid var(--danger);
  border-radius: var(--radius-md);
}


/* Result Section */

.result-section {
  margin-top: 30px;
}

.result-section > h2 {
  font-size: 21px;
  margin-bottom: 18px;
}


/* Result Grid */

.result-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}

.result-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 18px;
  background: var(--background);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
}

.result-item span,
.total-result span {
  color: var(--text-secondary);
  font-size: 14px;
}

.result-item strong {
  font-size: 18px;
  color: var(--text-primary);
  overflow-wrap: anywhere;
}


/* Total Result */

.total-result {
  margin-top: 20px;
  padding: 24px;
  background: var(--primary-light);
  border-radius: var(--radius-md);
}

.total-result h2 {
  margin-top: 10px;
  color: var(--primary);
  font-size: 30px;
  overflow-wrap: anywhere;
}


/* Responsive Design */

@media (max-width: 768px) {

  .gst-page {
    padding: 20px;
  }

  .page-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .input-grid,
  .result-grid {
    grid-template-columns: 1fr;
  }

  .calculator-card {
    padding: 20px;
  }

}

@media (max-width: 480px) {

  .gst-page {
    padding: 15px;
  }

  .page-header h1 {
    font-size: 24px;
  }

  .button-group {
    flex-direction: column;
  }

  .button-group button {
    width: 100%;
  }

  .total-result h2 {
    font-size: 25px;
  }

}

</style>