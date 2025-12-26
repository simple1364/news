"""
批量创建项目文件的脚本
由于文件较多，这个脚本可以帮助快速创建所有必要的目录和文件结构
"""
import os

# 项目根目录
BASE_DIR = r"E:\Desktop\anime-store"

# 需要创建的目录结构
DIRS = [
    "backend/users/migrations",
    "backend/products/migrations", 
    "backend/orders/migrations",
    "backend/community/migrations",
    "frontend/src/api",
    "frontend/src/components",
    "frontend/src/router",
    "frontend/src/stores",
    "frontend/src/views/admin",
]

def create_dirs():
    """创建所有必要的目录"""
    for dir_path in DIRS:
        full_path = os.path.join(BASE_DIR, dir_path)
        os.makedirs(full_path, exist_ok=True)
        # 创建__init__.py文件（如果是Python包）
        if dir_path.startswith("backend/"):
            init_file = os.path.join(full_path, "__init__.py")
            if not os.path.exists(init_file):
                with open(init_file, 'w', encoding='utf-8') as f:
                    f.write("")
        print(f"创建目录: {full_path}")

if __name__ == "__main__":
    create_dirs()
    print("所有目录创建完成！")






