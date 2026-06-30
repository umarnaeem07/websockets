from django.urls import path

from .views import ReservationAPIView

urlpatterns = [
    path(
        "reservations/",
        ReservationAPIView.as_view(),
    ),
]