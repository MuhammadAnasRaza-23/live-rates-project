from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import random
import asyncio

app = FastAPI()

class ChatRequest(BaseModel):
    message: str
    domain: str = "general"

# --- Mock Data Generators ---
def generate_rates(base_rates, current_rates, volatility=0.0005):
    for asset, price in current_rates.items():
        change_pct = random.uniform(-volatility, volatility)
        current_rates[asset] = price * (1 + change_pct)
    return current_rates

# 1. Gold (rates per Ounce)
base_gold = {
    "USD": 2150.00, "EUR": 1980.50, "GBP": 1700.20, "JPY": 320500.00, "CAD": 2900.80, "AUD": 3250.40, "CHF": 1900.10, "CNH": 15400.00, "INR": 178500.00, "PKR": 600000.00,
    "AED": 7890.50, "SAR": 8062.50, "QAR": 7826.00, "ZAR": 40500.00, "BRL": 10700.00, "RUB": 195000.00, "TRY": 68000.00, "MXN": 36000.00,
    "SGD": 2880.00, "NZD": 3520.00, "HKD": 16800.00, "KRW": 2850000.00, "SEK": 22500.00, "NOK": 23000.00, "DKK": 14750.00,
    "MYR": 10150.00, "THB": 77500.00, "IDR": 33500000.00, "PHP": 120500.00, "VND": 53000000.00, "EGP": 102000.00, "NGN": 3300000.00,
    "KES": 285000.00, "ARS": 1820000.00, "CLP": 2080000.00, "COP": 8300000.00, "PEN": 8000.00, "PLN": 8500.00, "HUF": 775000.00,
    "CZK": 50000.00, "ILS": 7800.00, "KWD": 660.00, "BHD": 810.00, "OMR": 825.00, "JOD": 1520.00, "LBP": 192000000.00, "BDT": 235000.00, "LKR": 650000.00, "NPR": 285000.00, "AFN": 155000.00
}
current_gold = {k: v + random.uniform(-v*0.005, v*0.005) for k, v in base_gold.items()}

# 2. Stocks (Tech & Global - Price in USD)
base_stocks = {"AAPL": 175.50, "MSFT": 420.30, "GOOGL": 145.80, "TSLA": 190.20, "AMZN": 178.50, "NVDA": 850.10, "META": 500.20, "NFLX": 600.50, "JPM": 190.40, "V": 280.90}
current_stocks = {k: v + random.uniform(-v*0.01, v*0.01) for k, v in base_stocks.items()}

# 3. Oil (Crude Variants - Price in USD per barrel)
base_oil = {"WTI Crude": 82.50, "Brent Crude": 86.20, "Dubai Crude": 84.10, "OPEC Basket": 85.50, "Urals": 70.20, "Bonny Light": 87.10, "Saharan": 86.80, "Minas": 83.40, "Tapis": 88.50, "Mars": 81.90}
current_oil = {k: v + random.uniform(-v*0.015, v*0.015) for k, v in base_oil.items()}

# 4. Estate (Avg Price per Sq. Meter in USD)
base_estate = {"New York": 15000, "London": 13500, "Tokyo": 11000, "Dubai": 8500, "Singapore": 18000, "Hong Kong": 25000, "Paris": 12500, "Sydney": 10500, "Mumbai": 5500, "Toronto": 9500}
current_estate = {k: v + random.uniform(-v*0.002, v*0.002) for k, v in base_estate.items()}

# 5. Gas (Natural Gas & Fuel - Price per MMBtu in USD)
base_gas = {"Henry Hub": 2.50, "UK NBP": 8.20, "TTF (Euro)": 8.50, "JKM (Asia)": 9.80, "AECO (Can)": 1.90, "Waha Hub": 1.50, "Dawn": 2.10, "Nymex": 2.60, "SoCal Gas": 3.10, "Chicago": 2.40}
current_gas = {k: v + random.uniform(-v*0.02, v*0.02) for k, v in base_gas.items()}


@app.get("/api/rates/{domain}")
async def get_rates(domain: str):
    response_data = []
    if domain == "gold":
        rates = generate_rates(base_gold, current_gold, 0.0005)
    elif domain == "stocks":
        rates = generate_rates(base_stocks, current_stocks, 0.001)
    elif domain == "oil":
        rates = generate_rates(base_oil, current_oil, 0.002)
    elif domain == "estate":
        rates = generate_rates(base_estate, current_estate, 0.0001)
    elif domain == "gas":
        rates = generate_rates(base_gas, current_gas, 0.003)
    else:
        return {"error": "Domain not found"}

    for asset, price in rates.items():
        # Using "currency" key for legacy frontend compatibility (asset name maps to currency field)
        response_data.append({"currency": asset, "price": round(price, 2)})
    return {"rates": response_data}

@app.post("/api/chat")
async def chat_with_ai(request: ChatRequest):
    user_message = request.message.lower()
    domain = request.domain.lower()
    
    await asyncio.sleep(1) # simulate network delay
    
    if "hello" in user_message or "hi" in user_message:
        return {"reply": f"Hello! I am Muhammad. I am your specialized AI assistant for the {domain.capitalize()} dashboard. How can I help you analyze the market today?"}
    
    # Domain specific mock responses
    if domain == "gold":
        response = f"As the Muhammad Gold expert, I can tell you the market is currently experiencing standard volatility. My simulated data tracks 10 major assets. To give you a fully intelligent answer on '{request.message}', a real LLM API key is needed."
    elif domain == "stocks":
        response = f"I'm observing the tech and global equities market. Tracking giants like AAPL and MSFT shows dynamic intraday movement! For a detailed analysis on '{request.message}', please securely add an OpenAI API key."
    elif domain == "oil":
        response = f"Crude markets like WTI and Brent are sensitive to geopolitical events. Your question about '{request.message}' is insightful. Once an LLM is plugged in, I can break down OPEC+ strategies!"
    elif domain == "estate":
        response = f"Global real estate per square meter varies wildly from Hong Kong to Dubai. Your query regarding '{request.message}' requires deep market context that a real LLM integration can provide here."
    elif domain == "gas":
        response = f"Natural gas benchmarks like Henry Hub and TTF are closely tied to seasonal demand. I can analyze '{request.message}' comprehensively once the developer adds a generative AI endpoint key!"
    else:
        response = f"I am Muhammad, your general AI hub assistant. My capabilities cover commodities, equities, and real estate. Ask me anything!"
        
    return {"reply": response}

app.mount("/", StaticFiles(directory=".", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8502, reload=True)
