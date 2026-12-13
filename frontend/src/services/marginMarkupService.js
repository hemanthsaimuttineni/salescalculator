const API_BASE_URL = 'http://127.0.0.1:5000'

export async function calculateMarginMarkup(operation, values) {
  try {
    const payload = {
      operation
    }

    for (const [key, value] of Object.entries(values)) {
      payload[key] = Number(value)
    }

    const response = await fetch(
      `${API_BASE_URL}/api/calculator/margin-markup`,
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
      throw new Error(data.message || 'Margin & Markup calculation failed.')
    }

    return data

  } catch (error) {
    throw new Error(
      error.message || 'Unable to connect to the calculator server.'
    )
  }
}