const API_BASE_URL = 'http://127.0.0.1:5000'


// Retrieve all calculation history
export async function getCalculationHistory() {
  try {
    const response = await fetch(
      `${API_BASE_URL}/api/history`
    )

    const data = await response.json()

    if (!response.ok) {
      throw new Error(data.message || 'Unable to retrieve history.')
    }

    return data

  } catch (error) {
    throw new Error(
      error.message || 'Unable to connect to the server.'
    )
  }
}


// Delete one calculation
export async function deleteCalculation(id) {
  try {
    const response = await fetch(
      `${API_BASE_URL}/api/history/${id}`,
      {
        method: 'DELETE'
      }
    )

    const data = await response.json()

    if (!response.ok) {
      throw new Error(data.message || 'Unable to delete calculation.')
    }

    return data

  } catch (error) {
    throw new Error(
      error.message || 'Unable to connect to the server.'
    )
  }
}


// Delete all calculation history
export async function clearCalculationHistory() {
  try {
    const response = await fetch(
      `${API_BASE_URL}/api/history`,
      {
        method: 'DELETE'
      }
    )

    const data = await response.json()

    if (!response.ok) {
      throw new Error(data.message || 'Unable to clear history.')
    }

    return data

  } catch (error) {
    throw new Error(
      error.message || 'Unable to connect to the server.'
    )
  }
}