# SALESCALCULATOR

SALESCALCULATOR is a full-stack calculator suite for sales and general calculations. It provides a Vue 3 frontend, a Python Flask API, and an SQLite database for calculation history.

## Features

### Standard Calculator

- Addition
- Subtraction
- Multiplication
- Division
- Modulus
- Power
- Percentage
- Square root

### Scientific Calculator

- Square and cube
- Square root and cube root
- Trigonometric functions
- Natural and base-10 logarithms
- Factorial
- Absolute value
- Rounding
- Power calculations

### Sales Calculator

- Revenue
- Cost
- Profit
- Profit margin
- Markup
- Commission
- Discount
- Successive discounts

### GST Calculator

- GST-exclusive and GST-inclusive amounts
- CGST
- SGST
- IGST
- Total amount

### Profit and Loss Calculator

- Profit and loss
- Profit and loss percentage
- Profit and loss analysis

### Margin and Markup Calculator

- Profit margin
- Markup percentage
- Selling price
- Cost price

### Currency Converter

- Currency conversion
- Exchange-rate lookup through the Frankfurter API
- Reverse conversion
- Currency swapping

Exchange rates are reference rates supplied by Frankfurter.

### Calculation History

- Automatically save completed calculations
- View previous calculations
- Delete one history record
- Clear all history

### Application Settings

- Light and dark themes
- Persistent theme preference
- Responsive sidebar and dashboard

## Technology Stack

### Frontend

- Vue.js 3
- Vue Router
- Vite
- JavaScript
- HTML5
- CSS3

### Backend

- Python
- Flask
- Flask-CORS
- Requests
- SQLite

### Testing

- Pytest
- Flask API tests
- Calculator unit tests

### External Service

- [Frankfurter Exchange Rates API](https://www.frankfurter.app/)

## Project Structure

```text
SALESCALCULATOR/
├── backend/
│   ├── calculator/
│   │   ├── currency.py
│   │   ├── gst.py
│   │   ├── margin_markup.py
│   │   ├── profit_loss.py
│   │   ├── sales.py
│   │   ├── scientific.py
│   │   ├── standard.py
│   │   └── validators.py
│   ├── database/
│   │   ├── db.py
│   │   └── salescalculator.db
│   ├── routes/
│   │   ├── currency_routes.py
│   │   ├── gst_routes.py
│   │   ├── history_routes.py
│   │   ├── margin_markup_routes.py
│   │   ├── profit_loss_routes.py
│   │   ├── sales_routes.py
│   │   ├── scientific_routes.py
│   │   └── standard_routes.py
│   ├── tests/
│   └── app.py
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── router/
│   │   ├── services/
│   │   ├── stores/
│   │   ├── styles/
│   │   ├── utils/
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── style.css
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
├── requirements.txt
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.10 or newer
- Node.js 18 or newer
- npm
- Internet access for live currency exchange rates

## Installation

Open a terminal in the project root directory.

### 1. Create and activate a Python virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run this command first:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 2. Install backend dependencies

```powershell
pip install -r requirements.txt
```

### 3. Install frontend dependencies

```powershell
cd frontend
npm install
cd ..
```

## Running the Application

Start the Flask backend from the project root:

```powershell
python backend/app.py
```

The backend runs at `http://127.0.0.1:5000`.

Open a second terminal and start the Vue development server:

```powershell
cd frontend
npm run dev
```

Open the local URL printed by Vite, normally `http://localhost:5173`.

Keep both terminals running while using the application.

## Running Tests

Run the backend test suite from the project root:

```powershell
pytest backend/tests
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Backend status |
| `GET` | `/api/health` | Health check |
| `POST` | `/api/calculator/standard` | Standard calculations |
| `POST` | `/api/calculator/scientific` | Scientific calculations |
| `POST` | `/api/calculator/sales` | Sales calculations |
| `POST` | `/api/calculator/gst` | GST calculations |
| `POST` | `/api/calculator/profit-loss` | Profit and loss calculations |
| `POST` | `/api/calculator/margin-markup` | Margin and markup calculations |
| `POST` | `/api/calculator/currency` | Currency conversion |
| `GET` | `/api/history` | Retrieve calculation history |
| `DELETE` | `/api/history/<id>` | Delete a history record |
| `DELETE` | `/api/history` | Clear calculation history |

## Database

The application uses SQLite. The database file is stored at:

```text
backend/database/salescalculator.db
```

The `calculation_history` table is created automatically when the backend starts.

## Troubleshooting

### Frontend cannot connect to the backend

- Confirm Flask is running on port `5000`.
- Open `http://127.0.0.1:5000/api/health` in a browser.
- Check that no other process is using port `5000`.

### Currency conversion does not work

- Confirm internet access is available.
- Verify that the Frankfurter API is reachable.
- Check the Flask terminal for API or network errors.

### Virtual environment activation fails

Run PowerShell as a normal user and execute:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```
