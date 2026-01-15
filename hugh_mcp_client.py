    #!/usr/bin/env python3
"""
Hugh Brien MCP Client

A Model Context Protocol (MCP) client that connects to the Hugh Brien MCP Server
and provides methods to retrieve information about Hugh Brien.
"""

import asyncio
import aiohttp
import json
import logging
from typing import Dict, List, Any, Optional
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class HughBrienMCPClient:
    """MCP Client for Hugh Brien information"""
    
    def __init__(self, server_url: str = "http://localhost:8002"):
        self.server_url = server_url
        self.session = None
        
    async def __aenter__(self):
        """Async context manager entry"""
        self.session = aiohttp.ClientSession()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.session:
            await self.session.close()
            
    async def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Dict[str, Any]:
        """Make HTTP request to MCP server"""
        if not self.session:
            self.session = aiohttp.ClientSession()
            
        url = f"{self.server_url}{endpoint}"
        
        try:
            if method.upper() == "GET":
                async with self.session.get(url) as response:
                    return await response.json()
            elif method.upper() == "POST":
                async with self.session.post(url, json=data) as response:
                    return await response.json()
        except aiohttp.ClientError as e:
            logger.error(f"Error making request to {url}: {e}")
            return {"error": str(e)}
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return {"error": str(e)}
            
    async def health_check(self) -> Dict[str, Any]:
        """Check server health"""
        return await self._make_request("GET", "/health")
        
    async def list_methods(self) -> Dict[str, Any]:
        """List available MCP methods"""
        return await self._make_request("GET", "/methods")
        
    async def get_hugh_info(self) -> Dict[str, Any]:
        """Get comprehensive information about Hugh Brien"""
        return await self._make_request("GET", "/info")
        
    async def get_bio(self) -> Dict[str, Any]:
        """Get Hugh Brien's biography"""
        return await self._make_request("GET", "/bio")
        
    async def get_expertise(self) -> Dict[str, Any]:
        """Get Hugh Brien's areas of expertise"""
        return await self._make_request("GET", "/expertise")
        
    async def get_companies(self) -> Dict[str, Any]:
        """Get list of companies Hugh has worked with"""
        return await self._make_request("GET", "/companies")
        
    async def get_contact(self) -> Dict[str, Any]:
        """Get Hugh Brien's contact information"""
        return await self._make_request("GET", "/contact")
        
    async def generate_bio_prompt(self, style: str = "professional", focus: str = "observability") -> Dict[str, Any]:
        """Generate a prompt for Hugh Brien's biography"""
        data = {
            "method": "generate_bio_prompt",
            "params": {
                "style": style,
                "focus": focus
            }
        }
        return await self._make_request("POST", "/call", data)
        
    async def call_method(self, method_name: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """Call a specific MCP method"""
        data = {
            "method": method_name,
            "params": params or {}
        }
        return await self._make_request("POST", "/call", data)


async def test_hugh_mcp_client():
    """Test the Hugh Brien MCP Client"""
    async with HughBrienMCPClient() as client:
        print("=== Hugh Brien MCP Client Test ===\n")
        
        # Health check
        print("1. Health Check:")
        health = await client.health_check()
        print(json.dumps(health, indent=2))
        print()
        
        # List methods
        print("2. Available Methods:")
        methods = await client.list_methods()
        print(json.dumps(methods, indent=2))
        print()
        
        # Get Hugh's info
        print("3. Hugh's Information:")
        info = await client.get_hugh_info()
        print(json.dumps(info, indent=2))
        print()
        
        # Get bio
        print("4. Hugh's Biography:")
        bio = await client.get_bio()
        print(json.dumps(bio, indent=2))
        print()
        
        # Get expertise
        print("5. Hugh's Expertise:")
        expertise = await client.get_expertise()
        print(json.dumps(expertise, indent=2))
        print()
        
        # Get companies
        print("6. Hugh's Companies:")
        companies = await client.get_companies()
        print(json.dumps(companies, indent=2))
        print()
        
        # Get contact
        print("7. Hugh's Contact Info:")
        contact = await client.get_contact()
        print(json.dumps(contact, indent=2))
        print()
        
        # Generate bio prompt
        print("8. Generate Bio Prompt:")
        prompt = await client.generate_bio_prompt("professional", "observability")
        print(json.dumps(prompt, indent=2))
        print()


if __name__ == "__main__":
    asyncio.run(test_hugh_mcp_client()) 