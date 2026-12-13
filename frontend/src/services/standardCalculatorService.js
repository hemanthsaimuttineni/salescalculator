const API_BASE_URL = 'http://127.0.0.1:5000'

export async function calculateStandard(operation, a, b = null) {
  try {
    const payload = {
      operation,
      a: Number(a)
    }

    if (b !== null) {
      payload.b = Number(b)
    }

    const response = await fetch(
      `${API_BASE_URL}/api/calculator/standard`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(payload)
      }
    )

    const data = await response.json()

    if (!response.ok) {
      throw new Error(data.message || 'Calculation failed.')
    }

    return data

  } catch (error) {
    throw new Error(
      error.message || 'Unable to connect to the calculator server.'
    )
  }
}