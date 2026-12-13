<template>
  <div class="scientific-page">

    <!-- Page Header -->
    <header class="page-header">
      <div>
        <h1>Scientific Calculator</h1>
        <p>Perform advanced mathematical and scientific calculations.</p>
      </div>

      <span class="module-badge">Scientific Module</span>
    </header>

    <!-- Calculator Card -->
    <section class="calculator-card">

      <div class="card-heading">
        <h2>Scientific Calculations</h2>
        <p>Select an operation and enter the required values.</p>
      </div>

      <!-- Operation Selection -->
      <div class="form-group">
        <label for="operation">Select Calculation</label>

        <select
          id="operation"
          v-model="selectedOperation"
          @change="clearCalculator"
        >
          <option
            v-for="operation in operations"
            :key="operation.value"
            :value="operation.value"
          >
            {{ operation.label }}
          </option>
        </select>
      </div>

      <!-- Dynamic Inputs -->
      <div class="input-grid">

        <div
          v-for="field in currentFields"
          :key="field.name"
          class="form-group"
        >
          <label :for="field.name">{{ field.label }}</label>

          <input
            :id="field.name"
            v-model="inputs[field.name]"
            type="number"
            :placeholder="field.placeholder"
            step="any"
          />
        </div>

      </div>

      <!-- Buttons -->
      <div class="button-group">

        <button
          class="calculate-button"
          :disabled="isCalculating"
          @click="performCalculation"
        >
          {{ isCalculating ? 'Calculating...' : 'Calculate' }}
        </button>

        <button
          class="clear-button"
          @click="clearCalculator"
        >
          Clear
        </button>

      </div>

      <!-- Error Message -->
      <div v-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </div>

      <!-- Result -->
      <div class="result-display">

        <span>Calculation Result</span>

        <h2 v-if="result !== null">
          {{ formatResult(result) }}
        </h2>

        <h2 v-else class="empty-result">0</h2>

      </div>

    </section>

    <!-- Information Card -->
    <section class="information-card">

      <h3>About Scientific Calculator</h3>

      <p>
        This module provides advanced mathematical operations,
        including powers, roots, trigonometric functions,
        logarithms, factorials, absolute values and rounding.
        Trigonometric calculations use degree-based inputs.
      </p>

    </section>

  </div>
</template>


<script setup>
import { ref, computed, reactive } from 'vue'

import {
  calculateScientific
} from '../services/scientificCalculatorService'


// Available Scientific Operations

const operations = [
  { value: 'square', label: 'Square (x²)' },
  { value: 'cube', label: 'Cube (x³)' },
  { value: 'sqrt', label: 'Square Root (√x)' },
  { value: 'cbrt', label: 'Cube Root (∛x)' },
  { value: 'sin', label: 'Sine (sin)' },
  { value: 'cos', label: 'Cosine (cos)' },
  { value: 'tan', label: 'Tangent (tan)' },
  { value: 'ln', label: 'Natural Logarithm (ln)' },
  { value: 'log10', label: 'Common Logarithm (log10)' },
  { value: 'factorial', label: 'Factorial (n!)' },
  { value: 'abs', label: 'Absolute Value |x|' },
  { value: 'round', label: 'Round Number' },
  { value: 'power', label: 'Power (xʸ)' }
]


// Selected Operation

const selectedOperation = ref('square')


// Input Values

const inputs = reactive({
  a: '',
  b: ''
})


// Result and Status

const result = ref(null)

const errorMessage = ref('')

const isCalculating = ref(false)


// Input Field Definitions

const fieldDefinitions = {

  square: [
    {
      name: 'a',
      label: 'Number',
      placeholder: 'Enter a number'
    }
  ],

  cube: [
    {
      name: 'a',
      label: 'Number',
      placeholder: 'Enter a number'
    }
  ],

  sqrt: [
    {
      name: 'a',
      label: 'Number',
      placeholder: 'Enter a number'
    }
  ],

  cbrt: [
    {
      name: 'a',
      label: 'Number',
      placeholder: 'Enter a number'
    }
  ],

  sin: [
    {
      name: 'a',
      label: 'Angle (Degrees)',
      placeholder: 'Enter angle'
    }
  ],

  cos: [
    {
      name: 'a',
      label: 'Angle (Degrees)',
      placeholder: 'Enter angle'
    }
  ],

  tan: [
    {
      name: 'a',
      label: 'Angle (Degrees)',
      placeholder: 'Enter angle'
    }
  ],

  ln: [
    {
      name: 'a',
      label: 'Number',
      placeholder: 'Enter a positive number'
    }
  ],

  log10: [
    {
      name: 'a',
      label: 'Number',
      placeholder: 'Enter a positive number'
    }
  ],

  factorial: [
    {
      name: 'a',
      label: 'Number',
      placeholder: 'Enter a non-negative integer'
    }
  ],

  abs: [
    {
      name: 'a',
      label: 'Number',
      placeholder: 'Enter a number'
    }
  ],

  round: [
    {
      name: 'a',
      label: 'Number',
      placeholder: 'Enter a number'
    }
  ],

  power: [
    {
      name: 'a',
      label: 'Base Number',
      placeholder: 'Enter base number'
    },
    {
      name: 'b',
      label: 'Exponent',
      placeholder: 'Enter exponent'
    }
  ]

}


// Dynamically Display Input Fields

const currentFields = computed(() => {
  return fieldDefinitions[selectedOperation.value]
})


// Perform Scientific Calculation

async function performCalculation() {

  errorMessage.value = ''

  result.value = null

  const fields = currentFields.value

  const values = {}


  // Validate Inputs

  for (const field of fields) {

    const value = inputs[field.name]

    if (
      String(value).trim() === '' ||
      !Number.isFinite(Number(value))
    ) {

      errorMessage.value =
        `Please enter a valid ${field.label.toLowerCase()}.`

      return
    }

    values[field.name] = Number(value)

  }


  // Call Backend API

  try {

    isCalculating.value = true

    const response = await calculateScientific(
      selectedOperation.value,
      values.a,
      values.b !== undefined ? values.b : null
    )

    result.value = response.result

  } catch (error) {

    errorMessage.value = error.message

  } finally {

    isCalculating.value = false

  }

}


// Clear Calculator

function clearCalculator() {

  inputs.a = ''

  inputs.b = ''

  result.value = null

  errorMessage.value = ''

}


// Format Result

function formatResult(value) {

  return Number(value).toLocaleString('en-IN', {
    maximumFractionDigits: 8
  })

}

</script>


<style scoped>

/* Main Page */

.scientific-page {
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

.page-header p,
.card-heading p,
.information-card p {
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


/* Cards */

.calculator-card,
.information-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 28px;
  box-shadow: var(--shadow-sm);
}


/* Card Heading */

.card-heading {
  margin-bottom: 26px;
}

.card-heading h2 {
  font-size: 21px;
  margin-bottom: 7px;
}


/* Form Groups */

.form-group {
  display: flex;
  flex-direction: column;
  gap: 9px;
  margin-bottom: 22px;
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

.calculate-button,
.clear-button {
  padding: 12px 24px;
  border: none;
  border-radius: var(--radius-md);
  font-weight: 600;
  transition: background 0.2s ease;
}

.calculate-button {
  background: var(--primary);
  color: white;
}

.calculate-button:hover {
  background: var(--primary-dark);
}

.calculate-button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.clear-button {
  background: var(--surface);
  color: var(--text-primary);
  border: 1px solid var(--border);
}

.clear-button:hover {
  background: var(--background);
}


/* Result Display */

.result-display {
  margin-top: 28px;
  padding: 24px;
  background: var(--primary-light);
  border-radius: var(--radius-md);
}

.result-display span {
  color: var(--text-secondary);
  font-size: 14px;
}

.result-display h2 {
  margin-top: 10px;
  font-size: 30px;
  color: var(--primary);
  overflow-wrap: anywhere;
}

.empty-result {
  opacity: 0.35;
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


/* Information Card */

.information-card {
  margin-top: 24px;
}

.information-card h3 {
  margin-bottom: 10px;
}


/* Responsive Design */

@media (max-width: 768px) {

  .scientific-page {
    padding: 20px;
  }

  .page-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .input-grid {
    grid-template-columns: 1fr;
  }

  .calculator-card,
  .information-card {
    padding: 20px;
  }

}

@media (max-width: 480px) {

  .scientific-page {
    padding: 15px;
  }

  .page-header h1 {
    font-size: 24px;
  }

  .button-group {
    flex-direction: column;
  }

  .calculate-button,
  .clear-button {
    width: 100%;
  }

  .result-display h2 {
    font-size: 25px;
  }

}

</style>