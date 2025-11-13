# Elevator Configuration Form

A modern web form for elevator product and door type selection with Python-based email notification system.

## Features

- ✅ Product selection (MRL, GX5, GX630, Hydraulic, Pneumatic)
- ✅ Door type selection (Swing, Collapsible, Telescopic, etc.)
- ✅ Customer details collection
- ✅ Contact information
- ✅ Feedback and suggestions
- ✅ Automatic email notification to admin
- ✅ Beautiful, responsive design

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Email Settings

Create a `.env` file in the project root with your email configuration:

```env
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
ADMIN_EMAIL=admin@example.com
```

**Important Notes:**

- **For Gmail**: You need to use an "App Password" instead of your regular password
  1. Go to Google Account > Security > 2-Step Verification
  2. Enable 2-Step Verification if not already enabled
  3. Go to App Passwords and generate a new app password
  4. Use this app password in `SMTP_PASSWORD`

- **For other email providers:**
  - Outlook: `smtp-mail.outlook.com`, Port 587
  - Yahoo: `smtp.mail.yahoo.com`, Port 587
  - Check with your email provider for custom SMTP settings

### 3. Run the Application

```bash
python app.py
```

The server will start on `http://localhost:5000`

### 4. Access the Form

Open your browser and navigate to:
```
http://localhost:5000
```

## Project Structure

```
Elevator_From/
├── app.py              # Flask backend server
├── requirements.txt    # Python dependencies
├── .env               # Email configuration (create this)
├── .gitignore         # Git ignore file
├── config_example.txt  # Email configuration example
├── README.md          # This file
├── templates/         # HTML templates
│   └── index.html     # Main form HTML
└── static/            # Static files (CSS, JS)
    ├── styles.css     # Form styling
    └── script.js      # Frontend JavaScript
```

## How It Works

1. User fills out the form on the frontend
2. Form data is sent to Flask backend (`/submit` endpoint)
3. Flask server validates the data
4. Email is sent to admin with all form details
5. Success message is displayed to the user

## Email Format

The admin will receive a well-formatted email containing:
- Product and door type selection
- Customer details (name, address)
- Contact information (phone, email)
- Additional information (feedback, suggestions, etc.)

## Troubleshooting

### Email not sending?

1. Check your `.env` file has correct credentials
2. For Gmail, ensure you're using an App Password
3. Check if your email provider allows SMTP access
4. Check server console for error messages

### Form not submitting?

1. Make sure Flask server is running
2. Check browser console for errors
3. Verify all required fields are filled

## License

This project is open source and available for use.

