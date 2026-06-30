from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import ReservationSerializer
from notifications.utils import send_notification


class ReservationAPIView(APIView):

    def post(self, request):

        serializer = ReservationSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        reservation = serializer.save()

        send_notification(
            hotel_id=reservation.hotel_id,
            event="reservation_created",
            data={
                "reservation_id": reservation.id,
                "guest_name": reservation.guest_name,
                "room_number": reservation.room_number,
            },
        )

        return Response(
            ReservationSerializer(reservation).data,
            status=status.HTTP_201_CREATED
        )