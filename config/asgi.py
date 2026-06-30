import os

from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter

import notifications.routing

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

application = ProtocolTypeRouter(

    {
        "http": get_asgi_application(),

        "websocket": URLRouter(
            notifications.routing.websocket_urlpatterns
        ),
    }

)