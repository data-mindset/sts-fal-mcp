"""
Configuration module for the Fal AI MCP server.

This module provides centralized configuration settings for the Fal AI MCP server,
including API endpoints, timeouts, and more.
"""

FAL_BASE_URL = "https://fal.ai/api"
FAL_QUEUE_URL = "https://queue.fal.run"
FAL_DIRECT_URL = "https://fal.run"
FAL_REST_URL = "https://rest.alpha.fal.ai"

DEFAULT_TIMEOUT = 30.0
AUTHENTICATED_TIMEOUT = 100.0

SERVER_NAME = "sp-fal-mcp"
SERVER_DESCRIPTION = "Access fal.ai models and generate content through MCP"
SERVER_VERSION = "0.1.0"
