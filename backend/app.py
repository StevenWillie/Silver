from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import requests

app = Flask(__name__)
CORS(app)

# API Key untuk goldapi.io
GOLDAPI_KEY = 'goldapi-81fd5dcf8f5e0c591f85e811dc31cd82-io'
GOLDAPI_URL = 'https://www.goldapi.io/api'

# Fetch real silver price dari goldapi.io
def get_real_silver_price():
    try:
        headers = {
            'x-access-token': GOLDAPI_KEY,
            'Content-Type': 'application/json'
        }
        # XAG adalah kode untuk Silver
        response = requests.get(f'{GOLDAPI_URL}/XAG/USD', headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            # goldapi.io mengembalikan harga per troy ounce
            if 'price' in data:
                return round(float(data['price']), 2)
    except Exception as e:
        print(f"Error fetching from goldapi.io: {e}")
    
    # Fallback: gunakan harga rata-rata saat ini (April 2026)
    return 32.50

# Generate data historis dengan harga real sebagai base
def generate_historical_data(days=60):
    current_price = get_real_silver_price()
    data = []
    current_date = datetime.now() - timedelta(days=days)
    
    # Generate data historis dengan volatilitas realistis
    for i in range(days):
        # Hitung harga berdasarkan trend mundur dari harga saat ini
        days_from_now = days - i
        trend = -days_from_now * 0.008  # Trend naik bertahap
        volatility = random.uniform(-0.8, 0.8)  # Volatilitas harian
        
        price = current_price + trend + volatility
        
        data.append({
            'date': (current_date + timedelta(days=i)).strftime('%Y-%m-%d'),
            'price': round(price, 2),
            'volume': random.randint(1400000, 1600000),
            'change': round(random.uniform(-2, 2), 2)
        })
    
    return data

# Prediksi harga masa depan menggunakan simple moving average + trend
def predict_future_prices(historical_data, days=7):
    prices = [d['price'] for d in historical_data[-30:]]
    avg_price = sum(prices) / len(prices)
    
    # Hitung trend
    recent_prices = prices[-7:]
    trend = (recent_prices[-1] - recent_prices[0]) / 7
    
    predictions = []
    last_date = datetime.strptime(historical_data[-1]['date'], '%Y-%m-%d')
    
    for i in range(1, days + 1):
        pred_date = last_date + timedelta(days=i)
        pred_price = avg_price + (trend * i) + random.uniform(-0.3, 0.3)
        
        predictions.append({
            'date': pred_date.strftime('%Y-%m-%d'),
            'price': round(pred_price, 2),
            'type': 'prediction'
        })
    
    return predictions

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'message': 'Server is running'})

@app.route('/api/silver/current', methods=['GET'])
def get_current_price():
    historical = generate_historical_data(60)
    current = historical[-1]
    previous = historical[-2]
    
    change = current['price'] - previous['price']
    change_percent = (change / previous['price']) * 100
    
    return jsonify({
        'price': current['price'],
        'date': current['date'],
        'change': round(change, 2),
        'change_percent': round(change_percent, 2),
        'volume': current['volume']
    })

@app.route('/api/silver/historical', methods=['GET'])
def get_historical():
    days = request.args.get('days', 60, type=int)
    data = generate_historical_data(days)
    return jsonify(data)

@app.route('/api/silver/predict', methods=['GET'])
def get_prediction():
    historical = generate_historical_data(60)
    predictions = predict_future_prices(historical, 7)
    
    return jsonify({
        'historical': historical[-30:],
        'predictions': predictions
    })

@app.route('/api/silver/stats', methods=['GET'])
def get_stats():
    data = generate_historical_data(60)
    prices = [d['price'] for d in data]
    
    return jsonify({
        'highest': round(max(prices), 2),
        'lowest': round(min(prices), 2),
        'average': round(sum(prices) / len(prices), 2),
        'volatility': round(np.std(prices), 2)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
