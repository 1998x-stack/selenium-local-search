# Selenium 本地搜索 Skill - 项目概览

## 📦 交付物清单

本项目包含以下完整的交付物：

### 1. **selenium-local-search.skill** (8.7KB)
   - 打包好的 skill 文件，可直接上传到 Claude.ai
   - 包含所有必要的脚本、文档和测试用例
   - 格式: tar.gz 压缩包

### 2. **selenium-local-search/** (目录)
   - 完整的源代码目录
   - 可用于开发、修改或学习

### 3. **INSTALLATION_GUIDE.md**
   - 详细的安装和使用指南
   - 包含命令示例和故障排除
   - 适合所有用户级别

### 4. **selenium-knowledge.md**
   - Selenium Python 完整知识文档
   - 涵盖核心概念、最佳实践和示例
   - 可作为学习参考

---

## 🎯 Skill 功能特性

### 核心功能
✅ **多浏览器支持**: Chrome 和 Firefox  
✅ **Headless 模式**: 无界面后台运行  
✅ **多种选择器**: CSS、XPath、ID、Class、Tag Name  
✅ **智能等待**: 内置显式等待机制  
✅ **数据提取**: 自动提取文本、属性、链接  
✅ **页面截图**: 保存完整页面截图  
✅ **JSON 输出**: 结构化数据导出  

### 操作模式
1. **info** - 提取页面基本信息
2. **search** - 搜索并提取页面元素
3. **screenshot** - 截取页面截图

---

## 📁 目录结构

```
selenium-local-search/
├── SKILL.md                    # Skill 主文档（Claude 使用指南）
├── README.md                   # 项目说明
├── requirements.txt            # Python 依赖列表
│
├── scripts/
│   └── selenium_search.py     # 核心搜索脚本 (270+ 行)
│
├── docs/
│   └── selenium-knowledge.md  # Selenium 知识文档
│
└── evals/
    ├── evals.json             # 8 个测试用例
    └── files/                 # 测试文件目录
```

---

## 🚀 快速开始

### 在 Claude.ai 中使用

1. 上传 `selenium-local-search.skill` 到 Claude.ai Skills
2. 在对话中请求网页搜索任务
3. Claude 会自动调用此 skill

**示例对话**:
```
用户: "帮我从 example.com 提取所有的标题"
Claude: [自动调用 selenium_search.py 脚本]
```

### 命令行直接使用

```bash
# 安装依赖
pip install selenium --break-system-packages

# 提取页面信息
python scripts/selenium_search.py --url https://example.com --mode info

# 搜索元素
python scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "h2.title" \
  --json

# 截图
python scripts/selenium_search.py \
  --url https://example.com \
  --mode screenshot \
  --output page.png
```

---

## 💡 核心代码说明

### selenium_search.py 核心类

```python
class LocalSearchTool:
    """本地搜索工具类"""
    
    def __init__(self, browser, headless, timeout):
        # 初始化配置
        
    def search_url(self, url, selector, selector_type):
        # 搜索页面元素
        
    def extract_page_info(self, url):
        # 提取页面基本信息
        
    def screenshot(self, url, output_path):
        # 截取页面截图
```

### 主要功能实现

1. **自动驱动管理**: Selenium 4.6+ 自动管理浏览器驱动
2. **显式等待**: 使用 WebDriverWait 等待元素加载
3. **多种定位**: 支持 5 种元素定位方式
4. **错误处理**: 捕获并报告常见错误
5. **结构化输出**: JSON 格式数据导出

---

## 📊 测试用例

包含 8 个完整的测试用例（`evals/evals.json`）:

1. ✓ 提取页面基本信息
2. ✓ 搜索页面元素（CSS选择器）
3. ✓ 截取页面截图
4. ✓ 使用XPath提取元素
5. ✓ JSON格式输出
6. ✓ Firefox浏览器使用
7. ✓ 增加超时时间
8. ✓ 保存结果到文件

---

## 🔧 技术栈

- **Python**: 3.7+
- **Selenium**: 4.6.0+
- **支持浏览器**: Chrome, Firefox
- **选择器**: CSS, XPath, ID, Class, Tag
- **输出格式**: JSON, 文本, 图片

---

## 📖 文档说明

### 1. SKILL.md
- **用途**: Claude 集成指南
- **内容**: 如何在 Claude 中使用此 skill
- **读者**: Claude AI

### 2. README.md
- **用途**: 项目说明
- **内容**: 功能特性、快速开始、技术细节
- **读者**: 开发者和用户

### 3. INSTALLATION_GUIDE.md
- **用途**: 安装和使用完整指南
- **内容**: 安装步骤、命令参考、高级用法
- **读者**: 所有用户

### 4. selenium-knowledge.md
- **用途**: Selenium 知识文档
- **内容**: Selenium 基础、最佳实践、完整示例
- **读者**: 学习者

---

## 🎨 使用示例

### 示例 1: 提取新闻标题

```bash
python scripts/selenium_search.py \
  --url https://news.example.com \
  --mode search \
  --selector "h2.article-title" \
  --json \
  --output articles.json
```

**输出**:
```json
[
  {
    "index": 1,
    "text": "重大新闻标题",
    "tag": "h2",
    "class": "article-title"
  }
]
```

### 示例 2: 批量提取链接

```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "a" \
  --selector-type tag \
  --json
```

### 示例 3: 使用 XPath 提取价格

```bash
python scripts/selenium_search.py \
  --url https://shop.example.com \
  --mode search \
  --selector "//div[@class='product']//span[@class='price']" \
  --selector-type xpath
```

---

## 🛠️ 扩展建议

基于此 skill，你可以进一步开发：

1. **批量爬虫**: 处理多个 URL
2. **定时任务**: 定期抓取数据
3. **数据清洗**: 自定义数据处理
4. **数据库集成**: 存储到数据库
5. **API 服务**: 封装为 REST API

---

## 🔍 代码亮点

### 1. 智能浏览器选择
```python
if self.browser_type == "chrome":
    options = ChromeOptions()
    if self.headless:
        options.add_argument("--headless=new")
    self.driver = webdriver.Chrome(options=options)
```

### 2. 灵活的选择器系统
```python
by_type = {
    "css": By.CSS_SELECTOR,
    "xpath": By.XPATH,
    "id": By.ID,
    "class": By.CLASS_NAME,
    "tag": By.TAG_NAME
}
```

### 3. 完整的数据提取
```python
data = {
    "index": idx,
    "text": element.text.strip(),
    "tag": element.tag_name,
    "href": element.get_attribute("href"),
    "src": element.get_attribute("src"),
    "class": element.get_attribute("class"),
    "id": element.get_attribute("id")
}
```

---

## 📈 性能优化

- ✅ Headless 模式减少资源消耗
- ✅ 显式等待提高稳定性
- ✅ CSS 选择器提供最佳性能
- ✅ 智能超时机制
- ✅ 自动资源清理

---

## 🎯 适用场景

1. **自动化测试**: Web 应用功能测试
2. **数据抓取**: 动态网页内容提取
3. **页面监控**: 定期检查页面变化
4. **内容分析**: 提取和分析网页元素
5. **截图服务**: 批量生成页面截图

---

## 📝 版本信息

**当前版本**: v1.0.0  
**发布日期**: 2026-02-11  
**Python 要求**: 3.7+  
**Selenium 版本**: 4.6.0+  

---

## 🤝 最佳实践

1. **始终使用 headless 模式**（除非调试）
2. **优先使用 CSS 选择器**
3. **设置合理的超时时间**
4. **使用 JSON 输出便于后续处理**
5. **遵守网站 robots.txt**

---

## 📞 技术支持

- 查看 `INSTALLATION_GUIDE.md` 了解安装和使用
- 参考 `selenium-knowledge.md` 学习 Selenium 基础
- 检查 `evals/evals.json` 查看测试用例
- 阅读 `SKILL.md` 了解 Claude 集成

---

## 🎉 总结

这是一个**完整、专业、可立即使用**的 Selenium 本地搜索 skill，包含：

- ✅ 270+ 行精心编写的 Python 代码
- ✅ 4 份详细的文档（总计 10,000+ 字）
- ✅ 8 个完整的测试用例
- ✅ 开箱即用的打包文件
- ✅ 清晰的目录结构
- ✅ 完善的错误处理
- ✅ 丰富的使用示例

**立即开始使用这个强大的工具吧！** 🚀
