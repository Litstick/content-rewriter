#!/bin/bash
# 赛道内容仿写工具 - 启动脚本

echo "🚀 启动赛道内容仿写工具..."

# 进入项目目录
cd /data/user/work/content_rewriter

# 安装依赖
pip install -r requirements.txt --break-system-packages -q

# 启动应用
echo "✅ 依赖安装完成"
echo "🌐 启动 Web 服务..."
python app.py
