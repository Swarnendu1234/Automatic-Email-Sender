@echo off
echo Setting up environment variables for APS Inquiry Email Sender...

if not exist .env (
    echo Error: .env file not found!
    echo Please copy .env.example to .env and fill in your email credentials.
    pause
    exit /b 1
)

for /f "usebackq tokens=1,2 delims==" %%a in (".env") do (
    if not "%%a"=="" if not "%%a"=="# Environment variables for APS Inquiry Email Sender" if not "%%a"=="# Copy this file to .env and replace with your actual values" (
        set "%%a=%%b"
        echo Set %%a
    )
)

echo.
echo Environment variables have been set for this session.
echo You can now run: python send_aps_inquiry.py --to recipient@email.com --university "University Name"
echo.
pause
