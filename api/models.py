from django.db import models

class Post(models.Model):
    ig_id = models.CharField(max_length=255, unique=True, verbose_name="Instagram ID")
    caption = models.TextField(blank=True, null=True, verbose_name="Текст поста")
    media_type = models.CharField(max_length=50, blank=True, null=True)
    media_url = models.URLField(max_length=1000, blank=True, null=True)
    permalink = models.URLField(max_length=1000, blank=True, null=True)
    timestamp = models.DateTimeField(verbose_name="Дата публикации в IG")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Post {self.ig_id}"

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    ig_id = models.CharField(max_length=255, unique=True, verbose_name="Instagram ID комментария")
    text = models.TextField(verbose_name="Текст комментария")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment {self.ig_id} on Post {self.post.ig_id}"
