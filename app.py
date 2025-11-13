from flask import Flask, render_template, request, jsonify, redirect
import stripe

app = Flask(__name__)

# Get your keys from https://dashboard.stripe.com/test/apikeys
stripe.api_key = "sk_test_51SS9D41KyWaK9F6Un8H3yKCTxN3qLEfrbEHE1tCCxToHKfFJlJiIWTgwc0yRevCtu2VQTsEzshyDt18KTN6jZgdr00R5mH5bau"  # Replace with your actual key

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/contact')
def contacts():
    return render_template('contact.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/store')
def store():
    return render_template('store.html')

@app.route('/create-checkout-session', methods=['POST'])
def create_checkout_session():
    data = request.json
    
    try:
        # Create a Stripe checkout session
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {
                        'name': data['product_name'],
                        'description': data.get('description', ''),
                    },
                    'unit_amount': int(float(data['price'].replace('$', '').replace(',', '')) * 100),
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url='http://localhost:5000/success',
            cancel_url='http://localhost:5000/store',
        )
        return jsonify({'id': checkout_session.id})
    except Exception as e:
        return jsonify(error=str(e)), 403

@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)