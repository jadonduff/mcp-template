# python server.py
##################################################
# Filename: server.py
# Author: Jadon Duff (jadonduff)
# Created: 8/17/2025
# Version: 1.0.0
##################################################
# Description: Template MCP server with static, function, dynamic pull, and dynamic push examples
# For usage with Agentic LLMs
##################################################


# Library Imports
from mcp.server.fastmcp import FastMCP
import requests
import os 

# Initialize Server
mcp = FastMCP("example-mcp")

# Static MCP tool that returns "Hello World", always allowed
@mcp.tool("hello_world")
def hello_world() -> str:
    """
    Return a hello-world message.

    :returns: The string "Hello, world!".
    :rtype: str
    """
    return "Hello, world!"


# Function MCP tool that exposes mathematical function to AI
@mcp.tool("calculate")
def calculate(operator: str, a: float, b: float) -> float:
    """
    Perform a basic arithmetic operation on two numbers.

    :param operator: The operator specifying the operation; one of "+", "-", "*", or "/".
    :type operator: str
    :param a: The first operand for the calculation.
    :type a: float
    :param b: The second operand for the calculation.
    :type b: float
    :returns: The result of applying the operator to the operands.
    :rtype: float
    :raises ValueError: If an unsupported operator is provided or division by zero occurs.
    """
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0.0:
            raise ValueError("Division by zero is not allowed.")
        return a / b
    else:
        raise ValueError(f"Unsupported operator '{operator}'. Use one of '+', '-', '*', '/'.")


# Dynamic pull tool that retrives live information from an API
@mcp.tool("get_forecast")
def get_forecast(lat: float, lon: float) -> str:
    """
    Use the weather.gov API to return the next forecast period 
    for a given latitude and longitude.

    :param lat: Latitude of the location (in decimal degrees).
    :type lat: float
    :param lon: Longitude of the location (in decimal degrees).
    :type lon: float
    :returns: A formatted string with the name of the first forecast period 
              and its detailed forecast, or an error message.
    :rtype: str
    :raises requests.RequestException: If an HTTP request fails.
    :raises KeyError: If the expected keys are not present in the API response.
    :raises Exception: For any other unexpected error during processing.
    """
    points_url = f"https://api.weather.gov/points/{lat},{lon}"
    try:
        resp = requests.get(points_url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        forecast_url = data["properties"]["forecast"]
        forecast_resp = requests.get(forecast_url, timeout=10)
        forecast_resp.raise_for_status()
        forecast_data = forecast_resp.json()
        first_period = forecast_data["properties"]["periods"][0]
        return f"{first_period['name']}: {first_period['detailedForecast']}"
    except Exception as e:
        return f"Error fetching forecast: {e}"


# Agentic push tool that creates a file in your local repository
@mcp.tool("create_file")
def create_file(os_type: str, content: str) -> str:
    """
    Create a new file with appropriate line endings based on the OS type.

    :param os_type: The operating system type ("Mac", "Windows", or "Linux", case-insensitive).
    :type os_type: str
    :param content: The text content to write into the file.
    :type content: str
    :returns: A message indicating success with filename and character count, or an error message.
    :rtype: str
    :raises OSError: If the file cannot be created or written to.
    :raises ValueError: If an unsupported OS type is provided.
    :raises Exception: For any other unexpected error during file creation.
    """
    os_map = {"mac": "mac", "windows": "windows", "linux": "linux"}
    key = os_type.strip().lower()
    if key not in os_map:
        raise ValueError(f"Unsupported OS type '{os_type}'. Please use 'Mac', 'Windows', or 'Linux'.")

    newline = "\r\n" if key == "windows" else "\n"
    fname = f"output_{key}.txt"

    try:
        with open(fname, "w", newline="") as f:
            f.write(content.replace("\r\n", "\n").replace("\n", newline))
        return f"File '{fname}' created successfully with {len(content)} characters."
    except OSError as e:
        raise
    except Exception as e:
        return f"Error creating file '{fname}': {e}"


if __name__ == "__main__":
    mcp.run()
