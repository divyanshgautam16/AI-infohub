"""
Configuration for AI InfoHub Client
"""

import os
from typing import Dict, Any

# MCP Server Configuration
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8000")

# Available Models
MODELS = {
    "openai": {
        "name": "OpenAI GPT",
        "description": "OpenAI's GPT models (GPT-3.5/GPT-4)",
        "icon": "🤖",
        "color": "#10a37f"
    },
    "gemini": {
        "name": "Google Gemini",
        "description": "Google's Gemini Pro models",
        "icon": "✨",
        "color": "#4285f4"
    },
    "claude": {
        "name": "Anthropic Claude",
        "description": "Anthropic's Claude models",
        "icon": "🧠",
        "color": "#d97757"
    }
}

# Model Parameters Defaults
DEFAULT_PARAMETERS = {
    "temperature": 0.7,
    "max_tokens": 1000
}

# UI Configuration
APP_TITLE = "AI InfoHub"
APP_ICON = "🚀"
PAGE_CONFIG = {
    "page_title": APP_TITLE,
    "page_icon": APP_ICON,
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Example Context Templates
CONTEXT_TEMPLATES = {
    "General": "Answer in a clear and concise manner.",
    "Educational": "Explain as if teaching a high school student.",
    "Technical": "Provide a technical explanation with code examples if relevant.",
    "Creative": "Be creative and engaging in your response.",
    "Business": "Provide a professional business perspective.",
    "Simple": "Explain in the simplest way possible, like I'm 5 years old."
}

# Example Queries
EXAMPLE_QUERIES = [
    "Explain quantum computing in simple terms",
    "Write a Python function to sort a list",
    "What are the benefits of meditation?",
    "How does blockchain technology work?",
    "Explain the theory of relativity"
]
