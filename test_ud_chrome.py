#!/usr/bin/env python3
"""Simple test script to check if Chrome works with undetected-chromedriver"""

import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import sys

def test_chrome():
    options = uc.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--remote-debugging-port=9222")
    
    try:
        print("Attempting to create Chrome WebDriver with undetected-chromedriver...")
        driver = uc.Chrome(options=options, version_main=144)  # Specify version 144
        
        print("Successfully created Chrome WebDriver!")
        print("Navigating to https://example.com...")
        
        driver.get("https://example.com")
        
        title = driver.title
        print(f"Page title: {title}")
        
        # Extract page info
        info = {
            "url": driver.current_url,
            "title": title,
            "page_source_length": len(driver.page_source)
        }
        print(f"Page info: {info}")
        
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