# from asgiref.sync import async_to_sync

# from channels.layers import get_channel_layer

# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status

# from .serializers import NotificationSerializer


# class SendNotificationAPIView(APIView):

#     def post(self, request):

#         serializer = NotificationSerializer(
#             data=request.data
#         )

#         serializer.is_valid(
#             raise_exception=True
#         )

#         message = serializer.validated_data["message"]

#         channel_layer = get_channel_layer()

#         async_to_sync(
#             channel_layer.group_send
#         )(
#             "notifications",
#             {
#                 "type": "notification_message",
#                 "message": message,
#             }
#         )

#         return Response(
#             {
#                 "message": "Notification Sent Successfully"
#             },
#             status=status.HTTP_200_OK
#         )
# 22222222222222222222222222222222222222222222222222222
# from asgiref.sync import async_to_sync
# from channels.layers import get_channel_layer
# from rest_framework import status
# from rest_framework.response import Response
# from rest_framework.views import APIView

# from .serializers import NotificationSerializer


# class NotificationAPIView(APIView):

#     def post(self, request):

#         serializer = NotificationSerializer(
#             data=request.data
#         )

#         if serializer.is_valid():

#             notification = serializer.save()

#             channel_layer = get_channel_layer()

#             async_to_sync(channel_layer.group_send)(
#                 f"hotel_{notification.hotel_id}",
#                 {
#                     "type": "notification_message",
#                     "message": notification.message,
#                 }
#             )

#             return Response(
#                 serializer.data,
#                 status=status.HTTP_201_CREATED
#             )

#         return Response(
#             serializer.errors,
#             status=status.HTTP_400_BAD_REQUEST
#         )

# 3333333333333333333333333333333333333333333333

from asgiref.sync import async_to_sync

from channels.layers import get_channel_layer

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import NotificationSerializer
from .utils import send_notification

class SendNotificationAPIView(APIView):

    def post(self, request):

        serializer = NotificationSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)


        hotel_id = serializer.validated_data["hotel_id"]
        message = serializer.validated_data["message"]

        send_notification(
                hotel_id=hotel_id,
                message=message,
            )
        return Response(
                {
                    "message": "Notification sent successfully."
                },
                status=status.HTTP_200_OK
            )
        return Response(
        serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )