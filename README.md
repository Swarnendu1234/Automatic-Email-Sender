# APS Inquiry Email Sender

A Python script to send standardized APS certificate inquiry emails to German universities.

## Setup

### Option 1: Using .env file (Recommended)

1. Fill in your credentials in the `.env` file:
   ```
   SENDER_EMAIL=your-email@gmail.com
   SENDER_APP_PASSWORD=your-16-character-app-password
   ```

2. Run the PowerShell setup script:
   ```powershell
   .\setup_env.ps1
   ```

   Or run the batch file:
   ```cmd
   setup_env.bat
   ```

### Option 2: Manual environment variables

Set your environment variables manually:
```powershell
$env:SENDER_EMAIL = "your-email@gmail.com"
$env:SENDER_APP_PASSWORD = "your-app-password"
```

### Gmail App Password Setup

Make sure you have a Gmail App Password (not your regular password):
- Go to Google Account settings
- Enable 2-factor authentication
- Generate an App Password for this script

## Usage

### Single Email Mode

Send to one recipient:
```powershell
python send_aps_inquiry.py --to recipient@university.de --university "Technical University of Munich"
```

### Bulk Email Mode (CSV)

Send to multiple recipients using a CSV file:
```powershell
python send_aps_inquiry.py --csv universities.csv
```

The CSV file must have two columns:
- `email`: Recipient's email address
- `university`: University name for that recipient

Example CSV format:
```csv
email,university
admissions@tum.de,Technical University of Munich
info@kit.edu,Karlsruhe Institute of Technology
studienberatung@rwth-aachen.de,RWTH Aachen University
```

### Optional Arguments

- `--delay`: Seconds to wait between emails in CSV mode (default: 2)
  ```powershell
  python send_aps_inquiry.py --csv universities.csv --delay 5
  ```

## Arguments

### Single Email Mode
- `--to`: Recipient's email address (required)
- `--university`: University name to insert in the email body (required)

### Bulk Email Mode
- `--csv`: Path to CSV file with email and university columns (required)
- `--delay`: Delay in seconds between emails (optional, default: 2)

## Examples

### Single Email
```powershell
python send_aps_inquiry.py --to admissions@tum.de --university "Technical University of Munich"
```

### Bulk Emails
```powershell
python send_aps_inquiry.py --csv universities.csv --delay 3
```

Both will send emails with the subject "Inquiry Regarding APS Certificate Requirement for M.Sc. Data Engineering and Analytics Application" and personalized bodies mentioning the respective universities.

## Features

- ✅ Send to single recipient or multiple recipients via CSV
- ✅ Automatic university name replacement in email body
- ✅ Configurable delay between emails to avoid rate limiting
- ✅ Progress tracking and success/failure reporting
- ✅ Environment variable support (.env file)
- ✅ Error handling and validation
