#!/usr/bin/env python3
"""Simple test script to check if Chrome works with Selenium"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import sys

def test_chrome():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    
    # Add the path to Chrome
    options.binary_location = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    
    try:
        print("Attempting to create Chrome WebDriver...")
        driver = webdriver.Chrome(options=options)
        
        print("Successfully created Chrome WebDriver!")
        print("Navigating to https://example.com...")
        
        driver.get("https://example.com")
        
        title = driver.title
        print(f"Page title: {title}")
        
        print("Test successful!")
        driver.quit()
        return True
        
    except Exception as e:
        print(f"Error occurred: {e}")
        try:
            driver.quit()
        except:
            pass
        return False

if __name__ == "__main__":
    test_chrome()