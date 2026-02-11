# Selenium 本地搜索 Skill

一个基于 Python Selenium 的强大本地网页搜索和自动化工具。

## 功能特性

- ✅ 多浏览器支持 (Chrome/Firefox)
- ✅ Headless 模式运行
- ✅ 多种元素定位方式 (CSS/XPath/ID/Class/Tag)
- ✅ 智能等待机制
- ✅ 结构化数据提取
- ✅ 页面截图功能
- ✅ JSON 输出支持
- ✅ 选择器建议功能 (帮助 LLM 快速定位元素)

## 快速开始

### 安装依赖

```bash
pip install selenium --break-system-packages
```

### 基本使用

```bash
# 提取页面信息
python scripts/selenium_search.py --url https://example.com --mode info

# 搜索元素
python scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "h2.title" \
  --json

# 截取截图
python scripts/selenium_search.py \
  --url https://example.com \
  --mode screenshot \
  --output screenshot.png
```

## 目录结构

```
selenium-local-search/
├── SKILL.md              # Skill 主文档
├── README.md             # 本文件
├── scripts/
│   └── selenium_search.py # 主要脚本
├── docs/
│   └── selenium-knowledge.md # Selenium 知识文档
└── evals/
    ├── evals.json        # 测试用例
    └── files/            # 测试文件
```

## 命令行参数

### 必需参数
- `--url`: 目标 URL
- `--mode`: 操作模式 (info/search/screenshot/suggest)

### 可选参数
- `--selector`: 元素选择器或内容描述 (search/suggest 模式)
- `--selector-type`: 选择器类型 (css/xpath/id/class/tag)
- `--browser`: 浏览器 (chrome/firefox)
- `--no-headless`: 显示浏览器窗口
- `--timeout`: 超时时间（秒）
- `--output`: 输出文件路径
- `--json`: JSON 格式输出

## 使用示例

### 提取新闻标题

```bash
python scripts/selenium_search.py \
  --url https://news.example.com \
  --mode search \
  --selector "h2.article-title" \
  --json \
  --output articles.json
```

### 获取所有链接

```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "a" \
  --selector-type tag
```

### 使用 XPath 提取价格

```bash
python scripts/selenium_search.py \
  --url https://example.com/products \
  --mode search \
  --selector "//div[@class='product']//span[@class='price']" \
  --selector-type xpath
```

### 获取选择器建议

```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode suggest \
  --selector "product prices"
```

## 技术细节

### 支持的选择器类型

| 类型 | Selenium By | 示例 |
|------|-------------|------|
| css | By.CSS_SELECTOR | `div.class#id` |
| xpath | By.XPATH | `//div[@id='main']` |
| id | By.ID | `main-content` |
| class | By.CLASS_NAME | `article` |
| tag | By.TAG_NAME | `h1` |

### 提取的元素属性

对每个元素，工具会提取：
- `text`: 可见文本
- `tag`: HTML 标签名
- `href`: 链接地址
- `src`: 资源地址
- `class`: CSS 类名
- `id`: 元素 ID

## 最佳实践

1. **选择器优先级**: CSS > XPath > ID > Class > Tag
2. **等待策略**: 使用内置的显式等待，避免 `time.sleep()`
3. **Headless 模式**: 生产环境使用 headless，调试时使用可见模式
4. **错误处理**: 工具会自动捕获并报告常见错误

## 故障排除

### 常见问题

**元素未找到**
- 检查选择器语法
- 增加超时时间
- 使用 `--no-headless` 查看实际页面

**浏览器驱动问题**
- Selenium 4.6+ 自动管理驱动
- 确保浏览器已安装

**截图空白**
- 页面可能需要更长加载时间
- 尝试增加 `--timeout`

## 许可证

MIT License

## 版本

v1.0.0 (2026-02-11)
