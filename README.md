# 动漫周边管理系统

一个基于 Django + Vue 3 的全栈动漫周边电商管理系统，支持商品管理、订单处理、用户互动和数据统计分析等功能。

## 技术栈

### 后端
- **框架**: Django 4.2
- **语言**: Python 3.9
- **数据库**: MySQL 8.0
- **缓存**: Redis 6.2
- **API**: Django REST Framework

### 前端
- **框架**: Vue 3
- **UI库**: Element Plus
- **状态管理**: Pinia
- **路由**: Vue Router
- **构建工具**: Vite

## 功能模块

### 1. 管理员端
- ✅ 商品全生命周期管理（新增、编辑、分类、上下架）
- ✅ 库存预警（阈值设置、缺货提醒）
- ✅ 订单状态跟踪（待发货、已发货等）
- ✅ 用户权限管控

### 2. 用户端
- ✅ 注册登录
- ✅ 个人信息维护
- ✅ 商品浏览与收藏
- ✅ 订单查询与售后申请
- ✅ 动漫周边社区互动（发帖、评论）

### 3. 运营端
- ✅ 销售数据统计（销量、销售额趋势）
- ✅ 用户偏好分析（热门IP、商品类型关注度）
- ✅ 数据可视化

## 项目结构

```
.
├── backend/                 # Django后端
│   ├── anime_store/        # 项目配置
│   ├── users/              # 用户模块
│   ├── products/           # 商品模块
│   ├── orders/             # 订单模块
│   ├── community/          # 社区模块
│   ├── analytics/          # 数据分析模块
│   └── tests/              # 测试用例
├── frontend/               # Vue前端
│   ├── src/
│   │   ├── api/           # API接口
│   │   ├── components/    # 组件
│   │   ├── router/        # 路由配置
│   │   ├── stores/        # 状态管理
│   │   └── views/         # 页面视图
│   └── package.json
└── README.md
```

## 快速开始

### 环境要求
- Python 3.9+
- Node.js 16+
- MySQL 8.0
- Redis 6.2

### 后端设置

1. **安装依赖**
```bash
cd backend
pip install -r requirements.txt
```

2. **配置数据库**
   - 创建MySQL数据库：
   ```sql
   CREATE DATABASE anime_store CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

3. **配置settings.py**
   - 修改 `backend/anime_store/settings.py` 中的数据库配置：
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'anime_store',
           'USER': 'your_username',
           'PASSWORD': 'your_password',
           'HOST': 'localhost',
           'PORT': '3306',
       }
   }
   ```

4. **运行迁移**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **创建超级用户**
```bash
python manage.py createsuperuser
```

6. **启动开发服务器**
```bash
python manage.py runserver
```

### 前端设置

1. **安装依赖**
```bash
cd frontend
npm install
```

2. **启动开发服务器**
```bash
npm run dev
```

3. **构建生产版本**
```bash
npm run build
```

## API接口文档

### 用户认证
- `POST /api/auth/users/register/` - 用户注册
- `POST /api/auth/users/login/` - 用户登录
- `GET /api/auth/users/me/` - 获取当前用户信息

### 商品管理
- `GET /api/products/products/` - 商品列表
- `GET /api/products/products/{id}/` - 商品详情
- `POST /api/products/products/{id}/favorite/` - 收藏商品
- `GET /api/products/categories/` - 分类列表

### 订单管理
- `POST /api/orders/orders/` - 创建订单
- `GET /api/orders/orders/` - 订单列表
- `POST /api/orders/orders/{id}/pay/` - 支付订单
- `POST /api/orders/orders/{id}/ship/` - 发货（管理员）

### 社区功能
- `GET /api/community/posts/` - 帖子列表
- `POST /api/community/posts/` - 发布帖子
- `POST /api/community/posts/{id}/like/` - 点赞帖子

### 数据分析
- `GET /api/analytics/dashboard/` - 仪表盘数据
- `GET /api/analytics/sales/` - 销售统计
- `GET /api/analytics/preferences/` - 用户偏好分析

## 测试

运行测试用例：
```bash
cd backend
pytest
```

或使用Django测试：
```bash
python manage.py test
```

## 部署

### 生产环境配置

1. **修改settings.py**
   - 设置 `DEBUG = False`
   - 配置 `ALLOWED_HOSTS`
   - 使用环境变量管理敏感信息

2. **静态文件收集**
```bash
python manage.py collectstatic
```

3. **使用Gunicorn运行**
```bash
pip install gunicorn
gunicorn anime_store.wsgi:application
```

## 开发计划

- [ ] 购物车功能完善
- [ ] 支付接口集成
- [ ] 图片上传优化
- [ ] 性能优化（缓存策略）
- [ ] 单元测试覆盖率提升
- [ ] API文档自动生成（Swagger）

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交Issue或Pull Request。






