# from django.urls import path

# from .consumers import NotificationConsumer

# websocket_urlpatterns = [

#     path(
#         "ws/notifications/",
#         NotificationConsumer.as_asgi(),
#     ),

# ]

from django.urls import path

from .consumers import NotificationConsumer

websocket_urlpatterns = [

    path(
        "ws/notifications/<int:hotel_id>/",
        NotificationConsumer.as_asgi(),
    ),

]