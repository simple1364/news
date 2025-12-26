# 安装依赖并启动前端开发服务器
Set-Location $PSScriptRoot

Write-Host "检查 Node.js 和 npm..." -ForegroundColor Yellow
try {
    $nodeVersion = node --version
    $npmVersion = npm --version
    Write-Host "Node.js 版本: $nodeVersion" -ForegroundColor Green
    Write-Host "npm 版本: $npmVersion" -ForegroundColor Green
} catch {
    Write-Host "错误: 未找到 Node.js 或 npm，请先安装 Node.js" -ForegroundColor Red
    Write-Host "下载地址: https://nodejs.org/" -ForegroundColor Yellow
    exit 1
}

Write-Host "`n检查依赖..." -ForegroundColor Yellow
if (-not (Test-Path "node_modules")) {
    Write-Host "依赖未安装，正在安装依赖..." -ForegroundColor Yellow
    npm install
    if ($LASTEXITCODE -ne 0) {
        Write-Host "依赖安装失败！" -ForegroundColor Red
        exit 1
    }
    Write-Host "依赖安装完成！" -ForegroundColor Green
} else {
    Write-Host "依赖已安装" -ForegroundColor Green
}

Write-Host "`n正在启动前端开发服务器..." -ForegroundColor Yellow
Write-Host "服务器将在 http://localhost:5173 启动" -ForegroundColor Cyan
npm run dev





