from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="FEYZ STARBOY")
    title = models.CharField("Заговолок поста моего", max_length=215)
    content = models.TextField("описание")
    created_at = models.DateTimeField(auto_now_add=True , verbose_name = "дата и время публикации")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "публикация"
        verbose_name_plural = "публткации"
        ordering = ['-created_at']
