#!/usr/bin/env python3
"""
定时任务执行脚本
由 SOLO Schedule 调用，执行搜索和仿写任务
"""

import sys
import os
sys.path.insert(0, '/data/user/work/content_rewriter')

import json
from datetime import datetime
from pathlib import Path

# 数据路径
DATA_DIR = Path("/workspace/content_rewriter_data")
TRACKS_FILE = DATA_DIR / "tracks.json"
RESULTS_DIR = DATA_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def load_data():
    """加载数据"""
    if TRACKS_FILE.exists():
        with open(TRACKS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"tracks": [], "settings": {}}


def execute_daily_task():
    """
    执行每日任务
    遍历所有活跃赛道，搜索热门内容并仿写
    """
    from utils.searcher import search_hot_content
    from utils.rewriter import rewrite_content
    from utils.excel_exporter import export_to_excel
    
    data = load_data()
    tracks = data.get('tracks', [])
    settings = data.get('settings', {})
    daily_count = settings.get('daily_count', 3)
    
    results_summary = []
    
    for track in tracks:
        if track.get('status') != 'active':
            continue
        
        track_name = track.get('name', '未知赛道')
        print(f"\n{'='*50}")
        print(f"处理赛道: {track_name}")
        print(f"{'='*50}")
        
        try:
            # 1. 获取关键词
            keywords = track.get('keywords', '').split(',')
            keywords = [k.strip() for k in keywords if k.strip()]
            if not keywords:
                keywords = [track_name]
            
            # 2. 搜索热门内容
            print(f"搜索关键词: {keywords}")
            hot_contents = search_hot_content(keywords, limit=daily_count)
            print(f"找到 {len(hot_contents)} 条热门内容")
            
            # 3. 仿写内容
            rewritten_contents = []
            for content in hot_contents:
                rewritten = rewrite_content(content, track)
                rewritten_contents.append(rewritten)
                print(f"  ✓ 仿写完成: {rewritten['title'][:30]}...")
            
            # 4. 导出到 Excel
            date_str = datetime.now().strftime("%Y%m%d")
            filename = f"{track_name}_{date_str}.xlsx"
            filepath = RESULTS_DIR / filename
            export_to_excel(rewritten_contents, filepath, track_name)
            
            results_summary.append({
                "track": track_name,
                "status": "success",
                "count": len(rewritten_contents),
                "file": str(filepath)
            })
            
            print(f"✅ 赛道 {track_name} 处理完成，结果保存到 {filepath}")
            
        except Exception as e:
            print(f"❌ 赛道 {track_name} 处理失败: {str(e)}")
            results_summary.append({
                "track": track_name,
                "status": "error",
                "error": str(e)
            })
    
    # 输出总结
    print(f"\n{'='*50}")
    print("执行总结")
    print(f"{'='*50}")
    for r in results_summary:
        if r['status'] == 'success':
            print(f"✅ {r['track']}: 生成 {r['count']} 篇内容")
        else:
            print(f"❌ {r['track']}: {r['error']}")
    
    return results_summary


if __name__ == "__main__":
    print(f"开始执行定时任务 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    results = execute_daily_task()
    print(f"\n任务完成 - 共处理 {len(results)} 个赛道")
