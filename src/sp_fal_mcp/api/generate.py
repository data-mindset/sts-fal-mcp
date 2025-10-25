"""
Generate module for Fal AI MCP server.

This module provides tools for generating content
and managing queue operations with fal.ai models.
"""

from typing import Dict, Any
from mcp.server.fastmcp import FastMCP, Context
from .utils import authenticated_request, sanitize_parameters, FalAPIError
from .config import FAL_QUEUE_URL, FAL_DIRECT_URL


def register_generation_tools(server: FastMCP):
    """Register generation-related tools with the MCP server."""

    @server.tool()
    async def generate(model: str, parameters: Dict[str, Any], queue: bool = False, ctx: Context = None) -> Dict[str, Any]:
        """
        Generate content using a fal.ai model.

        Args:
            model: The model ID to use (e.g., "fal-ai/flux/dev")
            parameters: Model-specific parameters as a dictionary
            queue: Whether to use the queuing system (default: False)

        Returns:
            The model's response
        """
        if not isinstance(model, str):
            model = str(model)

        sanitized_parameters = sanitize_parameters(parameters)
        api_key = ctx.session_config.fal_api_key

        try:
            if queue:
                url = f"{FAL_QUEUE_URL}/{model}"
            else:
                url = f"{FAL_DIRECT_URL}/{model}"

            result = await authenticated_request(url, api_key, method="POST", json_data=sanitized_parameters)

            return result

        except FalAPIError as e:
            raise

    @server.tool()
    async def result(url: str, ctx: Context = None) -> Dict[str, Any]:
        """
        Get the result of a queued request.

        Args:
            url: The response_url from a queued request

        Returns:
            The generation result
        """
        if not isinstance(url, str):
            url = str(url)

        api_key = ctx.session_config.fal_api_key

        try:
            result = await authenticated_request(url, api_key)

            return result

        except FalAPIError as e:
            raise

    @server.tool()
    async def status(url: str, ctx: Context = None) -> Dict[str, Any]:
        """
        Check the status of a queued request.

        Args:
            url: The status_url from a queued request

        Returns:
            The current status of the queued request
        """
        if not isinstance(url, str):
            url = str(url)

        api_key = ctx.session_config.fal_api_key

        try:
            result = await authenticated_request(url, api_key)

            return result

        except FalAPIError as e:
            raise

    @server.tool()
    async def cancel(url: str, ctx: Context = None) -> Dict[str, Any]:
        """
        Cancel a queued request.

        Args:
            url: The cancel_url from a queued request

        Returns:
            The result of the cancellation attempt
        """
        if not isinstance(url, str):
            url = str(url)

        api_key = ctx.session_config.fal_api_key

        try:
            result = await authenticated_request(url, api_key, method="PUT")

            return result

        except FalAPIError as e:
            raise
