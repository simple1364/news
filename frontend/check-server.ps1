# 检查前端服务器状态的脚本
Write-Host "=== 前端服务器状态检查 ===" -ForegroundColor Cyan
Write-Host ""

# 1. 检查 Node.js 是否安装
Write-Host "1. 检查 Node.js 安装状态..." -ForegroundColor Yellow
try {
    $nodeVersion = node --version 2>&1
    $npmVersion = npm --version 2>&1
    Write-Host "   ✓ Node.js 版本: $nodeVersion" -ForegroundColor Green
    Write-Host "   ✓ npm 版本: $npmVersion" -ForegroundColor Green
} catch {
    Write-Host "   ✗ Node.js 未安装或不在 PATH 中" -ForegroundColor Red
    Write-Host "   请访问 https://nodejs.org/ 下载安装 Node.js" -ForegroundColor Yellow
    exit 1
}

Write-Host ""

# 2. 检查依赖是否安装
Write-Host "2. 检查项目依赖..." -ForegroundColor Yellow
if (Test-Path "node_modules") {
    $moduleCount = (Get-ChildItem "node_modules" -Directory).Count
    Write-Host "   ✓ 依赖已安装 (共 $moduleCount 个包)" -ForegroundColor Green
} else {
    Write-Host "   ✗ 依赖未安装" -ForegroundColor Red
    Write-Host "   需要运行: npm install" -ForegroundColor Yellow
}

Write-Host ""

# 3. 检查端口 5173 是否被占用
Write-Host "3. 检查端口 5173 状态..." -ForegroundColor Yellow
$portCheck = netstat -ano | Select-String ":5173"
if ($portCheck) {
    Write-Host "   ✓ 端口 5173 已被占用" -ForegroundColor Green
    $portCheck | ForEach-Object {
        Write-Host "   $($_.Line)" -ForegroundColor Gray
    }
} else {
    Write-Host "   ✗ 端口 5173 未被占用 (服务器未运行)" -ForegroundColor Red
}

Write-Host ""

# 4. 检查 Node.js 进程
Write-Host "4. 检查 Node.js 进程..." -ForegroundColor Yellow
$nodeProcesses = Get-Process -Name node -ErrorAction SilentlyContinue
if ($nodeProcesses) {
    Write-Host "   ✓ 发现 $($nodeProcesses.Count) 个 Node.js 进程正在运行:" -ForegroundColor Green
    $nodeProcesses | ForEach-Object {
        Write-Host "   - PID: $($_.Id), 启动时间: $($_.StartTime)" -ForegroundColor Gray
    }
} else {
    Write-Host "   ✗ 没有 Node.js 进程在运行" -ForegroundColor Red
}

Write-Host ""

# 5. 尝试连接服务器
Write-Host "5. 测试服务器连接..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:5173" -TimeoutSec 2 -ErrorAction Stop
    Write-Host "   ✓ 服务器正在运行！" -ForegroundColor Green
    Write-Host "   ✓ HTTP 状态码: $($response.StatusCode)" -ForegroundColor Green
    Write-Host "   ✓ 可以访问: http://localhost:5173" -ForegroundColor Cyan
} catch {
    Write-Host "   ✗ 无法连接到服务器" -ForegroundColor Red
    Write-Host "   错误: $($_.Exception.Message)" -ForegroundColor Gray
}

Write-Host ""
Write-Host "=== 检查完成 ===" -ForegroundColor Cyan
Write-Host ""
Write-Host "如果服务器未运行，请执行以下命令启动:" -ForegroundColor Yellow
Write-Host "  npm install  (如果依赖未安装)" -ForegroundColor White
Write-Host "  npm run dev  (启动开发服务器)" -ForegroundColor White





