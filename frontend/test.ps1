# PowerShell version - more reliable
Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "       Environment Test Tool" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Test 1: Node.js
Write-Host "[Test 1] Checking Node.js..." -ForegroundColor Yellow
try {
    $nodeVersion = node --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "[SUCCESS] Node.js found" -ForegroundColor Green
        Write-Host "Version: $nodeVersion" -ForegroundColor White
    } else {
        Write-Host "[ERROR] Node.js not found or not working" -ForegroundColor Red
    }
} catch {
    Write-Host "[ERROR] Node.js is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Solution: Visit https://nodejs.org/ to install" -ForegroundColor Yellow
}

Write-Host ""

# Test 2: npm
Write-Host "[Test 2] Checking npm..." -ForegroundColor Yellow
try {
    $npmVersion = npm --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "[SUCCESS] npm found" -ForegroundColor Green
        Write-Host "Version: $npmVersion" -ForegroundColor White
    } else {
        Write-Host "[ERROR] npm not found or not working" -ForegroundColor Red
    }
} catch {
    Write-Host "[ERROR] npm is not installed or not in PATH" -ForegroundColor Red
}

Write-Host ""

# Test 3: Project directory
Write-Host "[Test 3] Checking project directory..." -ForegroundColor Yellow
$currentDir = Get-Location
Write-Host "Current directory: $currentDir" -ForegroundColor White

if (Test-Path "package.json") {
    Write-Host "[SUCCESS] package.json exists" -ForegroundColor Green
} else {
    Write-Host "[ERROR] package.json not found" -ForegroundColor Red
}

Write-Host ""

# Test 4: Dependencies
Write-Host "[Test 4] Checking dependencies..." -ForegroundColor Yellow
if (Test-Path "node_modules") {
    Write-Host "[SUCCESS] node_modules exists" -ForegroundColor Green
} else {
    Write-Host "[WARNING] node_modules not found" -ForegroundColor Yellow
    Write-Host "You need to run: npm install" -ForegroundColor White
}

Write-Host ""

# Test 5: Port 5173
Write-Host "[Test 5] Checking port 5173..." -ForegroundColor Yellow
$portCheck = netstat -ano | Select-String ":5173"
if ($portCheck) {
    Write-Host "[WARNING] Port 5173 is in use" -ForegroundColor Yellow
    Write-Host $portCheck -ForegroundColor Gray
} else {
    Write-Host "[SUCCESS] Port 5173 is available" -ForegroundColor Green
}

Write-Host ""

# Test 6: Node processes
Write-Host "[Test 6] Checking Node.js processes..." -ForegroundColor Yellow
$nodeProcesses = Get-Process -Name node -ErrorAction SilentlyContinue
if ($nodeProcesses) {
    Write-Host "[WARNING] Node.js process is running" -ForegroundColor Yellow
    $nodeProcesses | Format-Table Id, ProcessName, StartTime -AutoSize
} else {
    Write-Host "[INFO] No Node.js process is running" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "       Test Complete" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press any key to close..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")





