from typing import Dict, Any
import httpx
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP
mcp = FastMCP("weather")

# Constants
NWS_API_BASE = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0"


async def get_weather(state: str) -> Dict[str, Any]:
    """
    Fetches active weather alerts from the National Weather Service API for the given US state.

    Args:
        state (str): Two-letter US state code (e.g., 'CA', 'NY', 'TX').

    Returns:
        Dict[str, Any]: A dictionary containing the active weather alerts GeoJSON data.
    """
    state_code = state.strip().upper()
    url = f"{NWS_API_BASE}/alerts/active/area/{state_code}"
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/geo+json",
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=headers, timeout=30.0)
        response.raise_for_status()
        return response.json()


def format_alert(feature: Dict[str, Any]) -> str:
    """
    Formats a weather alert feature into a readable string.

    Args:
        feature (Dict[str, Any]): A dictionary containing the weather alert feature.

    Returns:
        str: A formatted string representing the weather alert.
    """
    properties = feature.get("properties", {})
    event = properties.get("event", "Unknown Event")
    headline = properties.get("headline", "No headline provided.")
    description = properties.get("description", "No description provided.")
    instruction = properties.get("instruction", "No instructions provided.")

    return (
        f"Alert: {event}\n"
        f"Headline: {headline}\n"
        f"Description: {description}\n"
        f"Instructions: {instruction}"
    )


@mcp.tool("get_weather_forecast")
async def get_alert(state: str) -> str:
    """
    Fetches and formats active weather alerts for the given two-letter US state code.

    Args:
        state (str): Two-letter US state code (e.g., 'CA', 'NY', 'TX').
    """
    try:
        weather_data = await get_weather(state)
        alerts = weather_data.get("features", [])

        if not alerts:
            return f"No active weather alerts for {state.strip().upper()}."

        formatted_alerts = [format_alert(alert) for alert in alerts]
        return "\n\n---\n\n".join(formatted_alerts)

    except httpx.HTTPStatusError as e:
        return f"HTTP error occurred: {e.response.status_code} - {e.response.text}"
    except Exception as e:
        return f"An error occurred: {str(e)}"


if __name__ == "__main__":
    mcp.run(transport="stdio")
