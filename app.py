#!/usr/bin/env python3
"""
赛道内容仿写工具 - Web 应用
功能：用户选择赛道，AI 每天定时搜索同行热门数据，进行仿写
"""

from flask import Flask, render_template, jsonify, request, send_file
from flask_cors import CORS
import json
import os
from datetime import datetime
from pathlib import Path

app = Flask(__name__)
CORS(app)

# 数据存储路径
DATA_DIR = Path("/workspace/content_rewriter_data")
DATA_DIR.mkdir(parents=True, exist_ok=True)
TRACKS_FILE = DATA_DIR / "tracks.json"
RESULTS_DIR = DATA_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# 默认配置
DEFAULT_CONFIG = {
    "tracks": [],
    "settings": {
        "daily_count": 3,
        "schedule_time": "08:00",
        "timezone": "Asia/Shanghai"
    }
}


def load_data():
    """加载赛道数据"""
    if TRACKS_FILE.exists():
        with open(TRACKS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return DEFAULT_CONFIG.copy()


def save_data(data):
    """保存赛道数据"""
    with open(TRACKS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ============ 页面路由 ============

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')


# ============ API 路由 ============

@app.route('/api/tracks', methods=['GET'])
def get_tracks():
    """获取所有赛道"""
    data = load_data()
    return jsonify({"success": True, "tracks": data.get("tracks", [])})


@app.route('/api/tracks', methods=['POST'])
def add_track():
    """添加新赛道"""
    data = load_data()
    track = request.json
    
    # 生成唯一ID
    track['id'] = datetime.now().strftime("%Y%m%d%H%M%S")
    track['created_at'] = datetime.now().isoformat()
    track['status'] = 'active'
    
    if 'tracks' not in data:
        data['tracks'] = []
    data['tracks'].append(track)
    save_data(data)
    
    return jsonify({"success": True, "track": track})


@app.route('/api/tracks/<track_id>', methods=['DELETE'])
def delete_track(track_id):
    """删除赛道"""
    data = load_data()
    data['tracks'] = [t for t in data.get('tracks', []) if t['id'] != track_id]
    save_data(data)
    return jsonify({"success": True})


@app.route('/api/tracks/<track_id>', methods=['PUT'])
def update_track(track_id):
    """更新赛道"""
    data = load_data()
    for track in data.get('tracks', []):
        if track['id'] == track_id:
            track.update(request.json)
            track['updated_at'] = datetime.now().isoformat()
            break
    save_data(data)
    return jsonify({"success": True})


@app.route('/api/settings', methods=['GET'])
def get_settings():
    """获取设置"""
    data = load_data()
    return jsonify({"success": True, "settings": data.get("settings", DEFAULT_CONFIG["settings"])})


@app.route('/api/settings', methods=['POST'])
def update_settings():
    """更新设置"""
    data = load_data()
    data['settings'] = request.json
    save_data(data)
    return jsonify({"success": True})


@app.route('/api/execute', methods=['POST'])
def execute_now():
    """立即执行一次搜索和仿写"""
    from utils.searcher import search_hot_content
    from utils.rewriter import rewrite_content
    from utils.excel_exporter import export_to_excel
    
    track_id = request.json.get('track_id')
    data = load_data()
    
    # 找到对应赛道
    track = None
    for t in data.get('tracks', []):
        if t['id'] == track_id:
            track = t
            break
    
    if not track:
        return jsonify({"success": False, "error": "赛道不存在"})
    
    try:
        # 1. 搜索热门内容
        keywords = track.get('keywords', '').split(',')
        keywords = [k.strip() for k in keywords if k.strip()]
        
        if not keywords:
            keywords = [track['name']]
        
        hot_contents = search_hot_content(keywords, limit=data['settings'].get('daily_count', 3))
        
        # 2. 仿写内容
        rewritten_contents = []
        for content in hot_contents:
            rewritten = rewrite_content(content, track)
            rewritten_contents.append(rewritten)
        
        # 3. 导出到 Excel
        date_str = datetime.now().strftime("%Y%m%d")
        filename = f"{track['name']}_{date_str}.xlsx"
        filepath = RESULTS_DIR / filename
        export_to_excel(rewritten_contents, filepath, track['name'])
        
        return jsonify({
            "success": True,
            "results": rewritten_contents,
            "file": str(filepath)
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


@app.route('/api/results', methods=['GET'])
def get_results():
    """获取历史结果"""
    results = []
    for file in RESULTS_DIR.glob("*.xlsx"):
        results.append({
            "filename": file.name,
            "created_at": datetime.fromtimestamp(file.stat().st_mtime).isoformat(),
            "size": file.stat().st_size
        })
    results.sort(key=lambda x: x['created_at'], reverse=True)
    return jsonify({"success": True, "results": results})


@app.route('/api/download/<filename>', methods=['GET'])
def download_result(filename):
    """下载结果文件"""
    filepath = RESULTS_DIR / filename
    if filepath.exists():
        return send_file(filepath, as_attachment=True)
    return jsonify({"success": False, "error": "文件不存在"}), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
