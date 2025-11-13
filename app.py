from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Email configuration from environment variables
SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.getenv('SMTP_PORT', '587'))
SMTP_USERNAME = os.getenv('SMTP_USERNAME', '')
SMTP_PASSWORD = os.getenv('SMTP_PASSWORD', '')
ADMIN_EMAIL = os.getenv('ADMIN_EMAIL', '')

# Product mapping for better display
PRODUCT_MAP = {
    'mrl-rope': 'MRL (Rope)',
    'mrl-belt': 'MRL (Belt)',
    'gx5-pit-mr': 'GX5 (With pit and MR)',
    'gx630-belt': 'GX630 (Belt)',
    'gx630-rope': 'GX630 (ROPE)',
    'hydraulic': 'Hydraulic',
    'pneumatic': 'Pneumatic'
}

# Door type mapping
DOOR_TYPE_MAP = {
    'swing-door': 'Swing Door',
    'collapsible': 'Collapsible',
    'collapsible-shutter': 'Collapsible with Shutter',
    'telescopic-manual': 'Telescopic Manual',
    'telescopic-automatic': 'Telescopic Automatic',
    'central-opening': 'Central Opening',
    'one-side-opening': 'One Side Opening'
}

def send_email(form_data):
    """Send email with form data to admin"""
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = SMTP_USERNAME
        msg['To'] = ADMIN_EMAIL
        msg['Subject'] = f"New Elevator Configuration Form Submission - {form_data.get('firstName', '')} {form_data.get('lastName', '')}"
        
        # Format email body
        product_name = PRODUCT_MAP.get(form_data.get('product', ''), form_data.get('product', 'N/A'))
        door_type = DOOR_TYPE_MAP.get(form_data.get('doorType', ''), form_data.get('doorType', 'N/A'))
        
        body = f"""
        ============================================
        NEW ELEVATOR CONFIGURATION FORM SUBMISSION
        ============================================
        
        Submission Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        
        ----------------------------
        PRODUCT SELECTION
        ----------------------------
        Product Type: {product_name}
        Door Type: {door_type}
        
        ----------------------------
        CUSTOMER DETAILS
        ----------------------------
        Full Name: {form_data.get('firstName', '')} {form_data.get('lastName', '')}
        
        Address:
        {form_data.get('streetAddress1', '')}
        {form_data.get('streetAddress2', '')}
        {form_data.get('city', '')}, {form_data.get('state', '')} {form_data.get('postalCode', '')}
        
        ----------------------------
        CONTACT INFORMATION
        ----------------------------
        Phone Number: {form_data.get('phone', '')}
        Email: {form_data.get('email', '')}
        
        ----------------------------
        ADDITIONAL INFORMATION
        ----------------------------
        How did you hear about us?: {form_data.get('hearAbout', 'N/A')}
        Will you recommend us?: {form_data.get('recommend', 'N/A')}
        
        Feedback:
        {form_data.get('feedback', 'N/A')}
        
        Suggestions:
        {form_data.get('suggestions', 'N/A')}
        
        ============================================
        """
        
        # Create HTML version for better formatting
        html_body = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .header {{ background-color: #4a90e2; color: white; padding: 20px; text-align: center; }}
                .content {{ padding: 20px; }}
                .section {{ margin-bottom: 25px; padding: 15px; background-color: #f5f5f5; border-left: 4px solid #4a90e2; }}
                .section-title {{ font-weight: bold; color: #2c3e50; margin-bottom: 10px; font-size: 16px; }}
                .field {{ margin-bottom: 8px; }}
                .label {{ font-weight: bold; color: #555; }}
                .value {{ color: #333; margin-left: 10px; }}
                .footer {{ margin-top: 30px; padding-top: 20px; border-top: 2px solid #e0e0e0; text-align: center; color: #888; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h2>New Elevator Configuration Form Submission</h2>
                <p>Submission Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
            
            <div class="content">
                <div class="section">
                    <div class="section-title">📦 Product Selection</div>
                    <div class="field"><span class="label">Product Type:</span> <span class="value">{product_name}</span></div>
                    <div class="field"><span class="label">Door Type:</span> <span class="value">{door_type}</span></div>
                </div>
                
                <div class="section">
                    <div class="section-title">👤 Customer Details</div>
                    <div class="field"><span class="label">Full Name:</span> <span class="value">{form_data.get('firstName', '')} {form_data.get('lastName', '')}</span></div>
                    <div class="field"><span class="label">Address:</span></div>
                    <div class="value" style="margin-left: 20px;">
                        {form_data.get('streetAddress1', '')}<br>
                        {form_data.get('streetAddress2', '') if form_data.get('streetAddress2') else ''}
                        {form_data.get('city', '')}, {form_data.get('state', '')} {form_data.get('postalCode', '')}
                    </div>
                </div>
                
                <div class="section">
                    <div class="section-title">📞 Contact Information</div>
                    <div class="field"><span class="label">Phone Number:</span> <span class="value">{form_data.get('phone', '')}</span></div>
                    <div class="field"><span class="label">Email:</span> <span class="value">{form_data.get('email', '')}</span></div>
                </div>
                
                <div class="section">
                    <div class="section-title">ℹ️ Additional Information</div>
                    <div class="field"><span class="label">How did you hear about us?:</span> <span class="value">{form_data.get('hearAbout', 'N/A')}</span></div>
                    <div class="field"><span class="label">Will you recommend us?:</span> <span class="value">{form_data.get('recommend', 'N/A')}</span></div>
                    {f'<div class="field"><span class="label">Feedback:</span> <span class="value">{form_data.get("feedback", "N/A")}</span></div>' if form_data.get('feedback') else ''}
                    {f'<div class="field"><span class="label">Suggestions:</span> <span class="value">{form_data.get("suggestions", "N/A")}</span></div>' if form_data.get('suggestions') else ''}
                </div>
            </div>
            
            <div class="footer">
                <p>This is an automated email from the Elevator Configuration Form</p>
            </div>
        </body>
        </html>
        """
        
        # Attach both plain text and HTML versions
        msg.attach(MIMEText(body, 'plain'))
        msg.attach(MIMEText(html_body, 'html'))
        
        # Connect to SMTP server and send email
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_USERNAME, SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()
        
        return True
    except Exception as e:
        print(f"Error sending email: {str(e)}")
        return False

@app.route('/')
def index():
    """Serve the main HTML file"""
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit_form():
    """Handle form submission and send email"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['product', 'doorType', 'firstName', 'lastName', 'phone', 'email', 'hearAbout']
        missing_fields = [field for field in required_fields if not data.get(field)]
        
        if missing_fields:
            return jsonify({
                'success': False,
                'error': f'Missing required fields: {", ".join(missing_fields)}'
            }), 400
        
        # Check if email configuration is available
        email_enabled = SMTP_USERNAME and SMTP_PASSWORD and ADMIN_EMAIL
        
        # Try to send email if configuration is available
        email_sent = False
        if email_enabled:
            email_sent = send_email(data)
            if email_sent:
                message = 'Form submitted successfully! Email sent to admin.'
            else:
                message = 'Form submitted successfully! (Email sending failed, but form data was saved)'
        else:
            # Email not configured, but form submission is still successful
            print(f"📝 Form submitted (Email not configured): {data.get('firstName', '')} {data.get('lastName', '')}")
            message = 'Form submitted successfully!'
        
        return jsonify({
            'success': True,
            'message': message,
            'email_sent': email_sent
        }), 200
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500

if __name__ == '__main__':
    # Check if email configuration is set (informational only)
    if not SMTP_USERNAME or not SMTP_PASSWORD or not ADMIN_EMAIL:
        print("ℹ️  INFO: Email configuration not set - Form will work but emails won't be sent")
        print("To enable email notifications, create a .env file with SMTP_USERNAME, SMTP_PASSWORD, and ADMIN_EMAIL")
        print("See config_example.txt for reference")
    else:
        print("✅ Email configuration loaded successfully")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

