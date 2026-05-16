import os
from flask import Flask, render_template, request, jsonify, redirect, url_for
from werkzeug.utils import secure_filename
import weather
import market
import model
import finance
import chat
import feedback
import fertilizer

app = Flask(__name__)
# Configure secret key for session/flash messages if needed
app.secret_key = 'super_secret_agri_key'

# Configure upload directory
UPLOAD_FOLDER = os.path.join('static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Initialize our local databases
market.init_db()
finance.init_db()
feedback.init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/disease', methods=['GET', 'POST'])
def disease_detection():
    if request.method == 'POST':
        if 'file' not in request.files:
            return jsonify({'error': 'No file part'})
            
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No selected file'})
            
        if file:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Predict
            result = model.predict_disease(filepath)
            
            # Return JSON for AJAX response, including the image url
            result['image_url'] = url_for('static', filename='uploads/' + filename)
            return jsonify(result)
            
    return render_template('disease.html')

@app.route('/weather')
def weather_report():
    lat = request.args.get('lat')
    lon = request.args.get('lon')
    if lat and lon:
        data = weather.fetch_weather_data(lat=float(lat), lon=float(lon))
    else:
        data = weather.fetch_weather_data()
    return render_template('weather.html', weather_data=data)

@app.route('/market')
def market_prices():
    prices = market.get_all_prices()
    return render_template('market.html', prices=prices)

@app.route('/finance')
def finance_dashboard():
    transactions = finance.get_all_transactions()
    summary = finance.get_financial_summary()
    chart_data = finance.get_chart_data()
    return render_template('finance.html', transactions=transactions, summary=summary, chart_data=chart_data)

@app.route('/finance/add', methods=['POST'])
def add_finance_record():
    t_type = request.form.get('t_type')
    description = request.form.get('description')
    amount = float(request.form.get('amount', 0.0))
    category = request.form.get('category')
    
    finance.add_transaction(t_type, description, amount, category)
    return redirect(url_for('finance_dashboard'))

@app.route('/advisor')
def ai_advisor():
    return render_template('advisor.html')

@app.route('/advisor/ask', methods=['POST'])
def ask_advisor():
    data = request.get_json()
    question = data.get('question', '')
    
    answer = chat.ask_farming_ai(question)
    return jsonify({'answer': answer})

@app.route('/api/market/live')
def api_market_live():
    live_prices = market.get_live_prices()
    return jsonify(live_prices)

@app.route('/api/rate', methods=['POST'])
def submit_rating():
    data = request.get_json()
    rating = data.get('rating')
    comment = data.get('comment', '')
    if rating:
        feedback.add_rating(rating, comment)
        return jsonify({'status': 'success'})
    return jsonify({'error': 'Missing rating'})

@app.route('/reviews')
def view_reviews():
    reviews = feedback.get_all_reviews()
    total = len(reviews)
    avg_rating = 0
    if total > 0:
        avg_rating = round(sum(r['rating'] for r in reviews) / total, 1)
    
    return render_template('reviews.html', reviews=reviews, total=total, avg_rating=avg_rating)

@app.route('/fertilizer')
def view_fertilizers():
    data = fertilizer.get_all_fertilizers()
    return render_template('fertilizer.html', fertilizers=data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
   
