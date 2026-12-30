"""Deskline HubSpot SDK for Python.

Sync and async clients, zero runtime dependencies, Python 3.9 or
later. See the package README for examples.
"""

from .client import RESOURCES, DesklineHubspotClient, BoundHubspotConsumer, __version__
from .async_client import AsyncBoundHubspotConsumer, AsyncDesklineHubspotClient
from .errors import APIConnectionError, APIConnectionTimeoutError, DesklineError
from .webhooks import verify_webhook_signature

__all__ = [
    "RESOURCES",
    "AsyncBoundHubspotConsumer",
    "AsyncDesklineHubspotClient",
    "BoundHubspotConsumer",
    "DesklineHubspotClient",
    "APIConnectionError",
    "APIConnectionTimeoutError",
    "DesklineError",
    "__version__",
    "verify_webhook_signature",
]
