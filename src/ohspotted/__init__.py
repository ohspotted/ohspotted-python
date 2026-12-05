"""Official Python SDK for the OhSpotted API."""

from ._endpoints import ENDPOINTS
from ._version import __version__
from .client import (
    DEFAULT_BASE_URL,
    DEFAULT_CONCURRENCY,
    DEFAULT_RETRY_DELAY,
    DEFAULT_TIMEOUT,
    MAX_RETRIES,
    RETRY_BACKOFF_FACTOR,
    AsyncOhSpottedClient,
    OhSpottedClient,
)
from .errors import (
    OhSpottedAPIError,
    OhSpottedConfigurationError,
    OhSpottedError,
    OhSpottedResponseDecodingError,
    OhSpottedSerializationError,
    OhSpottedTransportError,
)
from .models import (
    APIResponse,
    BatchResult,
    BinaryResponse,
    EndpointDefinition,
    HTTPMethod,
    JsonResponse,
    RawResponse,
    RequestOptions,
)

__all__ = [
    "APIResponse",
    "AsyncOhSpottedClient",
    "BatchResult",
    "BinaryResponse",
    "DEFAULT_BASE_URL",
    "DEFAULT_CONCURRENCY",
    "DEFAULT_RETRY_DELAY",
    "DEFAULT_TIMEOUT",
    "MAX_RETRIES",
    "RETRY_BACKOFF_FACTOR",
    "ENDPOINTS",
    "EndpointDefinition",
    "HTTPMethod",
    "JsonResponse",
    "RawResponse",
    "RequestOptions",
    "OhSpottedAPIError",
    "OhSpottedClient",
    "OhSpottedConfigurationError",
    "OhSpottedError",
    "OhSpottedResponseDecodingError",
    "OhSpottedSerializationError",
    "OhSpottedTransportError",
    "__version__",
]
