import os
from flask import Flask, render_template, request, jsonify
from flask_mail import Mail, Message
# We don't strictly need dotenv on Vercel (it uses System Env Vars), 
# but we keep it for local testing.
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# --- CONFIGURATION ---
# Using os.getenv ensures it works both Locally (.env) and on Vercel (Settings)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465  # 465 is often more reliable for SSL on Vercel
app.config['MAIL_USE_SSL'] = True
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_DEFAULT_SENDER')

mail = Mail(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/send-email', methods=['POST'])
def send_email():
    data = request.json
    sender = data.get('email')
    subject = data.get('subject')
    message_body = data.get('message')

    if not sender or not message_body:
        return jsonify({'error': 'Missing email or message'}), 400

    msg = Message(
        subject=f"New Contact: {subject}",
        recipients=[os.getenv('RECIPIENT_EMAIL')],
        body=f"From: {sender}\n\nMessage:\n{message_body}"
    )

    try:
        mail.send(msg)
        return jsonify({'success': 'Email sent successfully!'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Vercel ignores this block, but it's needed for local testing
if __name__ == '__main__':
    app.run(debug=True)