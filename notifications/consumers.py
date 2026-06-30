import json

from asgiref.sync import async_to_sync
from channels.generic.websocket import WebsocketConsumer


class NotificationConsumer(WebsocketConsumer):

    def connect(self):

        self.hotel_id = self.scope["url_route"]["kwargs"]["hotel_id"]

        self.group_name = f"hotel_{self.hotel_id}"

        print(self.hotel_id)
        print(self.group_name)

        async_to_sync(
            self.channel_layer.group_add
        )(
            self.group_name,
            self.channel_name
        )

        self.accept()

        print("Client Connected")

    def disconnect(self, close_code):

        async_to_sync(
            self.channel_layer.group_discard
        )(
            self.group_name,
            self.channel_name
        )

        print("Client Disconnected")

    def notification_message(self, event):

        self.send(
            text_data=json.dumps({
                "event": event["event"],
                "data": event["data"],
            })
        )