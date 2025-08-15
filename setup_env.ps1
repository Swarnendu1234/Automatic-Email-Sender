# Load environment variables from .env file
if (Test-Path ".env") {
    Write-Host "Loading environment variables from .env file..." -ForegroundColor Green
    
    Get-Content ".env" | ForEach-Object {
        if ($_ -match '^([^=]+)=(.*)$') {
            $name = $matches[1].Trim()
            $value = $matches[2].Trim()
            
            # Skip comments and empty lines
            if (-not $name.StartsWith('#') -and $name -ne '') {
                [Environment]::SetEnvironmentVariable($name, $value, 'Process')
                Write-Host "Set $name" -ForegroundColor Yellow
            }
        }
    }
    
    Write-Host "`nEnvironment variables loaded successfully!" -ForegroundColor Green
    Write-Host "You can now run: python send_aps_inquiry.py --to recipient@email.com --university 'University Name'" -ForegroundColor Cyan
}
else {
    Write-Host "Error: .env file not found!" -ForegroundColor Red
    Write-Host "Please copy .env.example to .env and fill in your email credentials." -ForegroundColor Yellow
}
