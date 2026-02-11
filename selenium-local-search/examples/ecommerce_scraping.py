#!/usr/bin/env python3
"""
Example: E-commerce Product Scraping
Demonstrates how to use the tool to extract product information from e-commerce sites
"""

import subprocess
import json
import sys
from pathlib import Path

def run_selenium_command(mode, url, **kwargs):
    """Run selenium search command and return output"""
    cmd = [
        sys.executable, 
        "src/selenium_search.py",
        "--url", url,
        "--mode", mode
    ]
    
    for key, value in kwargs.items():
        if isinstance(value, bool) and value:
            cmd.append(f"--{key.replace('_', '-')}")
        elif value:
            cmd.extend([f"--{key.replace('_', '-')}", str(value)])
    
    result = subprocess.run(cmd, capture_output=True, text=True, cwd="../..")
    if result.returncode == 0:
        return result.stdout
    else:
        print(f"Error: {result.stderr}")
        return None

def scrape_products(url):
    """Scrape product information from an e-commerce site"""
    print(f"Analyzing products from: {url}\n")
    
    # Step 1: Suggest selectors for product prices
    print("1. Getting selector suggestions for product prices...")
    suggestions_output = run_selenium_command("suggest", url, selector="product prices")
    print(suggestions_output)
    
    # Step 2: Extract product prices
    print("2. Extracting product prices...")
    prices_output = run_selenium_command("search", url, selector=".price, .cost, [class*='price'], [class*='cost']", json=True)
    if prices_output:
        try:
            prices_data = json.loads(prices_output.strip().split('\n', 3)[-1])  # Extract JSON part
            print(f"Found {len(prices_data)} price elements")
            for item in prices_data[:5]:  # Show first 5
                print(f"  - {item.get('text', 'N/A')}")
        except:
            print("Could not parse prices JSON")
    
    # Step 3: Extract product titles
    print("\n3. Extracting product titles...")
    titles_output = run_selenium_command("search", url, selector="h1, h2, h3, .title, .product-title, [class*='title']", json=True)
    if titles_output:
        try:
            titles_data = json.loads(titles_output.strip().split('\n', 3)[-1])  # Extract JSON part
            print(f"Found {len(titles_data)} title elements")
            for item in titles_data[:5]:  # Show first 5
                print(f"  - {item.get('text', 'N/A')}")
        except:
            print("Could not parse titles JSON")

def analyze_website(url):
    """Analyze a website's structure and content"""
    print(f"Analyzing website: {url}\n")
    
    # Get page info
    info_output = run_selenium_command("info", url, json=True)
    if info_output:
        try:
            info_data = json.loads(info_output.strip().split('\n', 3)[-1])  # Extract JSON part
            print("Website Information:")
            print(f"  Title: {info_data.get('title', 'N/A')}")
            print(f"  URL: {info_data.get('url', 'N/A')}")
            print(f"  Content Length: {info_data.get('page_source_length', 'N/A')} characters")
        except:
            print("Could not parse info JSON")

if __name__ == "__main__":
    print("Selenium Local Search - Examples")
    print("=" * 50)
    
    # Example with a test site
    test_url = "https://httpbin.org/html"  # Using a simple HTML test site
    
    # Analyze website
    analyze_website(test_url)
    
    print("\n" + "=" * 50)
    
    # Scrape products (example)
    scrape_products(test_url)