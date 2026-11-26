param()

$src       = "D:\FedrouteAi - Real_Working"
$backupDir = "D:\FedrouteAI_BACKUP"
$tempDir   = "D:\FedrouteAI_BACKUP\_temp_copy"
$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$zipPath   = "$backupDir\FedrouteAI_backup_$timestamp.zip"

Write-Host "=== FedRouteAI Backup ===" -ForegroundColor Cyan

New-Item -ItemType Directory -Force -Path $backupDir | Out-Null
New-Item -ItemType Directory -Force -Path $tempDir   | Out-Null

Write-Host "Copying files..." -ForegroundColor Yellow

robocopy $src $tempDir /E /XD node_modules .venv __pycache__ .git ".pytest_cache" "dist" /XF "*.pyc" "*.pyo" "*.pyd" /NFL /NDL /NJH /NJS /NC /NS | Out-Null

Write-Host "Creating ZIP..." -ForegroundColor Yellow

Compress-Archive -Path "$tempDir\*" -DestinationPath $zipPath -Force

Remove-Item -Recurse -Force $tempDir

$sizeMB = [math]::Round((Get-Item $zipPath).Length / 1MB, 2)

Write-Host "DONE!" -ForegroundColor Green
Write-Host "ZIP  : $zipPath" -ForegroundColor Green
Write-Host "Size : $sizeMB MB" -ForegroundColor Green
Write-Host "DO NOT TOUCH the backup folder: $backupDir" -ForegroundColor Red
