"""
自定义异常处理器
"""
import logging
from rest_framework.views import exception_handler
from rest_framework.response import Response
from django.db import DatabaseError
from django.core.exceptions import ValidationError as DjangoValidationError

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    自定义异常处理器
    
    返回格式：
    {
        "error": true,
        "message": "错误信息",
        "code": "错误代码",
        "details": {}  # 可选的详细信息
    }
    """
    # 调用DRF默认异常处理器
    response = exception_handler(exc, context)
    
    # 如果是DRF异常，使用自定义格式
    if response is not None:
        custom_response_data = {
            'error': True,
            'message': str(exc.detail) if hasattr(exc, 'detail') else str(exc),
            'code': getattr(exc, 'default_code', 'unknown_error'),
        }
        
        # 如果是验证错误，添加详细信息
        if hasattr(exc, 'detail') and isinstance(exc.detail, (dict, list)):
            custom_response_data['details'] = exc.detail
        
        response.data = custom_response_data
        
        # 记录错误日志
        logger.error(f"API Error: {exc.__class__.__name__} - {str(exc)}", exc_info=True)
    
    # 处理Django验证错误
    elif isinstance(exc, DjangoValidationError):
        response = Response(
            {
                'error': True,
                'message': '数据验证失败',
                'code': 'validation_error',
                'details': exc.message_dict if hasattr(exc, 'message_dict') else str(exc)
            },
            status=400
        )
        logger.error(f"Validation Error: {str(exc)}", exc_info=True)
    
    # 处理数据库错误
    elif isinstance(exc, DatabaseError):
        response = Response(
            {
                'error': True,
                'message': '数据库操作失败，请稍后重试',
                'code': 'database_error'
            },
            status=500
        )
        logger.error(f"Database Error: {str(exc)}", exc_info=True)
    
    # 处理其他未预期的异常
    else:
        response = Response(
            {
                'error': True,
                'message': '服务器内部错误',
                'code': 'internal_server_error'
            },
            status=500
        )
        logger.exception(f"Unhandled Exception: {exc.__class__.__name__}")
    
    return response

