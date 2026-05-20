import os
import sys
import smtplib
from dotenv import load_dotenv

# Add the directory containing email_drafter to the path
sys.path.append(os.path.dirname(__file__))
from email_drafter import draft_email

# Load environment variables
env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
load_dotenv(env_path)

SMTP_SERVER = os.environ.get("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", 587))
# Updated to match the actual .env keys
SENDER_EMAIL = os.environ.get("EMAIL_SENDER")
SENDER_PASSWORD = os.environ.get("EMAIL_PASSWORD")

INPUT_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'Phase_4_Note_Generator', 'output', 'weekly_pulse.md')

def send_weekly_pulse(receiver_email, receiver_name=None):
    print(f"Starting Phase 5: Email Delivery to {receiver_email} ({receiver_name or 'No Name'})...")
    
    if not all([SENDER_EMAIL, SENDER_PASSWORD]):
        print("Error: Missing sender email configuration in .env file.")
        print("Ensure EMAIL_SENDER and EMAIL_PASSWORD are set.")
        return False
        
    if not receiver_email:
        print("Error: Receiver email is required.")
        return False
        
    if not os.path.exists(INPUT_FILE):
        print(f"Error: Weekly pulse file {INPUT_FILE} not found.")
        return False
        
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        md_content = f.read()
        
    # Extract date from first few lines if possible
    date_str = "Weekly"
    for line in md_content.split('\n'):
        if line.startswith("**Date:**"):
            date_str = line.split("**Date:**")[1].strip()
            break
            
    # Draft email
    msg = draft_email(md_content, date_str, receiver_name)
    msg['From'] = SENDER_EMAIL
    msg['To'] = receiver_email
    
    print(f"Connecting to SMTP server {SMTP_SERVER}:{SMTP_PORT}...")
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        print(f"Successfully sent Weekly Pulse email to {receiver_email}")
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False

if __name__ == "__main__":
    # If run directly, you can pass the email and name as arguments
    test_receiver = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("RECEIVER_EMAIL")
    test_name = sys.argv[2] if len(sys.argv) > 2 else "Stakeholder"
    
    if test_receiver:
        send_weekly_pulse(test_receiver, test_name)
    else:
        print("Usage: python email_sender.py <receiver_email> [receiver_name]")
        print("Or set RECEIVER_EMAIL in your .env file for testing.")
