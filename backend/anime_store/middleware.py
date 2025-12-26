"""
自定义中间件
"""
import time
import logging
from django.utils.deprecation import MiddlewareMixin
from django.core.cache import cache

logger = logging.getLogger(__name__)


class RequestLoggingMiddleware(MiddlewareMixin):
    """
    请求日志中间件
    记录每个请求的详细信息
    """
    def process_request(self, request):
        request.start_time = time.time()
        return None
    
    def process_response(self, request, response):
        if hasattr(request, 'start_time'):
            duration = time.time() - request.start_time
            logger.info(
                f"{request.method} {request.path} - "
                f"Status: {response.status_code} - "
                f"Duration: {duration:.3f}s - "
                f"User: {getattr(request.user, 'username', 'Anonymous')}"
            )
        return response


class RateLimitMiddleware(MiddlewareMixin):
    """
    简单的速率限制中间件
    基于IP地址限制请求频率
    """
    RATE_LIMIT = 100  # 每分钟最大请求数
    RATE_WINDOW = 60  # 时间窗口（秒）
    
    def process_request(self, request):
        # 跳过管理后台和静态文件
        if request.path.startswith('/admin/') or request.path.startswith('/static/'):
            return None
        
        # 获取客户端IP
        ip = self.get_client_ip(request)
        cache_key = f"rate_limit_{ip}"
        
        # 获取当前请求计数
        current_count = cache.get(cache_key, 0)
        
        if current_count >= self.RATE_LIMIT:
            from django.http import JsonResponse
            return JsonResponse(
                {'error': True, 'message': '请求过于频繁，请稍后再试', 'code': 'rate_limit_exceeded'},
                status=429
            )
        
        # 增加计数
        cache.set(cache_key, current_count + 1, self.RATE_WINDOW)
        
        return None
    
    def get_client_ip(self, request):
        """获取客户端IP地址"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

