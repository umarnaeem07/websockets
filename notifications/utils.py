from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


def send_notification(
    hotel_id,
    event,
    data,
):

    channel_layer = get_channel_layer()

    group_name = f"hotel_{hotel_id}"

    async_to_sync(
    channel_layer.group_send
)(
    group_name,
    {
        "type": "notification_message",
        "event": event,
        "data": data,
    }
)

# debuging
