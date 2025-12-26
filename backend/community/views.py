from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from .models import Post, Comment, PostLike, CommentLike
from .serializers import PostSerializer, PostListSerializer, CommentSerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'like_count', 'view_count']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return PostListSerializer
        return PostSerializer
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    
    def retrieve(self, request, *args, **kwargs):
        """增加浏览量"""
        instance = self.get_object()
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        return super().retrieve(request, *args, **kwargs)
    
    @action(detail=True, methods=['post', 'delete'])
    def like(self, request, pk=None):
        """点赞/取消点赞"""
        post = self.get_object()
        user = request.user
        
        if request.method == 'POST':
            like, created = PostLike.objects.get_or_create(user=user, post=post)
            if created:
                post.like_count += 1
                post.save(update_fields=['like_count'])
                return Response({'message': '点赞成功'}, status=status.HTTP_201_CREATED)
            return Response({'message': '已点赞'}, status=status.HTTP_200_OK)
        else:
            deleted = PostLike.objects.filter(user=user, post=post).delete()[0]
            if deleted:
                post.like_count = max(0, post.like_count - 1)
                post.save(update_fields=['like_count'])
            return Response({'message': '取消点赞'}, status=status.HTTP_200_OK)


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['post', 'parent']
    
    def get_queryset(self):
        queryset = Comment.objects.all()
        post_id = self.request.query_params.get('post')
        if post_id:
            queryset = queryset.filter(post_id=post_id, parent=None)
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
        # 更新帖子评论数
        post = serializer.validated_data['post']
        post.comment_count = post.comments.count()
        post.save(update_fields=['comment_count'])
    
    @action(detail=True, methods=['post', 'delete'])
    def like(self, request, pk=None):
        """点赞/取消点赞评论"""
        comment = self.get_object()
        user = request.user
        
        if request.method == 'POST':
            like, created = CommentLike.objects.get_or_create(user=user, comment=comment)
            if created:
                comment.like_count += 1
                comment.save(update_fields=['like_count'])
                return Response({'message': '点赞成功'}, status=status.HTTP_201_CREATED)
            return Response({'message': '已点赞'}, status=status.HTTP_200_OK)
        else:
            deleted = CommentLike.objects.filter(user=user, comment=comment).delete()[0]
            if deleted:
                comment.like_count = max(0, comment.like_count - 1)
                comment.save(update_fields=['like_count'])
            return Response({'message': '取消点赞'}, status=status.HTTP_200_OK)






