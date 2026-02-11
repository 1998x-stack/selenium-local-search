---
name: selenium-local-search
description: Advanced Selenium-based tool for web scraping, element extraction, and browser automation with LLM-optimized workflows. Supports intelligent selector suggestions, multi-mode operation, and structured data extraction.
---

# Selenium Local Search - Advanced Web Interaction Skill

## Overview
The Selenium Local Search skill provides sophisticated browser automation capabilities for extracting web content, capturing page visuals, and enabling intelligent web interaction. This skill is specifically optimized for Large Language Model integration with streamlined workflows and intelligent selector recommendations.

## 🚀 Core Capabilities

### Operational Modes
| Mode | Purpose | LLM Use Case |
|------|---------|--------------|
| `info` | Extract page metadata (title, URL, content length) | Understand page structure and content |
| `search` | Locate and extract specific elements | Retrieve targeted content |
| `screenshot` | Capture page visuals | Provide visual context |
| `suggest` | Recommend selectors for content | Accelerate element identification |

### LLM-Optimized Features
- **Intelligent Selector Suggestions**: Automatically recommend appropriate selectors based on content descriptions
- **Structured Data Output**: Consistent JSON format for easy parsing and processing
- **Streamlined Workflows**: Reduced iteration time for common web interaction patterns
- **Error Resilience**: Helpful diagnostic messages for autonomous operation

## 🧠 LLM Integration Patterns

### Pattern 1: Content Discovery & Extraction
```
USER: "Extract all product titles and prices from [website]"

LLM WORKFLOW:
1. Analyze request → Identify need for product data
2. Execute: --mode suggest --selector "product titles and prices" 
3. Receive: Recommended selectors like ".product-title, .price, [class*='product']"
4. Execute: --mode search --selector "[recommended-selectors]" --json
5. Process: Parse JSON results and format for user
```

### Pattern 2: Page Understanding
```
USER: "What's on this website?"

LLM WORKFLOW:
1. Analyze request → Need page overview
2. Execute: --mode info --json
3. Process: Extract title, content length, and basic metadata
4. Respond: Summarize page content and purpose
```

### Pattern 3: Visual Context
```
USER: "Show me what this page looks like"

LLM WORKFLOW:
1. Analyze request → Need visual representation
2. Execute: --mode screenshot --output "page_visual.png"
3. Process: Confirm file generation
4. Respond: Return screenshot file to user
```

## 🔧 Command Reference

### Essential Parameters
- `--url`: Target webpage URL (required)
- `--mode`: Operation mode (info/search/screenshot/suggest) (required)
- `--json`: Output in JSON format (recommended for LLM processing)

### Common Parameter Combinations
| Use Case | Command Pattern |
|----------|-----------------|
| Get page info | `--url [URL] --mode info --json` |
| Extract specific content | `--url [URL] --mode search --selector "[SELECTOR]" --json` |
| Get selector suggestions | `--url [URL] --mode suggest --selector "[CONTENT_TYPE]"` |
| Capture page | `--url [URL] --mode screenshot --output [FILE]` |

### Selector Recommendation Categories
| Content Type | Suggested Selectors | Example Usage |
|--------------|-------------------|---------------|
| Headings | `h1, h2, h3, h4, h5, h6` | `--selector "headings"` |
| Links | `a[href], a` | `--selector "all links"` |
| Images | `img[src], img` | `--selector "images"` |
| Buttons | `button, input[type='submit']` | `--selector "interactive elements"` |
| Products | `.product, .price, [class*='product']` | `--selector "products"` |
| Navigation | `nav a, .nav a, .menu a` | `--selector "navigation"` |

## 📊 Output Structures

### Info Mode Output
```json
{
  "url": "https://example.com/",
  "title": "Example Domain",
  "page_source_length": 513,
  "timestamp": "2026-02-11T23:45:51.370107"
}
```

### Search Mode Output
```json
[
  {
    "index": 1,
    "text": "Element Text Content",
    "tag": "div",
    "href": "https://example.com/link",
    "src": "https://example.com/image.jpg",
    "class": "element-class",
    "id": "element-id"
  }
]
```

### Suggest Mode Output
```
💡 为 'product prices' 推荐的选择器:
  1. .price
  2. .cost
  3. [class*='price']
  4. [class*='cost']
  5. .product-price
```

## ⚡ Efficiency Optimizations

### LLM Processing Tips
1. **Always use `--json` flag** for structured output processing
2. **Leverage `suggest` mode** before complex extractions
3. **Batch similar requests** to reduce execution overhead
4. **Use broader selectors first**, then refine if needed

### Performance Considerations
- **Headless mode** is default for efficiency
- **Automatic driver management** prevents compatibility issues
- **Built-in wait mechanisms** handle dynamic content
- **Resource cleanup** prevents memory leaks

## 🛡️ Best Practices

### For Reliable Operation
- Verify target URL accessibility before execution
- Use appropriate timeout values for slow-loading sites
- Handle rate limits and anti-bot measures appropriately
- Respect website terms of service and robots.txt

### Error Recovery Strategies
- **Element not found**: Use `suggest` mode to identify alternative selectors
- **Timeout issues**: Increase `--timeout` value or try with `--no-headless` for debugging
- **Driver compatibility**: The skill handles this automatically via webdriver-manager
- **Network issues**: Implement retry logic for transient failures

## 📋 Quick Reference

### Common LLM Commands
```bash
# Discover what's on a page
python src/selenium_search.py --url [URL] --mode info --json

# Get selector suggestions for specific content
python src/selenium_search.py --url [URL] --mode suggest --selector "[CONTENT_TYPE]"

# Extract content using recommended selectors  
python src/selenium_search.py --url [URL] --mode search --selector "[SELECTORS]" --json

# Capture page visually
python src/selenium_search.py --url [URL] --mode screenshot --output [FILE]
```

### Content-Specific Shortcuts
| Request Type | Suggested Command |
|--------------|-------------------|
| "Get all titles" | `--mode suggest --selector "headings"` then search |
| "Find prices" | `--mode suggest --selector "product prices"` then search |
| "List all links" | `--mode search --selector "a[href]" --json` |
| "Show me" | `--mode screenshot --output [filename]` |

---

**Note**: This skill is designed for ethical web interaction. Always respect website terms of service, rate limits, and privacy policies when using this tool.