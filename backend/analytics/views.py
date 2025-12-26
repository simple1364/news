from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Count, Sum, Q, F
from django.utils import timezone
from datetime import datetime, timedelta
from products.models import Product, Category
from orders.models import Order, OrderItem
from users.models import User
from community.models import Post


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def sales_statistics(request):
    """销售数据统计"""
    if not (request.user.is_admin() or request.user.is_operator()):
        return Response({'error': '权限不足'}, status=403)
    
    # 时间范围参数
    days = int(request.query_params.get('days', 30))
    end_date = timezone.now()
    start_date = end_date - timedelta(days=days)
    
    # 销售额趋势
    orders = Order.objects.filter(
        status__in=['paid', 'shipped', 'delivered'],
        created_at__gte=start_date
    ).values('created_at__date').annotate(
        total_sales=Sum('total_amount'),
        order_count=Count('id')
    ).order_by('created_at__date')
    
    sales_trend = [
        {
            'date': item['created_at__date'].strftime('%Y-%m-%d'),
            'sales': float(item['total_sales']),
            'order_count': item['order_count']
        }
        for item in orders
    ]
    
    # 总销售额和订单数
    total_stats = Order.objects.filter(
        status__in=['paid', 'shipped', 'delivered'],
        created_at__gte=start_date
    ).aggregate(
        total_sales=Sum('total_amount'),
        total_orders=Count('id')
    )
    
    # 商品销量排行
    top_products = OrderItem.objects.filter(
        order__status__in=['paid', 'shipped', 'delivered'],
        order__created_at__gte=start_date
    ).values(
        'product__name', 'product__anime_ip'
    ).annotate(
        total_quantity=Sum('quantity'),
        total_revenue=Sum('subtotal')
    ).order_by('-total_quantity')[:10]
    
    return Response({
        'period': {
            'start_date': start_date.strftime('%Y-%m-%d'),
            'end_date': end_date.strftime('%Y-%m-%d'),
            'days': days
        },
        'total_stats': {
            'total_sales': float(total_stats['total_sales'] or 0),
            'total_orders': total_stats['total_orders'] or 0
        },
        'sales_trend': sales_trend,
        'top_products': list(top_products)
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_preference_analysis(request):
    """用户偏好分析"""
    if not (request.user.is_admin() or request.user.is_operator()):
        return Response({'error': '权限不足'}, status=403)
    
    # 热门IP统计
    hot_ips = Product.objects.filter(
        status='active'
    ).values('anime_ip').annotate(
        product_count=Count('id'),
        total_views=Sum('view_count'),
        total_favorites=Count('favorited_by')
    ).filter(anime_ip__isnull=False, anime_ip__gt='').order_by('-total_views')[:10]
    
    # 商品类型关注度
    category_preference = Category.objects.annotate(
        product_count=Count('products'),
        total_views=Sum('products__view_count'),
        total_favorites=Count('products__favorited_by')
    ).order_by('-total_views')[:10]
    
    # 用户活跃度
    active_users = User.objects.annotate(
        order_count=Count('orders'),
        post_count=Count('posts'),
        favorite_count=Count('favorites')
    ).filter(
        Q(order_count__gt=0) | Q(post_count__gt=0) | Q(favorite_count__gt=0)
    ).order_by('-order_count')[:10]
    
    return Response({
        'hot_ips': list(hot_ips),
        'category_preference': [
            {
                'id': cat.id,
                'name': cat.name,
                'product_count': cat.product_count,
                'total_views': cat.total_views or 0,
                'total_favorites': cat.total_favorites
            }
            for cat in category_preference
        ],
        'active_users': [
            {
                'id': user.id,
                'username': user.username,
                'order_count': user.order_count,
                'post_count': user.post_count,
                'favorite_count': user.favorite_count
            }
            for user in active_users
        ]
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_summary(request):
    """仪表盘汇总数据"""
    if not (request.user.is_admin() or request.user.is_operator()):
        return Response({'error': '权限不足'}, status=403)
    
    # 今日数据
    today = timezone.now().date()
    today_orders = Order.objects.filter(created_at__date=today)
    today_sales = today_orders.filter(
        status__in=['paid', 'shipped', 'delivered']
    ).aggregate(total=Sum('total_amount'))
    
    # 总体数据
    total_users = User.objects.count()
    total_products = Product.objects.count()
    active_products = Product.objects.filter(status='active').count()
    low_stock_products = Product.objects.filter(stock__lte=F('stock_threshold')).count()
    
    # 订单统计
    order_stats = Order.objects.aggregate(
        total=Count('id'),
        pending=Count('id', filter=Q(status='pending')),
        paid=Count('id', filter=Q(status='paid')),
        shipped=Count('id', filter=Q(status='shipped')),
        delivered=Count('id', filter=Q(status='delivered'))
    )
    
    # 社区统计
    community_stats = {
        'total_posts': Post.objects.count(),
        'today_posts': Post.objects.filter(created_at__date=today).count()
    }
    
    return Response({
        'today': {
            'orders': today_orders.count(),
            'sales': float(today_sales['total'] or 0)
        },
        'products': {
            'total': total_products,
            'active': active_products,
            'low_stock': low_stock_products
        },
        'users': {
            'total': total_users
        },
        'orders': order_stats,
        'community': community_stats
    })






