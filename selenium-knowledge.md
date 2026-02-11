---
name: selenium-local-search
description: 使用 Python Selenium 进行本地网页搜索、数据提取和自动化。支持多种浏览器、Headless 模式、元素定位和页面截图等功能。
---

# Selenium 本地搜索 Skill

这个 skill 提供了使用 Python Selenium 进行本地网页搜索和自动化的能力。它包含一个功能强大的命令行工具，支持元素搜索、数据提取、页面截图等操作。

## 功能特性

### 核心功能
- **多浏览器支持**: Chrome 和 Firefox
- **Headless 模式**: 支持无界面后台运行
- **多种选择器**: CSS、XPath、ID、Class、Tag Name
- **智能等待**: 内置显式等待机制
- **数据提取**: 自动提取元素文本、属性、链接等
- **页面截图**: 保存完整页面截图
- **JSON 输出**: 支持结构化数据输出

### 使用场景
1. 网页自动化测试
2. 动态内容抓取
3. 页面元素分析
4. 批量数据提取
5. 网站功能验证

## 快速开始

### 安装依赖

首先确保安装了 Selenium:
```bash
pip install selenium --break-system-packages
```

### 基本用法

#### 1. 提取页面信息
```bash
python scripts/selenium_search.py --url https://example.com --mode info
```

#### 2. 搜索页面元素（CSS 选择器）
```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "div.article" \
  --selector-type css
```

#### 3. 使用 XPath 搜索
```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "//h2[@class='title']" \
  --selector-type xpath
```

#### 4. 截取页面截图
```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode screenshot \
  --output screenshot.png
```

## 命令行参数详解

### 必需参数
- `--url`: 目标网页 URL
- `--mode`: 操作模式 (info/search/screenshot)

### 搜索相关参数
- `--selector`: 元素选择器
- `--selector-type`: 选择器类型 (css/xpath/id/class/tag)

### 浏览器配置
- `--browser`: 浏览器类型 (chrome/firefox)
- `--no-headless`: 禁用 headless 模式
- `--timeout`: 等待超时时间（秒）

### 输出选项
- `--output`: 输出文件路径
- `--json`: JSON 格式输出

## Claude 集成指南

当用户请求进行网页搜索或数据提取时，Claude 应该：

1. **分析用户需求**: 确定需要提取什么信息
2. **选择合适的模式**: info/search/screenshot
3. **构建选择器**: 根据页面结构选择最适合的选择器
4. **执行搜索**: 调用 selenium_search.py 脚本
5. **处理结果**: 解析输出并展示给用户

---

# Selenium Python 完整指南

## 什么是 Selenium?

Selenium 是一个用于 Web 浏览器自动化的开源框架。它允许开发者通过编程方式控制浏览器，执行点击、填写表单、提取数据等操作。

## 核心组件

### 1. Selenium WebDriver
WebDriver 是驱动浏览器自动化的核心组件，它像遥控器一样工作，允许脚本打开页面、点击按钮、填写表单和检查结果。

### 2. 支持的浏览器
- Chrome (ChromeDriver)
- Firefox (GeckoDriver)
- Edge (EdgeDriver)
- Safari (SafariDriver)

### 3. Python 绑定
Python 绑定充当 Selenium 核心功能和 Python 之间的桥梁，使测试脚本能够使用清晰易读的 Python 语法编写强大的浏览器自动化脚本。

## 安装配置

### 安装 Selenium
```bash
pip install selenium --break-system-packages
```

### 驱动管理
从 Selenium 4.6 版本开始，不再需要单独下载浏览器驱动，Selenium WebDriver 使用服务对象（Selenium Manager）来渲染浏览器窗口。

## 核心功能

### 1. 元素定位
Selenium 提供多种元素定位方式：
- ID: `driver.find_element(By.ID, "element_id")`
- Name: `driver.find_element(By.NAME, "element_name")`
- XPath: `driver.find_element(By.XPATH, "//div[@class='example']")`
- CSS Selector: `driver.find_element(By.CSS_SELECTOR, ".class-name")`
- Class Name: `driver.find_element(By.CLASS_NAME, "class-name")`
- Link Text: `driver.find_element(By.LINK_TEXT, "链接文本")`

### 2. 页面交互
- 导航: `driver.get(url)`
- 点击: `element.click()`
- 输入文本: `element.send_keys("text")`
- 提交表单: `element.submit()`
- 获取文本: `element.text`
- 获取属性: `element.get_attribute("href")`

### 3. 等待机制
处理动态内容的关键：

**显式等待**（推荐）：
```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

element = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "dynamic-element"))
)
```

**隐式等待**：
```python
driver.implicitly_wait(10)  # 等待最多10秒
```

## Headless 模式

### 什么是 Headless 模式？
Headless 浏览器测试是一种无需任何图形用户界面（GUI）测试 Web 应用程序的技术，浏览器在后台运行而不显示窗口。

### 优势
Headless 浏览器测试更快、更高效，因为不使用大量内存来运行测试，是并行测试的完美选择。

### Chrome Headless 配置
```python
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)
```

### Firefox Headless 配置
```python
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

options = Options()
options.add_argument("--headless")

driver = webdriver.Firefox(options=options)
```

## 最佳实践

### 1. 使用 Page Object Model (POM)
Page Object Model 设计模式将页面结构与业务逻辑分离，有助于保持自动化脚本的清洁、可测试性和可维护性。

### 2. 等待策略
- 优先使用显式等待而非 `time.sleep()`
- 为动态内容设置合理的超时时间
- 使用条件等待处理 AJAX 请求

### 3. 资源管理
```python
try:
    driver = webdriver.Chrome(options=options)
    # 执行操作
finally:
    driver.quit()  # 始终关闭浏览器释放资源
```

### 4. 窗口大小设置
```python
driver.set_window_size(1920, 1080)  # 确保元素一致渲染
```

### 5. 截图调试
```python
driver.save_screenshot("screenshot.png")
```

## 常见应用场景

1. **Web 自动化测试**
   - 功能测试
   - 回归测试
   - 跨浏览器测试

2. **Web 数据抓取**
   - 动态网页内容提取
   - JavaScript 渲染页面处理

3. **持续集成/持续部署 (CI/CD)**
   - 与 Jenkins、GitHub Actions、GitLab 无缝集成

4. **性能测试**
   - 网络性能监控
   - 应用行为分析

## 完整示例

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 配置 Headless Chrome
options = Options()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")

# 初始化浏览器
driver = webdriver.Chrome(options=options)

try:
    # 访问网页
    driver.get("https://example.com")
    
    # 等待元素加载
    element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "search-box"))
    )
    
    # 输入搜索内容
    element.send_keys("Selenium Python")
    
    # 点击搜索按钮
    search_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    search_button.click()
    
    # 等待结果加载
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "search-results"))
    )
    
    # 提取结果
    results = driver.find_elements(By.CLASS_NAME, "result-item")
    for result in results:
        print(result.text)
        
finally:
    driver.quit()
```

## 注意事项

1. **合规性**: 确保遵守网站的使用条款，负责任地进行自动化操作
2. **速率限制**: 避免过多请求导致服务器过载
3. **版本兼容**: 确保浏览器驱动与浏览器版本匹配
4. **异常处理**: 实施健壮的错误处理机制
5. **资源清理**: 始终调用 `driver.quit()` 释放资源

## 参考资源

- [Selenium 官方文档](https://www.selenium.dev/documentation/)
- [Selenium Python 文档](https://selenium-python.readthedocs.io/)
- [ChromeDriver 下载](https://sites.google.com/chromium.org/driver/)
- [GeckoDriver (Firefox) 下载](https://github.com/mozilla/geckodriver/releases)
