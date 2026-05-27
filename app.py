from flask import Flask, request, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)  # यसले तिम्रो Netlify को फ्रन्टइन्डलाई यो पाइथन सर्भरसँग कुरा गर्न दिन्छ [cite: 1]

# अर्डरहरू स्टोर गर्ने एउटा सानो डेटाबेस (फाइल)
DATABASE_FILE = "orders.json"

def save_order(order_data):
    try:
        with open(DATABASE_FILE, "r") as f:
            orders = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        orders = []
    
    orders.append(order_data)
    with open(DATABASE_FILE, "w") as f:
        json.dump(orders, f, indent=4) # 

# @app.route मा 'channels' लाई बदलेर 'methods' बनाइएको छ
@app.route('/api/order', methods=['POST'])
def create_order():
    data = request.json
    if not data:
        return jsonify({"status": "error", "message": "No data received"}), 400
    
    # अर्डरको विवरण मिलाउने
    order_info = {
        "service": data.get("service"),
        "package": data.get("package"),
        "target_link_or_uid": data.get("target"),
        "status": "Pending (Waiting for Payment Verification)"
    }
    
    save_order(order_info) # [cite: 3]
    
    # यहाँ हामी इ-सेवा वा खल्तीको पेमेन्ट म्यासेज फिर्ता पठाउँछौँ
    return jsonify({
        "status": "success",
        "message": "Order Recorded Successfully!",
        "payment_instruction": "Please send money to eSewa ID: 98XXXXXXXX and send screenshot on Telegram/WhatsApp."
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)