from django.db import models
from django.core.exceptions import ValidationError
from destinations.models import Destination


class Trip(models.Model):
    title = models.CharField(max_length=60)

    start_date = models.DateField()
    end_date = models.DateField()

    budget = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name='trips'
    )

    notes = models.TextField(
        blank=True,
        null=True,
    )

    def clean(self):
        if self.end_date and self.start_date:
            if self.end_date < self.start_date:
                raise ValidationError("End date cannot be before start date.")

    def __str__(self):
        return self.title