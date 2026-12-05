"""Call the featured endpoint and print the JSON result."""

import json
import os

from ohspotted import OhSpottedClient

with OhSpottedClient(os.environ["OHSPOTTED_API_KEY"]) as client:
    response = client.add_target(url="https://www.linkedin.com/company/linkedin")
    print(json.dumps(response.data, indent=2))
