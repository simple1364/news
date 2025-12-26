# 调试启动脚本 - 捕获所有输出
$ErrorActionPreference = "Continue"

Write-Host "=== 调试信息 ===" -ForegroundColor Cyan
Write-Host "当前目录: $(Get-Location)" -ForegroundColor Yellow
Write-Host ""

# 检查 Node.js
Write-Host "检查 Node.js..." -ForegroundColor Yellow
try {
    $nodePath = Get-Command node -ErrorAction Stop
    Write-Host "Node.js 路径: $($nodePath.Source)" -ForegroundColor Green
    $nodeVersion = & node --version 2>&1
    Write-Host "Node.js 版本: $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "错误: Node.js 未找到！" -ForegroundColor Red
    Write-Host "请安装 Node.js: https://nodejs.org/" -ForegroundColor Yellow
    Write-Host "错误详情: $_" -ForegroundColor Red
    Read-Host "按回车键退出"
    exit 1
}

Write-Host ""

# 检查 npm
Write-Host "检查 npm..." -ForegroundColor Yellow
try {
    $npmPath = Get-Command npm -ErrorAction Stop
    Write-Host "npm 路径: $($npmPath.Source)" -ForegroundColor Green
    $npmVersion = & npm --version 2>&1
    Write-Host "npm 版本: $npmVersion" -ForegroundColor Green
} catch {
    Write-Host "错误: npm 未找到！" -ForegroundColor Red
    Write-Host "错误详情: $_" -ForegroundColor Red
    Read-Host "按回车键退出"
    exit 1
}

Write-Host ""

# 检查依赖
Write-Host "检查项目依赖..." -ForegroundColor Yellow
if (Test-Path "node_modules") {
    Write-Host "依赖已存在" -ForegroundColor Green
} else {
    Write-Host "依赖不存在，开始安装..." -ForegroundColor Yellow
    Write-Host "这可能需要几分钟..." -ForegroundColor Yellow
    Write-Host ""
    
    & npm install 2>&1 | ForEach-Object {
        Write-Host $_ -ForegroundColor Gray
    }
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host ""
        Write-Host "依赖安装失败！退出码: $LASTEXITCODE" -ForegroundColor Red
        Read-Host "按回车键退出"
        exit 1
    }
    
    Write-Host ""
    Write-Host "依赖安装完成！" -ForegroundColor Green
}

Write-Host ""

# 启动服务器
Write-Host "启动开发服务器..." -ForegroundColor Yellow
Write-Host "服务器地址: http://localhost:5173" -ForegroundColor Cyan
Write-Host "按 Ctrl+C 停止服务器" -ForegroundColor Yellow
Write-Host ""

& npm run dev 2>&1 | ForEach-Object {
    Write-Host $_
}





