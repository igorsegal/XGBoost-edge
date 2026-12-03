@echo off
net session >nul 2>&1
if errorlevel 1 ( echo Run this file as Administrator & pause & exit /b 1 )
if not exist C:\xgb\token.txt ( echo NO FILE C:\xgb\token.txt & pause & exit /b 1 )
copy /y "%~dp0start_scan.ps1" C:\xgb\start_scan.ps1 >nul
if errorlevel 1 ( echo COPY FAILED: start_scan.ps1 must be next to this file & pause & exit /b 1 )
powershell -NoProfile -ExecutionPolicy Bypass -File C:\xgb\start_scan.ps1 -NoDelay
if errorlevel 1 ( echo TEST RUN FAILED, task NOT created & pause & exit /b 1 )
schtasks /create /f /tn XGB_Scan /sc hourly /mo 4 /st 00:23 /ru SYSTEM /tr "powershell -NoProfile -ExecutionPolicy Bypass -File C:\xgb\start_scan.ps1"
if errorlevel 1 ( echo TASK NOT CREATED & pause & exit /b 1 )
echo INSTALLED
pause
