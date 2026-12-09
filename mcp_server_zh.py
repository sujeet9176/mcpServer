# 1. Import the tools we need
import os  # Lets us read secret keys from environment variables
import requests  # Used to call the Zeroheight API over the internet
from dotenv import load_dotenv  # Loads secrets from your .env file
from fastmcp import FastMCP  # Turns Python functions into MCP tools

# 2. Load variables from .env (e.g., ZEROHEIGHT_CLIENT_ID and ZEROHEIGHT_ACCESS_TOKEN)
load_dotenv()

# 3. Create our Zeroheight MCP Server
mcp = FastMCP("Zeroheight MCP Server")

# 4. Base URL for Zeroheight's Open API
BASE_URL = "https://zeroheight.com/open_api/v2"


def _get_headers() -> dict:
    """Build the authentication headers required by Zeroheight."""
    client_id = os.getenv("ZEROHEIGHT_CLIENT_ID")
    access_token = os.getenv("ZEROHEIGHT_ACCESS_TOKEN")

    if not client_id or not access_token:
        raise ValueError(
            "Missing ZEROHEIGHT_CLIENT_ID or ZEROHEIGHT_ACCESS_TOKEN in .env"
        )

    return {
        "X-API-CLIENT": client_id,
        "X-API-KEY": access_token,
        "Accept": "application/json",
    }


# 5. Tool 1: List all styleguides in your Zeroheight account
@mcp.tool()
def list_styleguides() -> dict:
    """
    List all Zeroheight styleguides you have access to.

    Returns:
        A dictionary containing the list of styleguides and their IDs.
    """
    url = f"{BASE_URL}/styleguides"
    response = requests.get(url, headers=_get_headers(), timeout=10)
    response.raise_for_status()
    return response.json()


# 6. Tool 2: Get pages inside a specific styleguide
@mcp.tool()
def get_styleguide_pages(styleguide_id: str) -> dict:
    """
    Get all pages belonging to a specific Zeroheight styleguide.

    Args:
        styleguide_id: The ID of the Zeroheight styleguide (from list_styleguides).

    Returns:
        A dictionary containing the pages in that styleguide.
    """
    url = f"{BASE_URL}/styleguides/{styleguide_id}/pages"
    response = requests.get(url, headers=_get_headers(), timeout=10)
    response.raise_for_status()
    return response.json()


# 7. Start the server when we run this file directly
if __name__ == "__main__":
    mcp.run()
