"""
自定义权限类
"""
from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    管理员或只读权限
    管理员可以创建、修改、删除
    其他用户只能读取
    """
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.is_admin()


class IsAdminOrOwner(permissions.BasePermission):
    """
    管理员或所有者权限
    管理员可以访问所有资源
    用户只能访问自己的资源
    """
    def has_object_permission(self, request, view, obj):
        if request.user.is_admin():
            return True
        
        # 检查对象是否有user属性
        if hasattr(obj, 'user'):
            return obj.user == request.user
        
        # 检查对象是否有author属性
        if hasattr(obj, 'author'):
            return obj.author == request.user
        
        return False


class IsAdminOrOperator(permissions.BasePermission):
    """
    管理员或运营人员权限
    只有管理员和运营人员可以访问
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated and (
            request.user.is_admin() or request.user.is_operator()
        )

