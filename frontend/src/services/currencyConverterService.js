const API_BASE_URL = 'http://127.0.0.1:5000'

export async function convertCurrency(amount, fromCurrency, toCurrency) {
  try {
    const payload = {
      amount: Number(amount),
      from_currency: fromCurrency,
      to_currency: toCurrency
    }

    const response = await fetch(
      `${API_BASE_URL}/api/calculator/currency`,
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
      throw new Error(data.message || 'Currency conversion failed.')
    }

    return data

  } catch (error) {
    throw new Error(
      error.message || 'Unable to connect to the currency service.'
    )
  }
}