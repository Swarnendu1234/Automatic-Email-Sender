import argparse
import os
import smtplib
import csv
import time
from email.message import EmailMessage

def send_email(sender_email, sender_password, recipient_email, university_name):
    """Send APS inquiry email to a single recipient"""
    subject = "Inquiry Regarding APS Certificate Requirement for M.Sc. Data Engineering and Analytics Application"
    body = f"""Respected Admission Committee,

I hope this email finds you well.

I am currently pursuing my B.Tech degree in India and am interested in applying for the M.Sc. Data Engineering and Analytics program at {university_name}.

I understand that for certain applicants from India, an APS (Akademische Prüfstelle) certificate may be required as part of the admission process. I would like to confirm whether this certificate is mandatory for my application to your program.

Your guidance on this matter will help me prepare my application documents accordingly.

Thank you for your time and assistance. I look forward to your response.

Kind regards,  
Swarnendu Majumder


Sehr geehrtes Zulassungskomitee,

ich hoffe, diese E-Mail erreicht Sie wohlauf.

Derzeit studiere ich in Indien im Bachelorstudiengang (B.Tech) und interessiere mich für eine Bewerbung für den Masterstudiengang Data Engineering and Analytics an der {university_name}.

Ich habe verstanden, dass für bestimmte Bewerberinnen und Bewerber aus Indien ein APS (Akademische Prüfstelle) Zertifikat als Teil des Zulassungsverfahrens erforderlich sein kann.  
Ich möchte gerne bestätigen, ob dieses Zertifikat für meine Bewerbung für Ihr Programm verpflichtend ist.

Ihre Rückmeldung zu diesem Punkt wird mir helfen, meine Bewerbungsunterlagen entsprechend vorzubereiten.

Vielen Dank für Ihre Zeit und Unterstützung.  
Ich freue mich auf Ihre Antwort.

Mit freundlichen Grüßen  
Swarnendu Majumder
"""

    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(sender_email, sender_password)
            smtp.send_message(msg)
        return True, None
    except Exception as e:
        return False, str(e)

def send_bulk_emails(csv_file_path, sender_email, sender_password, delay=2):
    """Send emails to multiple recipients from CSV file"""
    success_count = 0
    failed_count = 0
    
    try:
        with open(csv_file_path, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            
            # Check if required columns exist
            if 'email' not in reader.fieldnames or 'university' not in reader.fieldnames:
                print("Error: CSV file must contain 'email' and 'university' columns")
                return
            
            print(f"Processing {sum(1 for _ in open(csv_file_path, 'r', encoding='utf-8')) - 1} recipients...")
            print("-" * 60)
            
            for row_num, row in enumerate(reader, start=1):
                email = row['email'].strip()
                university = row['university'].strip()
                
                if not email or not university:
                    print(f"Row {row_num}: Skipping - missing email or university")
                    failed_count += 1
                    continue
                
                print(f"Row {row_num}: Sending to {email} ({university})...", end=" ")
                
                success, error = send_email(sender_email, sender_password, email, university)
                
                if success:
                    print("✓ SUCCESS")
                    success_count += 1
                else:
                    print(f"✗ FAILED - {error}")
                    failed_count += 1
                
                # Add delay between emails to avoid rate limiting
                if delay > 0:
                    time.sleep(delay)
    
    except FileNotFoundError:
        print(f"Error: CSV file '{csv_file_path}' not found")
        return
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        return
    
    print("-" * 60)
    print(f"Summary: {success_count} sent successfully, {failed_count} failed")

def load_env_file():
    """Load environment variables from .env file if it exists"""
    env_path = '.env'
    if os.path.exists(env_path):
        with open(env_path, 'r') as file:
            for line in file:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()

def main():
    # Load environment variables from .env file if it exists
    load_env_file()
    
    parser = argparse.ArgumentParser(description="Send APS certificate inquiry email(s).")
    
    # Create mutually exclusive group for single vs bulk sending
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--to', help="Single recipient's email address")
    group.add_argument('--csv', help="Path to CSV file with email and university columns")
    
    parser.add_argument('--university', help="University name (required when using --to)")
    parser.add_argument('--delay', type=int, default=2, 
                       help="Delay in seconds between emails when using CSV (default: 2)")
    
    args = parser.parse_args()
    
    # Validate arguments
    if args.to and not args.university:
        parser.error("--university is required when using --to")
    if args.csv and args.university:
        print("Warning: --university argument ignored when using CSV file")

    sender_email = os.environ.get('SENDER_EMAIL')
    sender_password = os.environ.get('SENDER_APP_PASSWORD')

    if not sender_email or not sender_password:
        print("Error: SENDER_EMAIL and SENDER_APP_PASSWORD environment variables must be set.")
        return

    if args.to:
        # Single email mode
        print(f"Sending email to {args.to} ({args.university})...")
        success, error = send_email(sender_email, sender_password, args.to, args.university)
        
        if success:
            print(f"✓ Email sent successfully to {args.to}")
        else:
            print(f"✗ Failed to send email: {error}")
    
    elif args.csv:
        # Bulk email mode
        send_bulk_emails(args.csv, sender_email, sender_password, args.delay)

if __name__ == "__main__":
    main()
