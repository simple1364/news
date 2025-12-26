# MySQL数据库配置说明

## 当前配置

- **数据库名**: anime_store
- **用户名**: root
- **密码**: 123456
- **主机**: localhost
- **端口**: 3306

## 配置文件

数据库配置信息保存在 `.env` 文件中，Django会自动读取。

## 启动步骤

### 1. 确保MySQL服务正在运行

### 2. 创建数据库（如果需要）
```bash
python create_database.py
```

### 3. 运行数据库迁移
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. 启动服务器
```bash
python manage.py runserver
```

或者使用启动脚本：
```bash
start.bat
```

## 访问地址

- **API根路径**: http://localhost:8000/api/
- **管理后台**: http://localhost:8000/admin/
- **Swagger API文档**: http://localhost:8000/swagger/
- **ReDoc API文档**: http://localhost:8000/redoc/

## 修改数据库配置

如果需要修改数据库配置，编辑 `.env` 文件：

```env
DB_NAME=anime_store
DB_USER=root
DB_PASSWORD=123456
DB_HOST=localhost
DB_PORT=3306
```

修改后重启Django服务器即可生效。

## 注意事项

1. 确保MySQL服务已启动
2. 确保数据库用户有创建数据库的权限
3. 如果修改了密码，记得更新 `.env` 文件
4. `.env` 文件包含敏感信息，不要提交到版本控制系统

