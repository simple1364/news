"""
非交互式创建Django超级用户
"""
import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'anime_store.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# 创建超级用户
username = 'admin'
email = 'admin@example.com'
password = 'admin123456'  # 可以修改为你想要的密码

if User.objects.filter(username=username).exists():
    print(f'用户 {username} 已存在，正在更新密码...')
    user = User.objects.get(username=username)
    user.set_password(password)
    user.is_staff = True
    user.is_superuser = True
    user.role = 'admin'
    user.save()
    print(f'✓ 用户 {username} 密码已更新')
else:
    User.objects.create_superuser(
        username=username,
        email=email,
        password=password,
        role='admin'
    )
    print(f'✓ 超级用户创建成功')
    print(f'  用户名: {username}')
    print(f'  密码: {password}')

