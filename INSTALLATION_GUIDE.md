# Selenium 本地搜索 Skill - 安装和使用指南

## 概述

这个 skill 包提供了完整的 Selenium 本地搜索功能，包括：
- Python 脚本工具
- 详细的文档
- 测试用例
- 使用示例

## 文件说明

### skill 包结构

```
selenium-local-search.skill (压缩包)
├── SKILL.md              # Skill 主文档（Claude 使用指南）
├── README.md             # 项目说明
├── requirements.txt      # Python 依赖
├── scripts/
│   └── selenium_search.py # 主要的搜索脚本
├── docs/
│   └── selenium-knowledge.md # Selenium 知识文档
└── evals/
    ├── evals.json        # 测试用例定义
    └── files/            # 测试文件目录
```

## 安装步骤

### 方法 1: 在 Claude.ai 中安装

1. 在 Claude.ai 界面中，点击左下角的设置图标
2. 选择 "Skills" 或"技能"
3. 点击"上传自定义 skill"
4. 选择 `selenium-local-search.skill` 文件
5. 等待上传完成

### 方法 2: 手动安装（开发环境）

```bash
# 解压 skill 包
mkdir selenium-local-search
tar -xzf selenium-local-search.skill -C selenium-local-search

# 安装依赖
pip install selenium --break-system-packages

# 测试脚本
python selenium-local-search/scripts/selenium_search.py --help
```

## 快速开始

### 1. 基本信息提取

```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode info
```

**输出示例**:
```
✓ 成功初始化 CHROME WebDriver (Headless: True)
→ 访问: https://example.com
✓ 页面标题: Example Domain
✓ 页面源码长度: 1256 字符
```

### 2. 搜索页面元素

```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "h1" \
  --json
```

**输出示例**:
```json
[
  {
    "index": 1,
    "text": "Example Domain",
    "tag": "h1",
    "href": null,
    "src": null,
    "class": null,
    "id": null
  }
]
```

### 3. 截取页面截图

```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode screenshot \
  --output example.png
```

## 在 Claude 中使用

当 skill 安装后，Claude 可以自动使用它来执行网页搜索任务。

### 示例对话

**用户**: "帮我从 example.com 提取所有的标题"

**Claude 会执行**:
```bash
python /mnt/skills/user/selenium-local-search/scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "h1,h2,h3" \
  --json \
  --output /home/claude/titles.json
```

然后读取并展示结果。

## 命令行参数参考

### 必需参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `--url` | 目标 URL | `https://example.com` |
| `--mode` | 操作模式 | `info`, `search`, `screenshot` |

### 可选参数

| 参数 | 说明 | 默认值 | 示例 |
|------|------|--------|------|
| `--selector` | 元素选择器 | 无 | `"h2.title"` |
| `--selector-type` | 选择器类型 | `css` | `css`, `xpath`, `id` |
| `--browser` | 浏览器类型 | `chrome` | `chrome`, `firefox` |
| `--no-headless` | 显示浏览器窗口 | False | - |
| `--timeout` | 超时时间（秒） | 10 | `20` |
| `--output` | 输出文件路径 | 无 | `results.json` |
| `--json` | JSON 格式输出 | False | - |

## 高级用法

### 使用 XPath 提取复杂结构

```bash
python scripts/selenium_search.py \
  --url https://example.com/products \
  --mode search \
  --selector "//div[@class='product']//span[@class='price']" \
  --selector-type xpath \
  --json
```

### 批量处理多个 URL

创建一个 shell 脚本：

```bash
#!/bin/bash
urls=(
  "https://example.com"
  "https://another-site.com"
  "https://third-site.com"
)

for url in "${urls[@]}"; do
  python scripts/selenium_search.py \
    --url "$url" \
    --mode info \
    --json \
    --output "info-$(echo $url | md5sum | cut -d' ' -f1).json"
done
```

### 使用 Firefox 进行调试

```bash
python scripts/selenium_search.py \
  --url https://example.com \
  --mode search \
  --selector "div.article" \
  --browser firefox \
  --no-headless \
  --timeout 20
```

## 测试用例

skill 包含了 8 个测试用例，位于 `evals/evals.json`：

1. 提取页面基本信息
2. 搜索页面元素（CSS选择器）
3. 截取页面截图
4. 使用XPath提取元素
5. JSON格式输出
6. Firefox浏览器使用
7. 增加超时时间
8. 保存结果到文件

## 故障排除

### 问题 1: "未安装 selenium 库"

**解决方案**:
```bash
pip install selenium --break-system-packages
```

### 问题 2: ChromeDriver 版本不匹配

**解决方案**:
- Selenium 4.6+ 会自动管理驱动
- 确保 Chrome 浏览器已安装
- 更新 Chrome 到最新版本

### 问题 3: 元素未找到

**解决方案**:
1. 使用 `--no-headless` 查看实际页面
2. 增加 `--timeout` 时间
3. 验证选择器语法
4. 尝试不同的选择器类型

### 问题 4: 截图是空白的

**解决方案**:
1. 增加等待时间
2. 使用 `--no-headless` 模式测试
3. 检查页面是否有反爬虫机制

## 最佳实践

### 1. 选择器优先级

1. **CSS 选择器** (最推荐)
   - 简洁、快速
   - 示例: `div.article h2.title`

2. **XPath** (复杂场景)
   - 支持复杂遍历
   - 示例: `//div[@class='article']//h2[contains(text(), '新闻')]`

3. **ID** (唯一元素)
   - 最快速度
   - 示例: `main-content`

### 2. 性能优化

- 始终使用 headless 模式（除非调试）
- 设置合理的超时时间
- 使用最具体的选择器
- 批量处理时考虑并发

### 3. 错误处理

工具内置了以下错误处理：
- 自动重试机制
- 超时保护
- 详细的错误信息
- 优雅的失败处理

## 扩展开发

### 添加新功能

你可以基于 `selenium_search.py` 扩展新功能：

```python
# 示例：添加表单填写功能
def fill_form(self, url: str, form_data: Dict):
    """填写表单"""
    if not self.driver:
        self._init_driver()
    
    self.driver.get(url)
    
    for field_id, value in form_data.items():
        element = self.driver.find_element(By.ID, field_id)
        element.clear()
        element.send_keys(value)
```

### 自定义选择器策略

```python
# 添加自定义定位方法
def find_by_partial_text(self, text: str):
    """通过部分文本查找元素"""
    xpath = f"//*[contains(text(), '{text}')]"
    return self.driver.find_elements(By.XPATH, xpath)
```

## 许可证

MIT License - 可自由使用、修改和分发

## 版本历史

### v1.0.0 (2026-02-11)
- ✅ 初始版本发布
- ✅ 支持 Chrome 和 Firefox
- ✅ 实现三种操作模式
- ✅ JSON 输出支持
- ✅ Headless 模式
- ✅ 完整的文档和测试用例

## 技术支持

如有问题或建议，请：
1. 查看 `docs/selenium-knowledge.md` 了解 Selenium 基础知识
2. 参考 `SKILL.md` 了解 Claude 集成方法
3. 检查 `evals/evals.json` 中的测试用例
4. 查看故障排除部分

## 相关资源

- [Selenium 官方文档](https://www.selenium.dev/documentation/)
- [Selenium Python 文档](https://selenium-python.readthedocs.io/)
- [CSS 选择器参考](https://www.w3schools.com/cssref/css_selectors.asp)
- [XPath 教程](https://www.w3schools.com/xml/xpath_intro.asp)

---

**祝你使用愉快！**
