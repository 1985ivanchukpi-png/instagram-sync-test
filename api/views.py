from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Post, Comment
from .serializers import PostSerializer, CommentSerializer
from .services.instagram_client import InstagramClient

@api_view(['POST'])
def sync_instagram(request):
    client = InstagramClient()
    media_data = client.get_user_media()
    synced_count = 0
    for item in media_data:
        post, created = Post.objects.update_or_create(
            ig_id=item['id'],
            defaults={
                'caption': item.get('caption'),
                'media_type': item.get('media_type'),
                'media_url': item.get('media_url'),
                'permalink': item.get('permalink'),
                'timestamp': item.get('timestamp'),
            }
        )
        synced_count += 1
    return Response({"status": "success", "synced": synced_count}, status=status.HTTP_200_OK)

class PostViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Post.objects.all().order_by('-timestamp')
    serializer_class = PostSerializer

@api_view(['POST'])
def create_comment(request, pk):
    try:
        post = Post.objects.get(pk=pk)
    except Post.DoesNotExist:
        return Response({"error": "Post not found"}, status=status.HTTP_404_NOT_FOUND)
    
    text = request.data.get('text')
    if not text:
        return Response({"error": "Text is required"}, status=status.HTTP_400_BAD_REQUEST)
    
    client = InstagramClient()
    resp = client.post_comment(post.ig_id, text)
    
    if resp.status_code == 200:
        c_data = resp.json()
        comment = Comment.objects.create(
            post=post,
            ig_id=c_data.get('id', 'temp'),
            text=text
        )
        return Response(CommentSerializer(comment).data, status=status.HTTP_201_CREATED)
    return Response({"error": "IG API Error"}, status=resp.status_code)
