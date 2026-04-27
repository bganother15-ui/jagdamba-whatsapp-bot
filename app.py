from flask import Flask, request

app = Flask(__name__)

# Your secret password for Meta
VERIFY_TOKEN = "Jagdamba_Secure_Token_2026"

# This creates the '/webhook' endpoint
@app.route('/webhook', methods=['GET', 'POST'])
def webhook():
    # Meta sends a GET request to verify the token
    if request.method == 'GET':
        mode = request.args.get('hub.mode')
        token = request.args.get('hub.verify_token')
        challenge = request.args.get('hub.challenge')

        if mode == 'subscribe' and token == VERIFY_TOKEN:
            print("Webhook Verified Successfully!")
            return challenge, 200
        else:
            return 'Verification token mismatch', 403

    # Later, Meta will send POST requests here when customers message you
    if request.method == 'POST':
        print("Received a new WhatsApp message!")
        return 'EVENT_RECEIVED', 200

if __name__ == '__main__':
    import os
    # Render provides a PORT environment variable
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
