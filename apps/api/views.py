from rest_framework import viewsets, permissions
from apps.community.models import Post, Comment
from apps.users.models import User
from .serializers import PostSerializer, CommentSerializer, UserSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.AllowAny]
    
    def perform_create(self, serializer):
        # If user is authenticated, save with user
        if self.request.user.is_authenticated:
            serializer.save(user=self.request.user)
        else:
            # For testing, you can save with a default user
            # Get the first user or create one
            from apps.users.models import User
            default_user = User.objects.first()
            if default_user:
                serializer.save(user=default_user)
            else:
                # If no user exists, create a default one
                default_user = User.objects.create_user(
                    username='default',
                    password='default123',
                    email='default@hercircle.com'
                )
                serializer.save(user=default_user)

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.AllowAny]
    
    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(user=self.request.user)
        else:
            from apps.users.models import User
            default_user = User.objects.first()
            if default_user:
                serializer.save(user=default_user)