from unittest.mock import patch
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Post, Comment
from django.utils import timezone

class CommentTests(APITestCase):
    def setUp(self):
        # Создаем тестовый пост в БД
        self.post = Post.objects.create(
            ig_id="12345",
            caption="Test Post",
            timestamp=timezone.now()
        )
        self.url = f"/api/posts/{self.post.id}/comment/"

    @patch('api.services.instagram_client.requests.post')
    def test_create_comment_success(self, mock_post):
        """Тест успешного создания комментария."""
        # Имитируем успешный ответ от Instagram API
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = {"id": "ig_comment_999"}

        data = {"text": "Great post!"}
        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Comment.objects.count(), 1)
        self.assertEqual(Comment.objects.first().ig_id, "ig_comment_999")

    def test_create_comment_post_not_found_in_db(self):
        """Тест ошибки, если ID поста не существует в локальной БД."""
        url = "/api/posts/9999/comment/"
        response = self.client.post(url, {"text": "Hello"})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @patch('api.services.instagram_client.requests.post')
    def test_create_comment_ig_api_error(self, mock_post):
        """Тест ошибки, если Instagram API вернул ошибку (например, пост удален в IG)."""
        mock_post.return_value.status_code = 400
        mock_post.return_value.json.return_value = {"error": "Media not found"}

        response = self.client.post(self.url, {"text": "Hello"})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Comment.objects.count(), 0)
