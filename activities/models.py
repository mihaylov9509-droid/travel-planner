from django.db import models
from trips.models import Trip


class Activity(models.Model):
    CATEGORIES = (
        ('culture', 'Culture'),
        ('food', 'Food'),
        ('nature', 'Nature'),
        ('adventure', 'Adventure'),
    )

    name = models.CharField(max_length=50)

    category = models.CharField(
        max_length=20,
        choices=CATEGORIES,
    )

    duration_hours = models.PositiveIntegerField()

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
    )

    def __str__(self):
        return self.name


class TripActivity(models.Model):
    trip = models.ForeignKey(
        Trip,
        on_delete=models.CASCADE,
        related_name='trip_activities'
    )

    activity = models.ForeignKey(
        Activity,
        on_delete=models.CASCADE,
    )

    scheduled_date = models.DateField()

    class Meta:
        unique_together = ('trip', 'activity')