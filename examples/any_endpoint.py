"""Call any path with request() and handle API errors."""

from ohspotted import JsonResponse, OhSpottedAPIError, OhSpottedClient

with OhSpottedClient() as client:  # reads OHSPOTTED_API_KEY
    try:
        response = client.request("GET", "/account")
        if isinstance(response, JsonResponse):
            print(response.data)
    except OhSpottedAPIError as error:
        print(f"HTTP {error.status}: {error}")
