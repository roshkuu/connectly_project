from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import User, Post


@api_view(['GET'])
def list_users(request):
    users = User.objects.all()
    data = [
        {"id": u.id, "username": u.username, "email": u.email}
        for u in users
    ]
    return Response(data)


@api_view(['POST'])
def create_user(request):
    username = request.data.get("username")
    email = request.data.get("email")

    if not username or not email:
        return Response(
            {"error": "username and email are required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    if User.objects.filter(email=email).exists():
        return Response(
            {"error": "email already exists"},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = User.objects.create(username=username, email=email)
    return Response(
        {"id": user.id, "message": "User created successfully"},
        status=status.HTTP_201_CREATED
    )


@api_view(['GET'])
def list_posts(request):
    posts = Post.objects.all()
    data = [
        {
            "id": p.id,
            "content": p.content,
            "author": p.author.id,
            "created_at": p.created_at,
        }
        for p in posts
    ]
    return Response(data)


@api_view(['POST'])
def create_post(request):
    content = request.data.get("content")
    author_id = request.data.get("author")

    if not content or not author_id:
        return Response(
            {"error": "content and author are required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        author = User.objects.get(id=author_id)
    except User.DoesNotExist:
        return Response(
            {"error": "author not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    post = Post.objects.create(content=content, author=author)
    return Response(
        {"id": post.id, "message": "Post created successfully"},
        status=status.HTTP_201_CREATED
    )

