#!/usr/bin/env python3
"""
Hugh Brien MCP Server

A Model Context Protocol (MCP) server that provides information about Hugh Brien,
including his professional background, expertise, and contact information.
"""

import asyncio
import json
import logging
import os
from datetime import datetime
from typing import Dict, List, Any, Optional
from aiohttp import web
import yaml

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class HughBrienMCPServer:
    """MCP Server for Hugh Brien information"""
    
    def __init__(self, host: str = "localhost", port: int = 8002):
        self.host = host
        self.port = port
        self.app = web.Application()
        self.setup_routes()
        
        # Hugh Brien's information
        self.hugh_info = {
            "name": "Hugh Brien",
            "email": "hugh@hughbrien.com",
            "linkedin": "https://www.linkedin.com/in/hughbrien/",
            "website": "https://hughbrien.com/",
            "expertise": "Observability",
            "companies": [
                "Wily Technology",
                "CA APM", 
                "AppDynamics",
                "Instana",
                "Komodor",
                "Gremlin",
                "Cisco",
                "Splunk",
                "Dynatrace"
            ],
            "current_role": "Observability Expert",
            "location": "San Francisco, CA",
            "bio": "Expert in all things Observability with extensive experience across multiple industry-leading companies."
        }
        
    def setup_routes(self):
        """Setup API routes"""
        self.app.router.add_get('/', self.health_check)
        self.app.router.add_get('/health', self.health_check)
        self.app.router.add_get('/methods', self.list_methods)
        self.app.router.add_post('/call', self.handle_call)
        self.app.router.add_get('/info', self.get_hugh_info)
        self.app.router.add_get('/bio', self.get_bio)
        self.app.router.add_get('/expertise', self.get_expertise)
        self.app.router.add_get('/companies', self.get_companies)
        self.app.router.add_get('/contact', self.get_contact)
        
    async def health_check(self, request):
        """Health check endpoint"""
        return web.json_response({
            "status": "healthy",
            "server": "Hugh Brien MCP Server",
            "timestamp": datetime.now().isoformat(),
            "version": "1.0.0"
        })
        
    async def list_methods(self, request):
        """List available MCP methods"""
        methods = [
            {
                "name": "get_hugh_info",
                "description": "Get comprehensive information about Hugh Brien",
                "parameters": {}
            },
            {
                "name": "get_bio", 
                "description": "Get Hugh Brien's biography",
                "parameters": {}
            },
            {
                "name": "get_expertise",
                "description": "Get Hugh Brien's areas of expertise",
                "parameters": {}
            },
            {
                "name": "get_companies",
                "description": "Get list of companies Hugh has worked with",
                "parameters": {}
            },
            {
                "name": "get_contact",
                "description": "Get Hugh Brien's contact information",
                "parameters": {}
            },
            {
                "name": "generate_bio_prompt",
                "description": "Generate a prompt for Hugh Brien's biography",
                "parameters": {
                    "style": "string (optional) - Style of biography (professional, casual, technical)",
                    "focus": "string (optional) - Focus area (observability, companies, expertise)"
                }
            }
        ]
        
        return web.json_response({
            "methods": methods,
            "server": "Hugh Brien MCP Server"
        })
        
    async def handle_call(self, request):
        """Handle MCP method calls"""
        try:
            data = await request.json()
            method = data.get('method')
            params = data.get('parameters', {})
            
            logger.info(f"Handling method call: {method}")
            
            if method == "get_hugh_info":
                result = await self.get_hugh_info_handler()
            elif method == "get_bio":
                result = await self.get_bio_handler()
            elif method == "get_expertise":
                result = await self.get_expertise_handler()
            elif method == "get_companies":
                result = await self.get_companies_handler()
            elif method == "get_contact":
                result = await self.get_contact_handler()
            elif method == "generate_bio_prompt":
                result = await self.generate_bio_prompt_handler(params)
            else:
                return web.json_response({
                    "error": f"Unknown method: {method}"
                }, status=400)
                
            return web.json_response({
                "result": result,
                "method": method,
                "timestamp": datetime.now().isoformat()
            })
            
        except Exception as e:
            logger.error(f"Error handling method call: {e}")
            return web.json_response({
                "error": f"Internal server error: {str(e)}"
            }, status=500)
            
    async def get_hugh_info_handler(self) -> Dict[str, Any]:
        """Get comprehensive information about Hugh Brien"""
        return {
            "name": self.hugh_info["name"],
            "email": self.hugh_info["email"],
            "linkedin": self.hugh_info["linkedin"],
            "website": self.hugh_info["website"],
            "expertise": self.hugh_info["expertise"],
            "companies": self.hugh_info["companies"],
            "current_role": self.hugh_info["current_role"],
            "location": self.hugh_info["location"],
            "bio": self.hugh_info["bio"],
            "summary": f"{self.hugh_info['name']} is an expert in {self.hugh_info['expertise']} with experience at {len(self.hugh_info['companies'])} leading companies including {', '.join(self.hugh_info['companies'][:3])}."
        }
        
    async def get_bio_handler(self) -> Dict[str, Any]:
        """Get Hugh Brien's biography"""
        return {
            "biography": self.hugh_info["bio"],
            "full_bio": f"{self.hugh_info['name']} is an expert in all things {self.hugh_info['expertise']}. He has worked with industry-leading companies including {', '.join(self.hugh_info['companies'])}. Currently based in {self.hugh_info['location']}, Hugh brings extensive experience in observability and application performance monitoring.",
            "professional_summary": f"Experienced {self.hugh_info['expertise']} professional with a track record of success across multiple industry-leading technology companies.",
            "key_achievements": [
                "Expert in Observability and APM",
                "Experience with 9+ leading technology companies",
                "Deep knowledge of application performance monitoring",
                "Industry veteran with proven track record"
            ]
        }
        
    async def get_expertise_handler(self) -> Dict[str, Any]:
        """Get Hugh Brien's areas of expertise"""
        return {
            "primary_expertise": self.hugh_info["expertise"],
            "expertise_areas": [
                "Observability",
                "Application Performance Monitoring (APM)",
                "Distributed Tracing",
                "Metrics and Monitoring",
                "Log Management",
                "Infrastructure Monitoring",
                "Cloud Observability",
                "Performance Optimization",
                "DevOps and SRE"
            ],
            "technologies": [
                "AppDynamics",
                "Dynatrace",
                "Splunk",
                "Instana",
                "Gremlin",
                "Komodor",
                "CA APM",
                "Wily Technology"
            ],
            "expertise_description": f"Hugh Brien is an expert in {self.hugh_info['expertise']}, with deep knowledge of application performance monitoring, distributed tracing, and cloud observability. His experience spans multiple industry-leading platforms and technologies."
        }
        
    async def get_companies_handler(self) -> Dict[str, Any]:
        """Get list of companies Hugh has worked with"""
        return {
            "companies": self.hugh_info["companies"],
            "company_count": len(self.hugh_info["companies"]),
            "notable_companies": [
                "AppDynamics",
                "Dynatrace", 
                "Splunk",
                "Cisco",
                "Instana"
            ],
            "company_summary": f"Hugh has worked with {len(self.hugh_info['companies'])} leading companies in the observability and APM space, including {', '.join(self.hugh_info['companies'][:3])} and others.",
            "industry_focus": "Observability and Application Performance Monitoring"
        }
        
    async def get_contact_handler(self) -> Dict[str, Any]:
        """Get Hugh Brien's contact information"""
        return {
            "email": self.hugh_info["email"],
            "linkedin": self.hugh_info["linkedin"],
            "website": self.hugh_info["website"],
            "location": self.hugh_info["location"],
            "contact_methods": [
                {
                    "type": "email",
                    "value": self.hugh_info["email"],
                    "description": "Primary email contact"
                },
                {
                    "type": "linkedin",
                    "value": self.hugh_info["linkedin"],
                    "description": "Professional LinkedIn profile"
                },
                {
                    "type": "website",
                    "value": self.hugh_info["website"],
                    "description": "Personal website"
                }
            ]
        }
        
    async def generate_bio_prompt_handler(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Generate a prompt for Hugh Brien's biography"""
        style = params.get('style', 'professional')
        focus = params.get('focus', 'observability')
        
        prompts = {
            "professional": f"Create a professional biography for Hugh Brien, an expert in {self.hugh_info['expertise']} with experience at companies including {', '.join(self.hugh_info['companies'][:3])}. Focus on his expertise in {focus}.",
            "casual": f"Write a friendly, casual bio about Hugh Brien, who knows everything about {self.hugh_info['expertise']} and has worked at places like {', '.join(self.hugh_info['companies'][:3])}. Keep it conversational and focus on {focus}.",
            "technical": f"Generate a technical biography for Hugh Brien, highlighting his deep expertise in {self.hugh_info['expertise']} and experience with {', '.join(self.hugh_info['companies'])}. Emphasize his technical knowledge in {focus}.",
            "executive": f"Create an executive-level biography for Hugh Brien, emphasizing his leadership in {self.hugh_info['expertise']} and his experience with industry-leading companies including {', '.join(self.hugh_info['companies'][:3])}. Focus on {focus}."
        }
        
        return {
            "prompt": prompts.get(style, prompts["professional"]),
            "style": style,
            "focus": focus,
            "context": {
                "name": self.hugh_info["name"],
                "expertise": self.hugh_info["expertise"],
                "companies": self.hugh_info["companies"],
                "email": self.hugh_info["email"]
            }
        }
        
    # Direct endpoint handlers for REST API
    async def get_hugh_info(self, request):
        """Direct endpoint for Hugh's information"""
        result = await self.get_hugh_info_handler()
        return web.json_response(result)
        
    async def get_bio(self, request):
        """Direct endpoint for Hugh's biography"""
        result = await self.get_bio_handler()
        return web.json_response(result)
        
    async def get_expertise(self, request):
        """Direct endpoint for Hugh's expertise"""
        result = await self.get_expertise_handler()
        return web.json_response(result)
        
    async def get_companies(self, request):
        """Direct endpoint for Hugh's companies"""
        result = await self.get_companies_handler()
        return web.json_response(result)
        
    async def get_contact(self, request):
        """Direct endpoint for Hugh's contact info"""
        result = await self.get_contact_handler()
        return web.json_response(result)
        
    async def start(self):
        """Start the MCP server"""
        runner = web.AppRunner(self.app)
        await runner.setup()
        site = web.TCPSite(runner, self.host, self.port)
        await site.start()
        
        logger.info(f"Hugh Brien MCP Server started at http://{self.host}:{self.port}")
        logger.info("Available endpoints:")
        logger.info("  GET  /health - Health check")
        logger.info("  GET  /methods - List available methods")
        logger.info("  POST /call - Handle MCP method calls")
        logger.info("  GET  /info - Get Hugh's information")
        logger.info("  GET  /bio - Get Hugh's biography")
        logger.info("  GET  /expertise - Get Hugh's expertise")
        logger.info("  GET  /companies - Get Hugh's companies")
        logger.info("  GET  /contact - Get Hugh's contact info")
        
        return runner


async def test_hugh_mcp_server():
    """Test the Hugh Brien MCP server"""
    server = HughBrienMCPServer()
    
    try:
        runner = await server.start()
        
        # Keep the server running
        try:
            await asyncio.Future()  # Run forever
        except KeyboardInterrupt:
            logger.info("Shutting down Hugh Brien MCP Server...")
        finally:
            await runner.cleanup()
            
    except Exception as e:
        logger.error(f"Error starting server: {e}")


if __name__ == "__main__":
    asyncio.run(test_hugh_mcp_server()) 