-- 创建数据库（如果不存在）
CREATE DATABASE IF NOT EXISTS anime_store CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- 使用数据库
USE anime_store;

-- 设置时区
SET time_zone = '+08:00';

-- 设置字符集
SET NAMES utf8mb4;
SET CHARACTER SET utf8mb4;

-- 注意：Django 会自动创建表结构，此文件主要用于创建数据库
-- 运行以下命令创建表：
-- python manage.py makemigrations
-- python manage.py migrate





