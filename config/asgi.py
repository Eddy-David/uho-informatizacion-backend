"""
ASGI config for the SIGACU project.

Expone el callable ASGI (``application``) que monta tanto HTTP como WebSocket.
Para que las notificaciones en tiempo real funcionen se usa el router de
Channels (``ProtocolTypeRouter``): las peticiones HTTP van al handler de Django
y las conexiones WebSocket a ``apps.notifications.routing``. Si se usara solo
``get_asgi_application()`` el servidor respondería
"can only handle ASGI/HTTP connections, not websocket".

``NotificationConsumer`` valida el JWT recibido en ``?token=`` durante el
handshake, por lo que no hace falta un middleware de autenticación por sesión.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")

# ``get_asgi_application`` debe inicializarse antes de importar los consumers,
# porque estos importan modelos y necesitan el registro de apps ya listo.
django_asgi_app = get_asgi_application()

from channels.routing import ProtocolTypeRouter, URLRouter  # noqa: E402
from channels.security.websocket import AllowedHostsOriginValidator  # noqa: E402

from apps.notifications.routing import websocket_urlpatterns  # noqa: E402

application = ProtocolTypeRouter(
    {
        "http": django_asgi_app,
        "websocket": AllowedHostsOriginValidator(URLRouter(websocket_urlpatterns)),
    }
)
