# 项目部署指南

## 环境准备

### 1. Python环境
```bash
# 推荐使用虚拟环境
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 2. Node.js环境
确保已安装Node.js 16+和npm

## 数据库初始化

### MySQL配置

1. 创建数据库：
```sql
CREATE DATABASE anime_store CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. 修改 `backend/anime_store/settings.py` 中的数据库配置

3. 运行迁移：
```bash
cd backend
python manage.py makemigrations
python manage.py migrate
```

4. 创建管理员用户：
```bash
python manage.py createsuperuser
```

## Redis配置

1. 启动Redis服务（默认端口6379）

2. 验证Redis连接：
```bash
redis-cli ping
# 应返回 PONG
```

## 启动项目

### 后端启动
```bash
cd backend
pip install -r requirements.txt
python manage.py runserver
```

或使用启动脚本：
- Windows: `start.bat`
- Linux/Mac: `bash start.sh`

### 前端启动
```bash
cd frontend
npm install
npm run dev
```

或使用启动脚本：
- Windows: `start.bat`

## 访问地址

- 前端: http://localhost:5173
- 后端API: http://localhost:8000/api/
- 管理后台: http://localhost:8000/admin/

## 常见问题

### 1. MySQL连接失败
- 检查MySQL服务是否启动
- 确认数据库用户名和密码正确
- 确认数据库已创建

### 2. Redis连接失败
- 检查Redis服务是否启动
- 确认Redis配置端口正确

### 3. 前端代理错误
- 确认后端服务已启动
- 检查 `vite.config.js` 中的代理配置

### 4. 静态文件加载失败
- 运行 `python manage.py collectstatic`
- 检查 `MEDIA_ROOT` 和 `STATIC_ROOT` 配置






