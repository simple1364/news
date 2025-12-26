"""
缓存工具函数
"""
from django.core.cache import cache
from functools import wraps
import hashlib
import json


def cache_key_generator(*args, **kwargs):
    """生成缓存键"""
    key_parts = []
    for arg in args:
        if hasattr(arg, 'pk'):
            key_parts.append(str(arg.pk))
        else:
            key_parts.append(str(arg))
    
    for k, v in sorted(kwargs.items()):
        if hasattr(v, 'pk'):
            key_parts.append(f"{k}:{v.pk}")
        else:
            key_parts.append(f"{k}:{v}")
    
    key_string = "_".join(key_parts)
    return hashlib.md5(key_string.encode()).hexdigest()


def cached_view(timeout=300, key_prefix=''):
    """
    视图缓存装饰器
    
    Args:
        timeout: 缓存超时时间（秒），默认5分钟
        key_prefix: 缓存键前缀
    """
    def decorator(func):
        @wraps(func)
        def wrapper(self, request, *args, **kwargs):
            # 生成缓存键
            cache_key = f"{key_prefix}_{func.__name__}_{cache_key_generator(request, *args, **kwargs)}"
            
            # 尝试从缓存获取
            cached_response = cache.get(cache_key)
            if cached_response is not None:
                return cached_response
            
            # 执行视图函数
            response = func(self, request, *args, **kwargs)
            
            # 缓存响应（仅缓存GET请求且状态码为200）
            if request.method == 'GET' and response.status_code == 200:
                cache.set(cache_key, response, timeout)
            
            return response
        return wrapper
    return decorator


def cache_query_result(key, timeout=300):
    """
    查询结果缓存装饰器
    
    Args:
        key: 缓存键（可以使用格式化字符串，如 'products_{category_id}'）
        timeout: 缓存超时时间（秒）
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 格式化缓存键
            cache_key = key.format(*args, **kwargs) if '{' in key else key
            
            # 尝试从缓存获取
            cached_result = cache.get(cache_key)
            if cached_result is not None:
                return cached_result
            
            # 执行查询函数
            result = func(*args, **kwargs)
            
            # 缓存结果
            cache.set(cache_key, result, timeout)
            
            return result
        return wrapper
    return decorator


def invalidate_cache_pattern(pattern):
    """
    根据模式清除缓存
    
    Args:
        pattern: 缓存键模式（支持通配符）
    """
    # 注意：这需要Redis支持keys命令，生产环境建议使用scan
    try:
        from django_redis import get_redis_connection
        redis_conn = get_redis_connection("default")
        keys = redis_conn.keys(pattern)
        if keys:
            redis_conn.delete(*keys)
    except Exception:
        pass  # 如果Redis不可用，忽略错误

