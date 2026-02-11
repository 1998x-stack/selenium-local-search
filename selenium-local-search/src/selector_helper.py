"""
Selector Helper for Selenium LLM Integration
提供常见的选择器模式，帮助 LLM 更快地识别合适的元素定位策略
"""

COMMON_SELECTORS = {
    "titles": {
        "description": "页面标题元素",
        "selectors": ["h1", "h2", "h3", "h4", "h5", "h6", "[role='heading']"]
    },
    "links": {
        "description": "链接元素",
        "selectors": ["a[href]", "a"]
    },
    "images": {
        "description": "图片元素",
        "selectors": ["img[src]", "img"]
    },
    "buttons": {
        "description": "按钮元素",
        "selectors": ["button", "input[type='submit']", "input[type='button']", "[role='button']"]
    },
    "forms": {
        "description": "表单相关元素",
        "selectors": ["form", "input", "textarea", "select"]
    },
    "navigation": {
        "description": "导航相关元素",
        "selectors": ["nav a", ".nav a", ".menu a", "header a", "footer a"]
    },
    "tables": {
        "description": "表格相关元素",
        "selectors": ["table", "table tr", "table td", "table th"]
    },
    "lists": {
        "description": "列表相关元素",
        "selectors": ["ul li", "ol li", "li"]
    },
    "articles": {
        "description": "文章内容相关元素",
        "selectors": [".article", ".post", ".content", ".entry", "[class*='article']", "[class*='post']"]
    },
    "products": {
        "description": "产品相关元素",
        "selectors": [".product", ".item", ".product-title", ".price", "[class*='product']", "[class*='item']"]
    }
}

def get_common_selector(category):
    """
    根据类别获取常用的选择器
    
    Args:
        category: 类别名称 (如 'titles', 'links', 'images' 等)
    
    Returns:
        list: 对应的选择器列表
    """
    if category in COMMON_SELECTORS:
        return COMMON_SELECTORS[category]["selectors"]
    return []

def get_all_categories():
    """
    获取所有可用的选择器类别
    
    Returns:
        list: 所有类别名称
    """
    return list(COMMON_SELECTORS.keys())

def suggest_selectors_for_content(content_type):
    """
    根据内容类型建议选择器
    
    Args:
        content_type: 内容类型描述
    
    Returns:
        list: 建议的选择器列表
    """
    content_lower = content_type.lower()
    
    if any(word in content_lower for word in ['title', 'heading', 'headline']):
        return COMMON_SELECTORS['titles']['selectors']
    elif any(word in content_lower for word in ['link', 'url', 'reference']):
        return COMMON_SELECTORS['links']['selectors']
    elif any(word in content_lower for word in ['image', 'picture', 'photo']):
        return COMMON_SELECTORS['images']['selectors']
    elif any(word in content_lower for word in ['button', 'click', 'submit']):
        return COMMON_SELECTORS['buttons']['selectors']
    elif any(word in content_lower for word in ['article', 'content', 'blog', 'post']):
        return COMMON_SELECTORS['articles']['selectors']
    elif any(word in content_lower for word in ['product', 'item', 'price', 'buy', 'shop']):
        return COMMON_SELECTORS['products']['selectors']
    elif any(word in content_lower for word in ['nav', 'menu', 'navigation']):
        return COMMON_SELECTORS['navigation']['selectors']
    elif any(word in content_lower for word in ['table', 'data', 'spreadsheet']):
        return COMMON_SELECTORS['tables']['selectors']
    elif any(word in content_lower for word in ['list', 'itemize', 'bullet']):
        return COMMON_SELECTORS['lists']['selectors']
    else:
        # 如果无法确定类型，返回通用选择器
        return ["*", "[class*='']", "[id*='']"]

if __name__ == "__main__":
    # 示例用法
    print("可用的选择器类别:")
    for category in get_all_categories():
        print(f"- {category}: {COMMON_SELECTORS[category]['description']}")
    
    print("\n为'标题'建议的选择器:")
    print(suggest_selectors_for_content("titles"))
    
    print("\n为'产品价格'建议的选择器:")
    print(suggest_selectors_for_content("product prices"))