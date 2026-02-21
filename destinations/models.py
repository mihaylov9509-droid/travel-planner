from django.db import models
from django.core.validators import MinLengthValidator


class Destination(models.Model):
    SEASONS = (
        ('spring', 'Spring'),
        ('summer', 'Summer'),
        ('autumn', 'Autumn'),
        ('winter', 'Winter'),
    )

    name = models.CharField(
        max_length=50,
        validators=[MinLengthValidator(3)],
    )

    country = models.CharField(
        max_length=50,
    )

    description = models.TextField(
        blank=True,
        null=True,
    )

    best_season = models.CharField(
        max_length=10,
        choices=SEASONS,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        return f"{self.name}, {self.country}"