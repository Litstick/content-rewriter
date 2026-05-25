# 赛道内容仿写工具

一个自动化内容创作工具，帮助您：
- 管理多个内容赛道
- 每天自动搜索热门内容
- AI 智能仿写并导出 Excel

## 功能特点

✅ **赛道管理** - 添加、编辑、删除赛道，支持自定义关键词和风格
✅ **定时执行** - 用户自定义执行时间，每天自动运行
✅ **智能搜索** - 自动搜索赛道相关的热门内容
✅ **AI 仿写** - 基于热门内容进行智能改写
✅ **Excel 导出** - 结果自动保存为专业格式的 Excel 文件

## 快速开始

### 方式一：Web 界面使用

1. 启动 Web 服务：
```bash
cd /data/user/work/content_rewriter
pip install -r requirements.txt --break-system-packages
python app.py
```

2. 打开浏览器访问 `http://localhost:5000`

3. 在界面中：
   - 点击「添加赛道」创建新的内容赛道
   - 设置关键词、风格、目标受众
   - 点击「立即执行」测试
   - 在「全局设置」中配置定时时间

### 方式二：定时任务

在 SOLO 中创建定时任务，每天自动执行：

```
请帮我创建一个定时任务，每天早上 8 点执行以下脚本：
python /data/user/work/content_rewriter/scheduled_task.py
```

## 项目结构

```
content_rewriter/
├── app.py                 # Flask Web 应用
├── scheduled_task.py      # 定时任务执行脚本
├── requirements.txt       # Python 依赖
├── start.sh              # 启动脚本
├── templates/
│   └── index.html        # Web 界面
└── utils/
    ├── searcher.py       # 热门内容搜索模块
    ├── rewriter.py       # 内容仿写模块
    └── excel_exporter.py # Excel 导出模块
```

## API 接口

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/tracks` | GET | 获取所有赛道 |
| `/api/tracks` | POST | 添加新赛道 |
| `/api/tracks/<id>` | PUT | 更新赛道 |
| `/api/tracks/<id>` | DELETE | 删除赛道 |
| `/api/settings` | GET/POST | 获取/更新设置 |
| `/api/execute` | POST | 立即执行 |
| `/api/results` | GET | 获取历史结果 |
| `/api/download/<filename>` | GET | 下载结果文件 |

## 配置说明

### 赛道配置

| 字段 | 说明 | 示例 |
|------|------|------|
| name | 赛道名称 | 健身减肥 |
| keywords | 关键词（逗号分隔） | 健身,减肥,增肌 |
| style | 内容风格 | 专业/轻松/干货/故事 |
| target_audience | 目标受众 | 健身爱好者 |

### 全局设置

| 字段 | 说明 | 默认值 |
|------|------|--------|
| daily_count | 每日仿写数量 | 3 |
| schedule_time | 定时执行时间 | 08:00 |
| timezone | 时区 | Asia/Shanghai |

## 输出示例

Excel 文件包含以下列：
- 序号
- 标题
- 关键词
- 内容
- 标签
- 发布建议
- 创建时间
- 原始标题

---

💡 **提示**：实际使用时，SOLO 会调用真实的 WebSearch 进行搜索，并使用 AI 进行内容仿写。
