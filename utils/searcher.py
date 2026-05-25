#!/usr/bin/env python3
"""
热门内容搜索模块
通过 WebSearch 搜索赛道相关的热门内容
"""

import random
from datetime import datetime


def search_hot_content(keywords, limit=3):
    """
    搜索热门内容
    
    Args:
        keywords: 关键词列表
        limit: 返回内容数量
    
    Returns:
        list: 热门内容列表
    """
    # 注意：实际使用时需要调用 SOLO 的 WebSearch 工具
    # 这里返回模拟数据结构，实际执行时会由 SOLO 进行搜索
    
    results = []
    for i, keyword in enumerate(keywords[:limit]):
        content = {
            "id": f"content_{datetime.now().strftime('%Y%m%d%H%M%S')}_{i}",
            "keyword": keyword,
            "title": f"【热门】{keyword}相关内容标题示例",
            "content": f"这是关于{keyword}的一篇热门内容。内容包含行业洞察、实用技巧和案例分析...",
            "source": "综合搜索",
            "hot_score": random.randint(1000, 10000),
            "publish_time": datetime.now().strftime("%Y-%m-%d"),
            "search_keyword": keyword
        }
        results.append(content)
    
    return results


def generate_search_prompt(keywords, platform="综合"):
    """
    生成搜索提示词
    
    Args:
        keywords: 关键词列表
        platform: 平台类型
    
    Returns:
        str: 搜索提示词
    """
    keyword_str = " ".join(keywords)
    
    platform_modifiers = {
        "小红书": "小红书 爆款 笔记",
        "微信公众号": "公众号 热门 文章",
        "抖音": "抖音 热门 视频",
        "综合": "热门 内容"
    }
    
    modifier = platform_modifiers.get(platform, "热门内容")
    
    return f"{keyword_str} {modifier} 最新"


if __name__ == "__main__":
    # 测试
    keywords = ["健身", "减肥"]
    results = search_hot_content(keywords, limit=2)
    for r in results:
        print(r)
