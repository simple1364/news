"""
自定义异常类
"""
from rest_framework.exceptions import APIException
from rest_framework import status


class BaseAPIException(APIException):
    """基础API异常类"""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = '发生了一个错误'
    default_code = 'error'


class ValidationError(BaseAPIException):
    """验证错误"""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = '数据验证失败'
    default_code = 'validation_error'


class NotFoundError(BaseAPIException):
    """资源未找到错误"""
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = '资源未找到'
    default_code = 'not_found'


class PermissionDeniedError(BaseAPIException):
    """权限不足错误"""
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = '权限不足'
    default_code = 'permission_denied'


class StockInsufficientError(BaseAPIException):
    """库存不足错误"""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = '库存不足'
    default_code = 'stock_insufficient'


class OrderStatusError(BaseAPIException):
    """订单状态错误"""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = '订单状态不允许此操作'
    default_code = 'order_status_error'

