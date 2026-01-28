"""
MCP Client Utility
Handles communication with the MCP Server
"""

import requests
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class MCPClient:
    """Client for communicating with MCP Server"""
    
    def __init__(self, server_url: str):
        """
        Initialize MCP Client
        
        Args:
            server_url: Base URL of the MCP server
        """
        self.server_url = server_url.rstrip('/')
        self.timeout = 60  # 60 seconds timeout for AI responses
    
    def check_health(self) -> Dict[str, Any]:
        """
        Check if MCP server is healthy
        
        Returns:
            Dict with health status
        """
        try:
            response = requests.get(
                f"{self.server_url}/health",
                timeout=5
            )
            response.raise_for_status()
            return {
                "success": True,
                "data": response.json()
            }
        except Exception as e:
            logger.error(f"Health check failed: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def get_available_models(self) -> Dict[str, Any]:
        """
        Get list of available AI models
        
        Returns:
            Dict with available models
        """
        try:
            response = requests.get(
                f"{self.server_url}/models",
                timeout=5
            )
            response.raise_for_status()
            return {
                "success": True,
                "data": response.json()
            }
        except Exception as e:
            logger.error(f"Failed to get models: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def get_model_info(self, model_type: str) -> Dict[str, Any]:
        """
        Get information about a specific model
        
        Args:
            model_type: Type of model (openai, gemini, claude)
        
        Returns:
            Dict with model information
        """
        try:
            response = requests.get(
                f"{self.server_url}/models/{model_type}",
                timeout=5
            )
            response.raise_for_status()
            return {
                "success": True,
                "data": response.json()
            }
        except Exception as e:
            logger.error(f"Failed to get model info: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def send_query(
        self,
        model: str,
        query: str,
        context: Optional[str] = None,
        parameters: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Send a query to the MCP server
        
        Args:
            model: Model to use (openai, gemini, claude)
            query: User's query
            context: Optional context for the query
            parameters: Optional model parameters
        
        Returns:
            Dict with response data
        """
        try:
            payload = {
                "model": model,
                "query": query,
                "context": context,
                "parameters": parameters or {}
            }
            
            logger.info(f"Sending query to {model}")
            
            response = requests.post(
                f"{self.server_url}/query",
                json=payload,
                timeout=self.timeout
            )
            response.raise_for_status()
            
            return {
                "success": True,
                "data": response.json()
            }
        
        except requests.exceptions.Timeout:
            error_msg = "Request timed out. The AI model is taking too long to respond."
            logger.error(error_msg)
            return {
                "success": False,
                "error": error_msg
            }
        
        except requests.exceptions.RequestException as e:
            error_msg = f"Request failed: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "error": error_msg
            }
        
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "error": error_msg
            }
    
    def batch_query(
        self,
        query: str,
        context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Send query to all available models
        
        Args:
            query: User's query
            context: Optional context
        
        Returns:
            Dict with responses from all models
        """
        try:
            params = {
                "query": query
            }
            if context:
                params["context"] = context
            
            logger.info("Sending batch query to all models")
            
            response = requests.post(
                f"{self.server_url}/batch-query",
                params=params,
                timeout=self.timeout * 2  # Double timeout for batch queries
            )
            response.raise_for_status()
            
            return {
                "success": True,
                "data": response.json()
            }
        
        except Exception as e:
            error_msg = f"Batch query failed: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "error": error_msg
            }
