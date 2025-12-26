"""
文件上传验证器
"""
from django.core.exceptions import ValidationError
from PIL import Image
import os


def validate_image_size(image):
    """验证图片大小（最大5MB）"""
    max_size = 5 * 1024 * 1024  # 5MB
    if image.size > max_size:
        raise ValidationError(f'图片大小不能超过 {max_size / 1024 / 1024}MB')


def validate_image_format(image):
    """验证图片格式"""
    allowed_formats = ['JPEG', 'PNG', 'GIF', 'WEBP']
    try:
        img = Image.open(image)
        if img.format not in allowed_formats:
            raise ValidationError(f'不支持的图片格式。支持的格式: {", ".join(allowed_formats)}')
    except Exception as e:
        raise ValidationError(f'无法读取图片: {str(e)}')


def validate_image_dimensions(image, max_width=2000, max_height=2000):
    """验证图片尺寸"""
    try:
        img = Image.open(image)
        width, height = img.size
        if width > max_width or height > max_height:
            raise ValidationError(f'图片尺寸不能超过 {max_width}x{max_height} 像素')
    except Exception as e:
        raise ValidationError(f'无法读取图片尺寸: {str(e)}')


def get_file_extension(filename):
    """获取文件扩展名"""
    return os.path.splitext(filename)[1].lower()


def validate_file_extension(filename, allowed_extensions):
    """验证文件扩展名"""
    ext = get_file_extension(filename)
    if ext not in allowed_extensions:
        raise ValidationError(f'不支持的文件格式。支持的格式: {", ".join(allowed_extensions)}')

