#!/usr/bin/env python3
"""
Test script for Hugh Brien MCP Server and Client
"""

import asyncio
import subprocess
import time
import sys
import os

async def test_mcp_system():
    """Test the complete MCP system"""
    
    print("=== Testing Hugh Brien MCP System ===\n")
    
    # Start the server
    print("1. Starting MCP Server...")
    server_process = subprocess.Popen([
        sys.executable, "hugh_mcp_server.py"
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    # Wait for server to start
    print("2. Waiting for server to start...")
    time.sleep(3)
    
    # Test the client
    print("3. Testing MCP Client...")
    try:
        client_result = subprocess.run([
            sys.executable, "hugh_mcp_client.py"
        ], capture_output=True, text=True, timeout=10)
        
        print("Client Output:")
        print(client_result.stdout)
        
        if client_result.stderr:
            print("Client Errors:")
            print(client_result.stderr)
            
    except subprocess.TimeoutExpired:
        print("Client test timed out")
    except Exception as e:
        print(f"Error running client: {e}")
    
    # Stop the server
    print("4. Stopping MCP Server...")
    server_process.terminate()
    server_process.wait()
    
    print("\n=== Test Complete ===")

if __name__ == "__main__":
    asyncio.run(test_mcp_system()) 