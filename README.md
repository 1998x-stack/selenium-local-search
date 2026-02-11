# Selenium Local Search - Advanced Web Scraping & Automation Tool

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.7+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/Selenium-4.6+-yellow.svg" alt="Selenium Version">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
</p>

A powerful and LLM-optimized Selenium-based tool for local web scraping, element extraction, and browser automation. Designed to work seamlessly with Large Language Models for intelligent web interaction and data extraction.

## 🌟 Key Features

### Core Capabilities
- **Multi-Mode Operation**: Info (metadata extraction), Search (element targeting), Screenshot (visual capture), Suggest (intelligent selector recommendations)
- **Intelligent Selector Detection**: Automatic suggestion of appropriate CSS selectors based on content descriptions
- **LLM-Optimized**: Designed with Large Language Model integration in mind for faster, more efficient web interactions
- **Multi-Browser Support**: Chrome and Firefox with headless capabilities
- **Structured Data Extraction**: Rich element properties including text, attributes, classes, IDs, and more
- **JSON Output**: Structured data export for easy processing

### Advanced Features
- **Smart Wait Mechanisms**: Built-in explicit waits for dynamic content loading
- **Error Resilience**: Comprehensive error handling with helpful diagnostic messages
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **Automated Driver Management**: Automatic browser driver compatibility resolution

## 📁 Project Structure

```
selenium-local-search/
├── src/                    # Source code
│   ├── selenium_search.py  # Main executable script
│   └── selector_helper.py  # Intelligent selector recommendation engine
├── docs/                   # Documentation
├── tests/                  # Test cases and evaluations
│   └── evals/              # Evaluation test suite
├── examples/               # Usage examples including LLM integration demos
├── README.md              # This file
├── SKILL.md               # LLM integration guide and workflows
└── requirements.txt       # Dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- Chrome or Firefox browser installed

### Installation
```bash
# Clone or download the project
git clone <repository-url>
cd selenium-local-search

# Install dependencies
pip install -r requirements.txt
# Or install manually:
pip install selenium webdriver-manager --break-system-packages
```

### Basic Usage

#### 1. Extract Page Information
```bash
python src/selenium_search.py --url https://example.com --mode info --json
```

#### 2. Search for Elements (with selector suggestions)
```bash
# Get intelligent selector suggestions
python src/selenium_search.py --url https://example.com --mode suggest --selector "product prices"

# Use suggested selectors
python src/selenium_search.py --url https://example.com --mode search --selector ".price, [class*='price']" --json
```

#### 3. Take Page Screenshots
```bash
python src/selenium_search.py --url https://example.com --mode screenshot --output page.png
```

## 🧠 LLM Integration Guide

This tool is optimized for Large Language Model integration with specific workflows designed to reduce iteration time and improve efficiency.

### LLM Workflow Templates

#### Template 1: Content Extraction
```
1. User Request: "Extract all product titles and prices from [URL]"
2. LLM Action: Use suggest mode to identify selectors
   python src/selenium_search.py --url [URL] --mode suggest --selector "product titles and prices"
3. LLM Action: Apply recommended selectors
   python src/selenium_search.py --url [URL] --mode search --selector "h2.product-title, .price" --json
4. LLM Response: Parse JSON and format results for user
```

#### Template 2: Page Analysis
```
1. User Request: "Tell me about this website"
2. LLM Action: Extract page metadata
   python src/selenium_search.py --url [URL] --mode info --json
3. LLM Response: Summarize page content using metadata
```

#### Template 3: Visual Information
```
1. User Request: "Show me what this page looks like"
2. LLM Action: Generate screenshot
   python src/selenium_search.py --url [URL] --mode screenshot --output screenshot.png
3. LLM Response: Return screenshot file to user
```

## 🛠️ Detailed Command Reference

### Modes
| Mode | Description | Use Case |
|------|-------------|----------|
| `info` | Extract page metadata | Get title, URL, content length |
| `search` | Find and extract elements | Target specific content |
| `screenshot` | Capture page visually | Visual representation |
| `suggest` | Recommend selectors | Identify appropriate selectors |

### Parameters
```bash
# Required
--url URL           # Target webpage URL
--mode MODE         # Operation mode (info/search/screenshot/suggest)

# Optional
--selector SELECTOR # Element selector or content description
--selector-type TYPE # Selector type (css/xpath/id/class/tag)
--browser BROWSER   # Browser (chrome/firefox), default: chrome
--no-headless       # Show browser window (default: headless)
--timeout SECONDS   # Wait timeout (default: 10)
--output PATH       # Output file path
--json              # JSON formatted output
```

### Selector Suggestions Categories
| Category | Content Type | Example |
|----------|--------------|---------|
| `titles` | Headings | `h1, h2, h3, h4, h5, h6` |
| `links` | Hyperlinks | `a[href], a` |
| `images` | Images | `img[src], img` |
| `buttons` | Interactive | `button, input[type='submit']` |
| `products` | E-commerce | `.product, .price, [class*='product']` |
| `navigation` | Menus | `nav a, .nav a, .menu a` |

## 📊 Output Formats

### Info Mode Output
```json
{
  "url": "https://example.com/",
  "title": "Example Domain",
  "page_source_length": 513,
  "timestamp": "2026-02-11T23:40:28.123447"
}
```

### Search Mode Output
```json
[
  {
    "index": 1,
    "text": "Product Title",
    "tag": "h2",
    "href": "https://example.com/product",
    "src": null,
    "class": "product-title",
    "id": "title-1"
  }
]
```

## 🧪 Testing

The project includes comprehensive test suites:
```bash
# Run evaluation tests
python -m pytest tests/evals/
```

Or manually test with the provided evaluation cases in `tests/evals/evals.json`.

## 🧠 LLM Integration Patterns

The tool is optimized for LLM workflows with specific patterns:

### Content Discovery Pattern
```
1. User Request: "Extract product information from [URL]"
2. LLM: Use suggest mode to identify selectors
   python src/selenium_search.py --url [URL] --mode suggest --selector "products"
3. LLM: Apply recommended selectors
   python src/selenium_search.py --url [URL] --mode search --selector "[recommended]" --json
4. LLM: Format results for user
```

### Page Analysis Pattern
```
1. User Request: "Summarize this website"
2. LLM: Extract metadata
   python src/selenium_search.py --url [URL] --mode info --json
3. LLM: Create summary from metadata
```

For complete LLM integration patterns and advanced workflows, see [SKILL.md](SKILL.md).

## 💡 Tips & Best Practices

### For LLM Integration
1. **Always use `--json` flag** for structured output processing
2. **Start with `suggest` mode** to identify appropriate selectors
3. **Use broader selectors first**, then narrow down if needed
4. **Increase `--timeout`** for slower-loading pages

### Performance Optimization
1. **Use headless mode** for production environments
2. **Prefer CSS selectors** over XPath for better performance
3. **Batch requests** when processing multiple URLs
4. **Cache driver binaries** for repeated operations

### Troubleshooting
- **Element not found**: Use `suggest` mode to identify appropriate selectors
- **Timeout errors**: Increase `--timeout` value or try `--no-headless` to see actual page
- **Driver compatibility**: The tool automatically manages drivers via webdriver-manager

## 🔧 Customization

### Extending Selector Helper
Add your own selector categories in `src/selector_helper.py`:
```python
CUSTOM_SELECTORS = {
    "my_category": {
        "description": "Custom content type",
        "selectors": [".my-class", "[data-myattr]"]
    }
}
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 🤖 LLM Integration

For Large Language Model integration, see the [SKILL.md](SKILL.md) file which provides:
- Detailed LLM workflow patterns
- Command templates for common use cases
- Optimized parameter combinations
- Best practices for autonomous operation

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Selenium WebDriver team for the excellent automation framework
- webdriver-manager for automatic driver compatibility
- Designed with LLM integration in mind for modern AI applications

---

<div align="center">

**Made with ❤️ for better web automation**

⭐ Star this repo if you found it useful!

</div>