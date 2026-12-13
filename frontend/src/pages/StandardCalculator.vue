<script setup>
import { ref } from 'vue'
import { calculateStandard } from '../services/standardCalculatorService'

const display = ref('0')
const firstNumber = ref(null)
const selectedOperation = ref(null)
const waitingForSecondNumber = ref(false)
const errorMessage = ref('')
const isCalculating = ref(false)

const buttons = [
  { label: 'AC', type: 'clear' },
  { label: 'DEL', type: 'delete' },
  { label: '%', type: 'operation', value: 'percentage' },
  { label: '÷', type: 'operation', value: 'divide' },

  { label: '7', type: 'number' },
  { label: '8', type: 'number' },
  { label: '9', type: 'number' },
  { label: '×', type: 'operation', value: 'multiply' },

  { label: '4', type: 'number' },
  { label: '5', type: 'number' },
  { label: '6', type: 'number' },
  { label: '−', type: 'operation', value: 'subtract' },

  { label: '1', type: 'number' },
  { label: '2', type: 'number' },
  { label: '3', type: 'number' },
  { label: '+', type: 'operation', value: 'add' },

  { label: '√', type: 'operation', value: 'sqrt' },
  { label: '0', type: 'number' },
  { label: '.', type: 'decimal' },
  { label: '=', type: 'equals' }
]

function clearCalculator() {
  display.value = '0'
  firstNumber.value = null
  selectedOperation.value = null
  waitingForSecondNumber.value = false
  errorMessage.value = ''
}

function enterNumber(number) {
  errorMessage.value = ''

  if (waitingForSecondNumber.value) {
    display.value = number
    waitingForSecondNumber.value = false
    return
  }

  display.value = display.value === '0'
    ? number
    : display.value + number
}

function enterDecimal() {
  errorMessage.value = ''

  if (waitingForSecondNumber.value) {
    display.value = '0.'
    waitingForSecondNumber.value = false
    return
  }

  if (!display.value.includes('.')) {
    display.value += '.'
  }
}

function deleteLast() {
  errorMessage.value = ''

  if (waitingForSecondNumber.value) return

  display.value = display.value.length > 1
    ? display.value.slice(0, -1)
    : '0'

  if (display.value === '-') {
    display.value = '0'
  }
}

async function selectOperation(operation) {
  errorMessage.value = ''

  if (operation === 'sqrt') {
    await performUnaryOperation('sqrt')
    return
  }

  if (operation === 'percentage') {
    await performPercentage()
    return
  }

  firstNumber.value = Number(display.value)
  selectedOperation.value = operation
  waitingForSecondNumber.value = true
}

async function performUnaryOperation(operation) {
  try {
    isCalculating.value = true

    const response = await calculateStandard(
      operation,
      Number(display.value)
    )

    display.value = String(response.result)
  } catch (error) {
    errorMessage.value = error.message
  } finally {
    isCalculating.value = false
  }
}

async function performPercentage() {
  errorMessage.value = ''

  const currentValue = Number(display.value)

  display.value = String(currentValue / 100)

  waitingForSecondNumber.value = true
}

async function calculateResult() {
  if (
    selectedOperation.value === null ||
    firstNumber.value === null ||
    waitingForSecondNumber.value
  ) {
    return
  }

  try {
    isCalculating.value = true
    errorMessage.value = ''

    const secondNumber = Number(display.value)

    const response = await calculateStandard(
      selectedOperation.value,
      firstNumber.value,
      secondNumber
    )

    display.value = String(response.result)
    firstNumber.value = null
    selectedOperation.value = null
    waitingForSecondNumber.value = true

  } catch (error) {
    errorMessage.value = error.message
  } finally {
    isCalculating.value = false
  }
}

async function handleButton(button) {
  if (isCalculating.value) return

  if (button.type === 'number') {
    enterNumber(button.label)
  } else if (button.type === 'decimal') {
    enterDecimal()
  } else if (button.type === 'clear') {
    clearCalculator()
  } else if (button.type === 'delete') {
    deleteLast()
  } else if (button.type === 'operation') {
    await selectOperation(button.value)
  } else if (button.type === 'equals') {
    await calculateResult()
  }
}
</script>

<template>
  <div class="calculator-page">
    <header class="page-header">
      <div>
        <h1>Standard Calculator</h1>
        <p>Perform basic arithmetic and mathematical calculations.</p>
      </div>

      <span class="module-badge">Standard Module</span>
    </header>

    <section class="calculator-container">
      <div class="calculator-card">

        <div class="calculator-display">
          <span class="display-label">
            {{ selectedOperation ? 'Enter next number' : 'Display' }}
          </span>

          <div class="display-value">
            {{ display }}
          </div>

          <div v-if="errorMessage" class="error-message">
            {{ errorMessage }}
          </div>

          <div v-else-if="isCalculating" class="loading-message">
            Calculating...
          </div>
        </div>

        <div class="button-grid">
          <button
            v-for="button in buttons"
            :key="button.label"
            :class="[
              'calculator-button',
              button.type,
              {
                active: selectedOperation === button.value
              }
            ]"
            :disabled="isCalculating"
            @click="handleButton(button)"
          >
            {{ button.label }}
          </button>
        </div>

        <button
          class="reset-button"
          @click="clearCalculator"
          :disabled="isCalculating"
        >
          Reset Calculator
        </button>

      </div>

      <div class="calculator-info">
        <h2>Available Operations</h2>

        <ul>
          <li>Addition (+)</li>
          <li>Subtraction (−)</li>
          <li>Multiplication (×)</li>
          <li>Division (÷)</li>
          <li>Percentage (%)</li>
          <li>Square Root (√)</li>
          <li>Modulus and Power (supported by API)</li>
        </ul>

        <div class="api-status">
          <span class="status-dot"></span>
          Backend API Integration Enabled
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.calculator-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 35px 30px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  margin-bottom: 35px;
}

.page-header h1 {
  font-size: 27px;
  margin-bottom: 8px;
}

.page-header p {
  font-size: 14px;
}

.module-badge {
  padding: 8px 14px;
  background: var(--primary-light);
  color: var(--primary);
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
}

.calculator-container {
  display: grid;
  grid-template-columns: minmax(300px, 430px) minmax(250px, 1fr);
  gap: 35px;
  align-items: start;
}

.calculator-card {
  padding: 24px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-md);
}

.calculator-display {
  min-height: 115px;
  padding: 18px;
  margin-bottom: 20px;
  background: var(--background);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  text-align: right;
  overflow: hidden;
}

.display-label {
  display: block;
  color: var(--text-secondary);
  font-size: 12px;
}

.display-value {
  margin-top: 12px;
  color: var(--text-primary);
  font-size: clamp(25px, 5vw, 36px);
  font-weight: 600;
  overflow-wrap: anywhere;
}

.error-message {
  margin-top: 8px;
  color: #fca5a5;
  font-size: 12px;
}

.loading-message {
  margin-top: 8px;
  color: #93c5fd;
  font-size: 12px;
}

.button-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 10px;
}

.calculator-button {
  min-height: 62px;
  border: none;
  border-radius: var(--radius-md);
  background: #5395d6;
  color: var(--text-primary);
  font-size: 20px;
  font-weight: 600;
  transition: background 0.2s, transform 0.2s;
}

.calculator-button:hover {
  background: #114991;
  transform: translateY(-2px);
}

.calculator-button.operation {
  background: var(--primary-light);
  color: var(--primary);
}

.calculator-button.operation:hover,
.calculator-button.operation.active {
  background: var(--primary);
  color: white;
}

.calculator-button.clear,
.calculator-button.delete {
  background: #fee2e2;
  color: #b91c1c;
}

.calculator-button.equals {
  background: var(--primary);
  color: white;
}

.calculator-button.equals:hover {
  background: var(--primary-dark);
}

.calculator-button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.reset-button {
  width: 100%;
  margin-top: 15px;
  padding: 12px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background: white;
  color: var(--text-secondary);
  font-weight: 600;
}

.reset-button:hover {
  background: #2363a3;
}

.calculator-info {
  padding: 25px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
}

.calculator-info h2 {
  margin-bottom: 18px;
  font-size: 19px;
}

.calculator-info ul {
  padding-left: 20px;
  color: var(--text-secondary);
}

.calculator-info li {
  margin-bottom: 12px;
  font-size: 14px;
}

.api-status {
  display: flex;
  align-items: center;
  gap: 9px;
  margin-top: 25px;
  padding: 12px;
  background: #f0fdf4;
  color: #15803d;
  border-radius: var(--radius-md);
  font-size: 12px;
  font-weight: 600;
}

.status-dot {
  width: 8px;
  height: 8px;
  background: #16a34a;
  border-radius: 50%;
}

@media (max-width: 850px) {
  .calculator-container {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 550px) {
  .calculator-page {
    padding: 25px 15px;
  }

  .page-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .calculator-card {
    padding: 15px;
  }

  .calculator-button {
    min-height: 55px;
  }
}
</style>