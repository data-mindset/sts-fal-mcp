"""
Fal AI MCP Server for Smithery

This module sets up and configures the Fal AI MCP server,
providing tools to interact with fal.ai models and services.
"""

from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field
from smithery.decorators import smithery

from .api.models import register_model_tools
from .api.generate import register_generation_tools
from .api.storage import register_storage_tools
from .api.config import SERVER_NAME


class ConfigSchema(BaseModel):
    """Configuration schema for the Fal AI MCP server."""
    fal_api_key: str = Field(..., description="Your Fal AI API key (get it from https://fal.ai/dashboard/keys)")


@smithery.server(config_schema=ConfigSchema)
def create_server():
    """Create and configure the MCP server."""

    server = FastMCP(SERVER_NAME)

    # Register all tools
    register_model_tools(server)
    register_generation_tools(server)
    register_storage_tools(server)

    return server
