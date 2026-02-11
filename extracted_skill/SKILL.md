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

## LLM 最佳实践（重要：遵循这些步骤以获得最佳效果）

### LLM 使用步骤模板
当处理网页搜索/数据提取请求时，LLM 应按以下顺序执行：

1. **评估请求** → 确定用户真正想要的信息
2. **选择模式** → info（页面信息）/ search（元素搜索）/ screenshot（截图）
3. **选择选择器** → 优先级：CSS > XPath > Tag > Class > ID
4. **构造命令** → 使用 --json 参数获取结构化输出
5. **执行并分析** → Process JSON results and present to user

### 常见 LLM 模式及对应命令

| 用户需求 | 推荐命令 |
|----------|----------|
| 了解页面结构 | `--mode info --json` |
| 提取特定元素（如标题、链接） | `--mode search --selector "h1, h2, h3" --json` |
| 提取所有链接 | `--mode search --selector "a" --selector-type tag --json` |
| 提取图片 | `--mode search --selector "img" --selector-type tag --json` |
| 提取价格/数字 | `--mode search --selector ".price, .cost, [class*='price']" --json` |
| 截图 | `--mode screenshot --output screenshot.png` |

### 响应用户查询的快捷模板

**对于"提取所有XX"类型的请求**:
```bash
python scripts/selenium_search.py --url [URL] --mode search --selector "[appropriate-selector]" --json
```

**对于"告诉我关于这个页面"类型的请求**:
```bash
python scripts/selenium_search.py --url [URL] --mode info --json
```

**对于"给我看看这个页面"类型的请求**:
```bash
python scripts/selenium_search.py --url [URL] --mode screenshot --output screenshot.png
```

## 快速开始

### 安装依赖

首先确保安装了 Selenium:
```bash
pip install selenium webdriver-manager --break-system-packages
```

### 基本用法

#### 1. 提取页面信息
```bash
python scripts/selenium_search.py --url https://example.com --mode info --json
```

#### 2. 搜索页面元素（CSS 选择器）
```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "div.article" \
  --json
```

#### 3. 使用 XPath 搜索
```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "//h2[@class='title']" \
  --selector-type xpath \
  --json
```

## LLM 集成指南

### 常见 LLM 工作流程

**场景 1: 用户要求提取特定信息**
```
输入: "从 X 网站提取所有产品标题和价格"
1. LLM 分析: 需要提取标题和价格
2. LLM 决策: 使用 search 模式
3. LLM 选择: CSS 选择器优先
4. 执行: python scripts/selenium_search.py --url [URL] --mode search --selector "h2.product-title, .price" --json
5. 解析: 从 JSON 提取 text, href, class 等字段
6. 响应: 整理数据返回给用户
```

**场景 2: 用户要求了解页面**
```
输入: "这个网站是做什么的？"
1. LLM 分析: 需要页面概况
2. LLM 决策: 使用 info 模式
3. 执行: python scripts/selenium_search.py --url [URL] --mode info --json
4. 解析: 从 JSON 提取 title, url, 等信息
5. 响应: 用自然语言总结页面信息
```

**场景 3: 用户要求查看页面**
```
输入: "显示这个页面的样子"
1. LLM 分析: 需要页面视觉效果
2. LLM 决策: 使用 screenshot 模式
3. 执行: python scripts/selenium_search.py --url [URL] --mode screenshot --output screenshot.png
4. 解析: 确认文件生成
5. 响应: 提供截图文件位置
```

### 选择器快速参考（LLM 可直接使用）

| 信息类型 | 推荐选择器 | 示例 |
|----------|------------|------|
| 所有标题 | `"h1, h2, h3, h4, h5, h6"` | 提取全部层级标题 |
| 所有链接 | `"a[href]"` | 带 href 属性的链接 |
| 所有图片 | `"img[src]"` | 带 src 属性的图片 |
| 按钮元素 | `"button, input[type='submit'], input[type='button']"` | 各种按钮 |
| 表格元素 | `"table tr td, table tr th"` | 表格内容 |
| 列表项 | `"li"` | 列表项目 |
| 导航菜单 | `"nav a, .nav a, .menu a"` | 常见导航选择器 |
| 页眉页脚 | `"header *, footer *"` | 页眉页脚内容 |

### 命令参数（LLM 快速参考）

**必需参数**:
- `--url`: 目标网页 URL
- `--mode`: info/search/screenshot

**常用可选参数**:
- `--selector`: 元素选择器（search 模式）
- `--json`: 返回 JSON 格式（推荐）
- `--timeout`: 超时时间（秒）
- `--output`: 输出文件路径

**JSON Output Structure**:
- **Info mode**: `{url, title, page_source_length, timestamp}`
- **Search mode**: `[{index, text, tag, href, src, class, id}, ...]`

## 故障排除（LLM 自动处理）

**如果元素未找到**:
- Try broader selectors (e.g., `"div"` instead of `".specific-class"`)
- Increase timeout: add `--timeout 20`
- Check if content loads dynamically with JavaScript

**If timeout occurs**:
- Increase timeout value
- The page may be slow to load or unavailable

**If JSON parsing fails**:
- Check if output is valid JSON
- May need to use non-JSON mode for debugging

---

**注意**: 使用本工具时请遵守网站的 robots.txt 和使用条款。
