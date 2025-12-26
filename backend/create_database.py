"""
创建MySQL数据库脚本
"""
import MySQLdb

try:
    # 连接到MySQL服务器（不指定数据库）
    conn = MySQLdb.connect(
        host='localhost',
        user='root',
        passwd='123456',
        port=3306
    )
    cursor = conn.cursor()
    
    # 创建数据库
    cursor.execute('CREATE DATABASE IF NOT EXISTS anime_store CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci')
    conn.commit()
    
    print('数据库 anime_store 创建成功或已存在')
    
    cursor.close()
    conn.close()
    
except MySQLdb.Error as e:
    print(f'数据库创建失败: {e}')
    exit(1)

