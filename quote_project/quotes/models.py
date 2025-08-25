from django.db import models
from django.core.exceptions import ValidationError

class Source(models.Model):
    name = models.CharField(max_length=100, unique=True)
    type = models.CharField(max_length=20, choices=[
        ('movie', 'Фильм'),
        ('book', 'Книга'),
        ('series', 'Сериал'),
        ('other', 'Другое')
    ])

    def __str__(self):
        return self.name


class Quote(models.Model):
    text = models.TextField(unique=True)
    source = models.ForeignKey(Source, on_delete=models.CASCADE, related_name='quotes')
    weight = models.PositiveIntegerField(default=1)
    views = models.PositiveIntegerField(default=0)
    likes = models.PositiveIntegerField(default=0)
    dislikes = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-likes']

    def __str__(self):
        return f'"{self.text[:50]}..." — {self.source.name}'

    def save(self, *args, **kwargs):
        if self.source.quotes.count() >= 3:
            raise ValidationError(f"У источника '{self.source.name}' уже 3 цитаты.")
        super().save(*args, **kwargs)