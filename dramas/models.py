

from django.db import models
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator
)

class Drama(models.Model):

    STATUS_CHOICES = [
        ('watching', 'Смотрю'),
        ('completed', 'Просмотрено'),
        ('postponed', 'Отложено'),
    ]

    title = models.CharField(max_length=255)
    genre = models.CharField(max_length=100)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='watching'
    )

    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(10)
        ]
    )

    poster = models.ImageField(
        upload_to='posters/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    last_watched_at = models.DateField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.title