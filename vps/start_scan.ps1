# Starts "Scrape & Judge" on GitHub. Run by Windows Task Scheduler every 4 hours.
param([switch]$NoDelay)
$ErrorActionPreference = 'Stop'
$dir = 'C:\xgb'
$log = Join-Path $dir 'log.txt'
function Say($t) { Add-Content -Path $log -Value ((Get-Date -Format 'yyyy-MM-dd HH:mm:ss') + '  ' + $t) }
try {
    if (-not $NoDelay) { Start-Sleep -Seconds (Get-Random -Minimum 0 -Maximum 1740) }
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    $token = (Get-Content -Path (Join-Path $dir 'token.txt') -Raw).Trim()
    $headers = @{ Authorization = "Bearer $token"; Accept = 'application/vnd.github+json'; 'User-Agent' = 'xgb-vps' }
    $url = 'https://api.github.com/repos/igorsegal/XGBoost-edge/actions/workflows/scrape-and-judge.yml/dispatches'
    Invoke-RestMethod -Method Post -Uri $url -Headers $headers -Body '{"ref":"main"}' -ContentType 'application/json' | Out-Null
    Say 'OK: run requested'
    Write-Host 'OK: run requested'
} catch {
    Say ('FAIL: ' + $_.Exception.Message)
    Write-Host ('FAIL: ' + $_.Exception.Message)
    exit 1
}
