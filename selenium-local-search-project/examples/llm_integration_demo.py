#!/usr/bin/env python3
"""
Example: LLM Integration Demo
Demonstrates how to integrate the tool with LLM workflows for intelligent web interaction
"""

import subprocess
import json
import sys
import os

def run_selenium_command(mode, url, **kwargs):
    """Execute selenium search command and return output"""
    project_root = os.path.join(os.path.dirname(__file__), "..")
    cmd = [
        sys.executable,
        os.path.join(project_root, "src", "selenium_search.py"),
        "--url", url,
        "--mode", mode
    ]
    
    for key, value in kwargs.items():
        if isinstance(value, bool) and value:
            cmd.append(f"--{key.replace('_', '-')}")
        elif value:
            cmd.extend([f"--{key.replace('_', '-')}", str(value)])
    
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=project_root)
    if result.returncode == 0:
        return result.stdout
    else:
        print(f"Command failed: {' '.join(cmd)}")
        print(f"Error: {result.stderr}")
        return None

class LLMWebBrowser:
    """Simulates an LLM-integrated web browsing experience"""
    
    def __init__(self):
        self.current_url = None
        self.page_context = {}
    
    def analyze_request(self, user_request):
        """Analyze user request and determine appropriate action"""
        request_lower = user_request.lower()
        
        if any(word in request_lower for word in ['describe', 'information', 'about', 'what is']):
            return 'analyze_page'
        elif any(word in request_lower for word in ['find', 'extract', 'get', 'show', 'list']):
            return 'extract_content'
        elif any(word in request_lower for word in ['screenshot', 'picture', 'image', 'look']):
            return 'take_screenshot'
        else:
            return 'analyze_page'
    
    def suggest_selectors_for_request(self, user_request, url):
        """Suggest selectors based on user request"""
        # Map request intent to content type
        if 'price' in user_request.lower():
            content_type = 'product prices'
        elif 'title' in user_request.lower() or 'heading' in user_request.lower():
            content_type = 'headings'
        elif 'link' in user_request.lower():
            content_type = 'links'
        elif 'image' in user_request.lower() or 'photo' in user_request.lower():
            content_type = 'images'
        elif 'button' in user_request.lower():
            content_type = 'buttons'
        elif 'product' in user_request.lower():
            content_type = 'products'
        elif 'navigation' in user_request.lower() or 'menu' in user_request.lower():
            content_type = 'navigation'
        else:
            content_type = 'content'
        
        print(f"Suggesting selectors for: {content_type}")
        output = run_selenium_command('suggest', url, selector=content_type)
        return output
    
    def execute_request(self, user_request, url):
        """Execute user request using appropriate selenium mode"""
        action = self.analyze_request(user_request)
        print(f"LLM Decision: {action} for request '{user_request}'\n")
        
        if action == 'analyze_page':
            # Get page information
            output = run_selenium_command('info', url, json=True)
            if output:
                try:
                    # Extract JSON from output (skip console messages)
                    lines = output.strip().split('\n')
                    json_part = '\n'.join(lines[lines.index('{'):lines.index('}')+1])
                    info_data = json.loads(json_part)
                    
                    print(f"Page Title: {info_data.get('title')}")
                    print(f"Content Length: {info_data.get('page_source_length')} characters")
                    print(f"URL: {info_data.get('url')}")
                    
                    return info_data
                except ValueError:
                    print("Could not parse page info")
        
        elif action == 'extract_content':
            # First suggest appropriate selectors
            suggestions = self.suggest_selectors_for_request(user_request, url)
            print("Using selectors to extract content...\n")
            
            # For demo, we'll use general selectors for common content types
            if 'price' in user_request.lower():
                selector = ".price, .cost, [class*='price'], [class*='cost'], span"
            elif 'title' in user_request.lower():
                selector = "h1, h2, h3, h4, h5, h6, .title, [class*='title'], .heading"
            elif 'link' in user_request.lower():
                selector = "a[href], a"
            else:
                selector = "*"
            
            output = run_selenium_command('search', url, selector=selector, json=True)
            if output:
                try:
                    # Extract JSON from output (skip console messages)
                    lines = output.strip().split('\n')
                    # Find the JSON object
                    json_start = -1
                    for i, line in enumerate(lines):
                        if line.strip().startswith('[') or line.strip().startswith('{'):
                            json_start = i
                            break
                    
                    if json_start != -1:
                        json_part = '\n'.join(lines[json_start:])
                        data = json.loads(json_part)
                        
                        print(f"Found {len(data)} elements:")
                        for item in data[:5]:  # Show first 5 items
                            text = item.get('text', '')[:100]  # Limit text display
                            tag = item.get('tag', '')
                            print(f"  - [{tag}] {text}...")
                        
                        return data
                except ValueError as e:
                    print(f"Could not parse search results: {e}")
        
        elif action == 'take_screenshot':
            output = run_selenium_command('screenshot', url, output="page_screenshot.png")
            print("Screenshot taken and saved as 'page_screenshot.png'")
            return {"screenshot": "page_screenshot.png"}
        
        return None

def demo():
    """Demonstrate LLM integration"""
    print("LLM Integration Demo")
    print("=" * 50)
    print("Simulating how an LLM might interact with the Selenium Local Search tool\n")
    
    browser = LLMWebBrowser()
    
    # Test URLs
    test_url = "https://httpbin.org/html"
    
    # Example requests that simulate LLM interactions
    requests = [
        f"Describe the page at {test_url}",
        f"Find all headings on {test_url}",
        f"Take a screenshot of {test_url}"
    ]
    
    for i, request in enumerate(requests, 1):
        print(f"\n--- Request {i}: {request} ---")
        result = browser.execute_request(request, test_url)
        print(f"Result processed: {'Success' if result else 'Failed'}\n")
    
    print("=" * 50)
    print("Demo completed! The LLM can intelligently decide which selenium mode to use based on user requests.")

if __name__ == "__main__":
    demo()