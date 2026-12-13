<script setup>
import { ref, computed } from 'vue'
import { convertCurrency } from '../services/currencyConverterService'

// Available currencies
const currencies = [
  { code: 'INR', name: 'Indian Rupee', symbol: '₹' },
  { code: 'USD', name: 'US Dollar', symbol: '$' },
  { code: 'EUR', name: 'Euro', symbol: '€' },
  { code: 'GBP', name: 'British Pound', symbol: '£' },
  { code: 'JPY', name: 'Japanese Yen', symbol: '¥' },
  { code: 'AUD', name: 'Australian Dollar', symbol: 'A$' },
  { code: 'CAD', name: 'Canadian Dollar', symbol: 'C$' },
  { code: 'CHF', name: 'Swiss Franc', symbol: 'Fr' },
  { code: 'CNY', name: 'Chinese Yuan', symbol: '¥' },
  { code: 'SGD', name: 'Singapore Dollar', symbol: 'S$' }
]

// Input fields
const amount = ref('1')
const fromCurrency = ref('USD')
const toCurrency = ref('INR')

// Conversion states
const result = ref(null)
const loading = ref(false)
const errorMessage = ref('')

// Currency details
const selectedFromCurrency = computed(() =>
  currencies.find(currency => currency.code === fromCurrency.value)
)

const selectedToCurrency = computed(() =>
  currencies.find(currency => currency.code === toCurrency.value)
)

// Format currency values
function formatCurrency(value, currencyCode) {
  return new Intl.NumberFormat('en-IN', {
    style: 'currency',
    currency: currencyCode,
    maximumFractionDigits: 2
  }).format(value)
}

// Swap currencies
function swapCurrencies() {
  const previousFrom = fromCurrency.value

  fromCurrency.value = toCurrency.value
  toCurrency.value = previousFrom

  result.value = null
  errorMessage.value = ''
}

// Convert currency
async function handleConversion() {
  errorMessage.value = ''
  result.value = null

  const numericAmount = Number(amount.value)

  if (amount.value === '' || !Number.isFinite(numericAmount) || numericAmount <= 0) {
    errorMessage.value = 'Please enter a valid amount greater than zero.'
    return
  }

  loading.value = true

  try {
    const response = await convertCurrency(
      numericAmount,
      fromCurrency.value,
      toCurrency.value
    )

    result.value = response.result

  } catch (error) {
    errorMessage.value = error.message

  } finally {
    loading.value = false
  }
}

// Selected currency information
const exchangeRateText = computed(() => {
  if (!result.value) return ''

  return `1 ${result.value.from_currency} = ${
    result.value.exchange_rate
  } ${result.value.to_currency}`
})
</script>

<template>
  <div class="currency-page">

    <!-- Page Header -->
    <header class="page-header">
      <div>
        <h1>Currency Converter</h1>
        <p>Convert currencies using the latest available reference exchange rates.</p>
      </div>

      <div class="header-badge">
        LIVE REFERENCE RATES
      </div>
    </header>

    <!-- Converter Card -->
    <section class="converter-card">

      <div class="card-heading">
        <h2>Convert Your Currency</h2>
        <p>Choose currencies and enter the amount.</p>
      </div>

      <div class="conversion-form">

        <!-- Amount -->
        <div class="form-group amount-group">
          <label>Amount</label>

          <input
            v-model="amount"
            type="number"
            min="0"
            step="any"
            placeholder="Enter amount"
            @keyup.enter="handleConversion"
          />
        </div>

        <!-- Source Currency -->
        <div class="form-group">
          <label>From Currency</label>

          <select v-model="fromCurrency">
            <option
              v-for="currency in currencies"
              :key="currency.code"
              :value="currency.code"
            >
              {{ currency.code }} - {{ currency.name }}
            </option>
          </select>
        </div>

        <!-- Swap Button -->
        <button
          class="swap-button"
          type="button"
          @click="swapCurrencies"
          title="Swap currencies"
        >
          ⇄
        </button>

        <!-- Target Currency -->
        <div class="form-group">
          <label>To Currency</label>

          <select v-model="toCurrency">
            <option
              v-for="currency in currencies"
              :key="currency.code"
              :value="currency.code"
            >
              {{ currency.code }} - {{ currency.name }}
            </option>
          </select>
        </div>

      </div>

      <!-- Convert Button -->
      <button
        class="convert-button"
        type="button"
        :disabled="loading"
        @click="handleConversion"
      >
        {{ loading ? 'Converting...' : 'Convert Currency' }}
      </button>

      <!-- Error Message -->
      <div v-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </div>

      <!-- Conversion Result -->
      <div v-if="result" class="result-section">

        <p class="result-label">Converted Amount</p>

        <h2 class="result-amount">
          {{ formatCurrency(result.converted_amount, result.to_currency) }}
        </h2>

        <p class="result-description">
          {{ formatCurrency(result.amount, result.from_currency) }}
          =
          {{ formatCurrency(result.converted_amount, result.to_currency) }}
        </p>

        <div class="rate-information">

          <div class="rate-item">
            <span>Exchange Rate</span>
            <strong>{{ exchangeRateText }}</strong>
          </div>

          <div class="rate-item">
            <span>Rate Date</span>
            <strong>
              {{ result.rate_date || 'Same currency conversion' }}
            </strong>
          </div>

          <div class="rate-item">
            <span>Source Currency</span>
            <strong>{{ result.from_currency }}</strong>
          </div>

          <div class="rate-item">
            <span>Target Currency</span>
            <strong>{{ result.to_currency }}</strong>
          </div>

        </div>

      </div>

    </section>

    <!-- Information -->
    <section class="information-card">
      <h3>About Exchange Rates</h3>

      <p>
        This converter uses the Frankfurter API to retrieve reference
        exchange rates. Rates are based on central bank data and may
        not represent real-time trading prices.
      </p>
    </section>

  </div>
</template>

<style scoped>
.currency-page {
  max-width: 1100px;
  margin: 0 auto;
  padding: 36px;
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
  font-size: 14px;
}

.header-badge {
  background: var(--primary-light);
  color: var(--primary);
  padding: 9px 14px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 700;
  white-space: nowrap;
}

.converter-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 30px;
  box-shadow: var(--shadow-sm);
}

.card-heading {
  margin-bottom: 28px;
}

.card-heading h2 {
  font-size: 20px;
  margin-bottom: 6px;
}

.card-heading p {
  font-size: 13px;
}

.conversion-form {
  display: grid;
  grid-template-columns: 1.2fr 1.5fr auto 1.5fr;
  align-items: end;
  gap: 15px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 9px;
}

.form-group label {
  font-size: 13px;
  font-weight: 600;
}

.form-group input,
.form-group select {
  width: 100%;
  min-width: 0;
  height: 48px;
  padding: 0 12px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background: var(--surface);
  color: var(--text-primary);
}

.form-group input:focus,
.form-group select:focus {
  border-color: var(--primary);
}

.swap-button {
  width: 45px;
  height: 45px;
  border: none;
  border-radius: 50%;
  background: var(--primary-light);
  color: var(--primary);
  font-size: 25px;
  font-weight: 600;
  transition: 0.2s;
}

.swap-button:hover {
  background: var(--primary);
  color: white;
}

.convert-button {
  width: 100%;
  margin-top: 28px;
  padding: 14px;
  border: none;
  border-radius: var(--radius-md);
  background: var(--primary);
  color: white;
  font-weight: 600;
  transition: 0.2s;
}

.convert-button:hover {
  background: var(--primary-dark);
}

.convert-button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.error-message {
  margin-top: 20px;
  padding: 13px;
  border-radius: var(--radius-md);
  background: #fef2f2;
  color: var(--danger);
  font-size: 14px;
}

.result-section {
  margin-top: 30px;
  padding: 25px;
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  background: var(--background);
  text-align: center;
}

.result-label {
  font-size: 13px;
  margin-bottom: 10px;
}

.result-amount {
  color: var(--success);
  font-size: 34px;
  margin-bottom: 8px;
  overflow-wrap: anywhere;
}

.result-description {
  font-size: 14px;
}

.rate-information {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 15px;
  margin-top: 25px;
  text-align: left;
}

.rate-item {
  padding: 14px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  display: flex;
  flex-direction: column;
  gap: 6px;
  min-width: 0;
}

.rate-item span {
  color: var(--text-secondary);
  font-size: 12px;
}

.rate-item strong {
  font-size: 14px;
  overflow-wrap: anywhere;
}

.information-card {
  margin-top: 25px;
  padding: 22px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
}

.information-card h3 {
  font-size: 16px;
  margin-bottom: 8px;
}

.information-card p {
  font-size: 13px;
  line-height: 1.7;
}

@media (max-width: 900px) {
  .conversion-form {
    grid-template-columns: 1fr 1fr;
  }

  .swap-button {
    justify-self: center;
  }
}

@media (max-width: 600px) {
  .currency-page {
    padding: 20px;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .conversion-form {
    grid-template-columns: 1fr;
  }

  .swap-button {
    justify-self: center;
  }

  .rate-information {
    grid-template-columns: 1fr;
  }

  .result-amount {
    font-size: 27px;
  }

  .converter-card {
    padding: 20px;
  }
}
</style>