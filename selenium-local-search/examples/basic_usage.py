#!/usr/bin/env python3
"""
Basic Usage Examples
Simple examples demonstrating the core functionality of Selenium Local Search
"""

import subprocess
import json
import sys
import os

def run_example_commands():
    """Run basic examples of each mode"""
    
    # Change to the project root directory
    project_root = os.path.dirname(os.path.dirname(__file__))
    example_url = "https://httpbin.org/html"  # Simple test page
    
    print(".Selenium Local Search - Basic Usage Examples.")
    print("=" * 60)
    
    # Example 1: Info mode
    print("\n1. INFO MODE - Extract page information")
    print("-" * 40)
    cmd = [
        sys.executable,
        os.path.join(project_root, "src", "selenium_search.py"),
        "--url", example_url,
        "--mode", "info",
        "--json"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=project_root)
    if result.returncode == 0:
        print(result.stdout)
    else:
        print(f"Error: {result.stderr}")
    
    # Example 2: Search mode
    print("\n2. SEARCH MODE - Find specific elements")
    print("-" * 40)
    cmd = [
        sys.executable,
        os.path.join(project_root, "src", "selenium_search.py"),
        "--url", example_url,
        "--mode", "search",
        "--selector", "h1",
        "--json"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=project_root)
    if result.returncode == 0:
        print(result.stdout)
    else:
        print(f"Error: {result.stderr}")
    
    # Example 3: Suggest mode
    print("\n3. SUGGEST MODE - Get intelligent selector suggestions")
    print("-" * 40)
    cmd = [
        sys.executable,
        os.path.join(project_root, "src", "selenium_search.py"),
        "--url", example_url,
        "--mode", "suggest",
        "--selector", "headings"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=project_root)
    if result.returncode == 0:
        print(result.stdout)
    else:
        print(f"Error: {result.stderr}")
    
    # Example 4: Screenshot mode (create in temp location)
    print("\n4. SCREENSHOT MODE - Capture page visually")
    print("-" * 40)
    screenshot_file = os.path.join(project_root, "temp_screenshot.png")
    cmd = [
        sys.executable,
        os.path.join(project_root, "src", "selenium_search.py"),
        "--url", "https://example.com",  # Using example.com for screenshot
        "--mode", "screenshot",
        "--output", screenshot_file
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=project_root)
    if result.returncode == 0:
        print(result.stdout)
        print(f"Screenshot saved to: {screenshot_file}")
        # Clean up
        if os.path.exists(screenshot_file):
            os.remove(screenshot_file)
            print("(Temporary screenshot file cleaned up)")
    else:
        print(f"Error: {result.stderr}")

if __name__ == "__main__":
    run_example_commands()