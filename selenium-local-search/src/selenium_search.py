#!/usr/bin/env python3
"""
Selenium 本地搜索工具
使用 Selenium WebDriver 进行本地网页搜索和数据提取
"""

import argparse
import json
import sys
import time
from typing import List, Dict, Optional
from datetime import datetime

# Import selector helper for LLM-friendly suggestions
try:
    from selector_helper import suggest_selectors_for_content, get_common_selector
except ImportError:
    # Define fallback functions if selector_helper is not available
    def suggest_selectors_for_content(content_type):
        return ["*"]  # Generic fallback
    
    def get_common_selector(category):
        return ["*"]  # Generic fallback

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.options import Options as ChromeOptions
    from selenium.webdriver.chrome.service import Service as ChromeService
    from selenium.webdriver.firefox.options import Options as FirefoxOptions
    from selenium.webdriver.firefox.service import Service as FirefoxService
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.common.exceptions import TimeoutException, NoSuchElementException
    from webdriver_manager.chrome import ChromeDriverManager
    from webdriver_manager.firefox import GeckoDriverManager
except ImportError:
    print("错误: 未安装 selenium 库");
    print("请运行: pip install selenium webdriver-manager --break-system-packages")
    sys.exit(1)


class LocalSearchTool:
    """本地搜索工具类"""
    
    def __init__(self, browser: str = "chrome", headless: bool = True, timeout: int = 10):
        """
        初始化搜索工具
        
        Args:
            browser: 浏览器类型 (chrome/firefox)
            headless: 是否使用 headless 模式
            timeout: 默认等待超时时间（秒）
        """
        self.browser_type = browser.lower()
        self.headless = headless
        self.timeout = timeout
        self.driver = None
        
    def _init_driver(self):
        """初始化 WebDriver"""
        try:
            if self.browser_type == "chrome":
                options = ChromeOptions()
                if self.headless:
                    options.add_argument("--headless=new")
                    options.add_argument("--no-sandbox")
                    options.add_argument("--disable-dev-shm-usage")
                options.add_argument("--disable-blink-features=AutomationControlled")
                options.add_argument("--window-size=1920,1080")
                # Use webdriver manager to handle ChromeDriver automatically
                service = ChromeService(ChromeDriverManager().install())
                self.driver = webdriver.Chrome(service=service, options=options)
                
            elif self.browser_type == "firefox":
                options = FirefoxOptions()
                if self.headless:
                    options.add_argument("--headless")
                options.set_preference("dom.webdriver.enabled", False)
                # Use webdriver manager for Firefox
                service = FirefoxService(GeckoDriverManager().install())
                self.driver = webdriver.Firefox(service=service, options=options)
                
            else:
                raise ValueError(f"不支持的浏览器类型: {self.browser_type}")
                
            print(f"✓ 成功初始化 {self.browser_type.upper()} WebDriver (Headless: {self.headless})")
            
        except Exception as e:
            print(f"✗ 初始化 WebDriver 失败: {e}")
            print(f"💡 提示: 尝试安装缺失的浏览器或检查网络连接")
            sys.exit(1)
    
    def search_url(self, url: str, selector: str, selector_type: str = "css") -> List[Dict]:
        """
        搜索指定 URL 中的元素
        
        Args:
            url: 目标 URL
            selector: 选择器
            selector_type: 选择器类型 (css/xpath/id/class/tag)
        
        Returns:
            提取的元素数据列表
        """
        if not self.driver:
            self._init_driver()
        
        results = []
        
        try:
            print(f"\n→ 访问: {url}")
            self.driver.get(url)
            
            # 等待页面加载
            time.sleep(2)
            
            # 选择器类型映射
            by_type = {
                "css": By.CSS_SELECTOR,
                "xpath": By.XPATH,
                "id": By.ID,
                "class": By.CLASS_NAME,
                "tag": By.TAG_NAME
            }
            
            if selector_type not in by_type:
                print(f"✗ 不支持的选择器类型: {selector_type}")
                return results
            
            # 等待元素出现
            try:
                WebDriverWait(self.driver, self.timeout).until(
                    EC.presence_of_element_located((by_type[selector_type], selector))
                )
            except TimeoutException:
                print(f"✗ 等待超时: 未找到匹配选择器的元素")
                return results
            
            # 查找所有匹配的元素
            elements = self.driver.find_elements(by_type[selector_type], selector)
            print(f"✓ 找到 {len(elements)} 个匹配元素")
            
            # 提取元素信息
            for idx, element in enumerate(elements, 1):
                try:
                    data = {
                        "index": idx,
                        "text": element.text.strip(),
                        "tag": element.tag_name,
                        "href": element.get_attribute("href"),
                        "src": element.get_attribute("src"),
                        "class": element.get_attribute("class"),
                        "id": element.get_attribute("id")
                    }
                    results.append(data)
                except Exception as e:
                    print(f"  警告: 提取第 {idx} 个元素时出错: {e}")
            
        except Exception as e:
            print(f"✗ 搜索过程出错: {e}")
            print(f"💡 提示: 检查 URL 是否有效，选择器是否正确，或尝试增加超时时间")
        
        return results
    
    def extract_page_info(self, url: str) -> Dict:
        """
        提取页面基本信息
        
        Args:
            url: 目标 URL
        
        Returns:
            页面信息字典
        """
        if not self.driver:
            self._init_driver()
        
        info = {}
        
        try:
            print(f"\n→ 访问: {url}")
            self.driver.get(url)
            time.sleep(2)
            
            info = {
                "url": self.driver.current_url,
                "title": self.driver.title,
                "page_source_length": len(self.driver.page_source),
                "timestamp": datetime.now().isoformat()
            }
            
            print(f"✓ 页面标题: {info['title']}")
            print(f"✓ 页面源码长度: {info['page_source_length']} 字符")
            
        except Exception as e:
            print(f"✗ 提取页面信息失败: {e}")
        
        return info
    
    def screenshot(self, url: str, output_path: str = "screenshot.png"):
        """
        截取网页截图
        
        Args:
            url: 目标 URL
            output_path: 截图保存路径
        """
        if not self.driver:
            self._init_driver()
        
        try:
            print(f"\n→ 访问: {url}")
            self.driver.get(url)
            time.sleep(2)
            
            self.driver.save_screenshot(output_path)
            print(f"✓ 截图已保存: {output_path}")
            
        except Exception as e:
            print(f"✗ 截图失败: {e}")
    
    def close(self):
        """关闭浏览器"""
        if self.driver:
            self.driver.quit()
            print("\n✓ WebDriver 已关闭")
    
    def suggest_selectors(self, content_description: str) -> List[str]:
         """
         根据内容描述建议合适的选择器
         
         Args:
             content_description: 内容描述
         
         Returns:
             推荐的选择器列表
         """
         print(f"💡 为 '{content_description}' 推荐的选择器:")
         suggested = suggest_selectors_for_content(content_description)
         for i, selector in enumerate(suggested, 1):
             print(f"  {i}. {selector}")
         return suggested


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="Selenium 本地搜索工具 - 使用 WebDriver 进行网页搜索和数据提取",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  # 提取页面信息
  %(prog)s --url https://example.com --mode info
  
  # 搜索元素（CSS 选择器）
  %(prog)s --url https://example.com --mode search --selector "div.article" --selector-type css
  
  # 搜索元素（XPath）
  %(prog)s --url https://example.com --mode search --selector "//h2[@class='title']" --selector-type xpath
  
   # 截取截图
   %(prog)s --url https://example.com --mode screenshot --output screenshot.png
   
   # 建议选择器
   %(prog)s --url https://example.com --mode suggest --selector "product prices"
   
   # 使用 Firefox 浏览器
   %(prog)s --url https://example.com --mode info --browser firefox
   
   # 非 Headless 模式（显示浏览器窗口）
   %(prog)s --url https://example.com --mode info --no-headless
        """
    )
    
    # 必需参数
    parser.add_argument(
        "--url",
        required=True,
        help="目标 URL"
    )
    
    parser.add_argument(
        "--mode",
        required=True,
        choices=["info", "search", "screenshot", "suggest"],
        help="操作模式: info(提取页面信息) | search(搜索元素) | screenshot(截图) | suggest(建议选择器)"
    )
    
    # 搜索和建议相关参数
    parser.add_argument(
        "--selector",
        help="元素选择器（search 模式必需）或内容描述（suggest 模式）"
    )
    
    parser.add_argument(
        "--selector-type",
        default="css",
        choices=["css", "xpath", "id", "class", "tag"],
        help="选择器类型 (默认: css)"
    )
    
    # 浏览器配置
    parser.add_argument(
        "--browser",
        default="chrome",
        choices=["chrome", "firefox"],
        help="浏览器类型 (默认: chrome)"
    )
    
    parser.add_argument(
        "--no-headless",
        action="store_true",
        help="禁用 headless 模式（显示浏览器窗口）"
    )
    
    parser.add_argument(
        "--timeout",
        type=int,
        default=10,
        help="等待超时时间（秒，默认: 10）"
    )
    
    # 输出相关参数
    parser.add_argument(
        "--output",
        help="输出文件路径（用于截图或 JSON 结果）"
    )
    
    parser.add_argument(
        "--json",
        action="store_true",
        help="以 JSON 格式输出结果"
    )
    
    args = parser.parse_args()
    
    # 验证参数
    if args.mode == "search" and not args.selector:
        parser.error("search 模式需要 --selector 参数")
    elif args.mode == "suggest" and not args.selector and args.url == "https://example.com":
        # Default case, will use a generic content description
        pass
    
    # 初始化工具
    tool = LocalSearchTool(
        browser=args.browser,
        headless=not args.no_headless,
        timeout=args.timeout
    )
    
    try:
        # 执行操作
        if args.mode == "info":
            result = tool.extract_page_info(args.url)
            
            if args.json:
                output = json.dumps(result, indent=2, ensure_ascii=False)
                if args.output:
                    with open(args.output, "w", encoding="utf-8") as f:
                        f.write(output)
                    print(f"\n✓ 结果已保存到: {args.output}")
                else:
                    print("\n" + output)
    
        elif args.mode == "search":
            results = tool.search_url(args.url, args.selector, args.selector_type)
            
            if args.json:
                output = json.dumps(results, indent=2, ensure_ascii=False)
                if args.output:
                    with open(args.output, "w", encoding="utf-8") as f:
                        f.write(output)
                    print(f"\n✓ 结果已保存到: {args.output}")
                else:
                    print("\n" + output)
            else:
                print("\n搜索结果:")
                for item in results:
                    print(f"\n  [{item['index']}] {item['tag']}")
                    if item['text']:
                        print(f"    文本: {item['text'][:100]}...")
                    if item['href']:
                        print(f"    链接: {item['href']}")
    
        elif args.mode == "screenshot":
            output_path = args.output or "screenshot.png"
            tool.screenshot(args.url, output_path)
    
        elif args.mode == "suggest":
            if not args.selector:
                # If no selector is provided, use the content description from URL or a default
                content_desc = args.url.split('/')[-1].replace('-', ' ').replace('_', ' ')
                if content_desc == '':
                    content_desc = "content"
                tool.suggest_selectors(content_desc)
            else:
                tool.suggest_selectors(args.selector)
    
    finally:
        tool.close()


if __name__ == "__main__":
    main()
