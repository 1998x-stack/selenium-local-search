#!/usr/bin/env python3
"""Test using webdriver manager to handle Chrome driver"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

def test_with_manager():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    
    try:
        # Use webdriver manager to get the correct ChromeDriver
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        print("Successfully created Chrome WebDriver with webdriver manager!")
        print("Navigating to https://example.com...")
        
        driver.get("https://example.com")
        
        title = driver.title
        print(f"Page title: {title}")
        
        # Test element search
        h1_elements = driver.find_elements(By.TAG_NAME, "h1")
        print(f"Found {len(h1_elements)} H1 elements")
        
        if h1_elements:
            for i, elem in enumerate(h1_elements):
                print(f"H1 {i+1}: {elem.text}")
        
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
    test_with_manager()