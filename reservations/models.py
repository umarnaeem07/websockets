from django.db import models


class Reservation(models.Model):

    hotel_id = models.IntegerField()

    guest_name = models.CharField(
        max_length=100
    )

    room_number = models.IntegerField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )