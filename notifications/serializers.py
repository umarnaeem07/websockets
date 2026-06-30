from rest_framework import serializers

from .models import Notification


class NotificationSerializer(serializers.ModelSerializer):

    class Meta:

        model = Notification

        fields = [
            "id",
            "hotel_id",
            "message",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
        ]