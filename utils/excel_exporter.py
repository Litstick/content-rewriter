#!/usr/bin/env python3
"""
Excel 导出模块
将仿写结果导出为 Excel 文件
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime


def export_to_excel(contents, filepath, track_name):
    """
    导出仿写结果到 Excel
    
    Args:
        contents: 仿写内容列表
        filepath: 输出文件路径
        track_name: 赛道名称
    """
    wb = Workbook()
    ws = wb.active
    ws.title = "仿写结果"
    
    # 定义样式
    header_font = Font(bold=True, color="FFFFFF", size=12)
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    
    content_alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # 标题行
    headers = ["序号", "标题", "关键词", "内容", "标签", "发布建议", "创建时间", "原始标题"]
    
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
        cell.border = thin_border
    
    # 数据行
    for row_idx, content in enumerate(contents, 2):
        data = [
            row_idx - 1,
            content.get('title', ''),
            content.get('original_keyword', ''),
            content.get('content', ''),
            ", ".join(content.get('tags', [])),
            content.get('publish_suggestion', ''),
            content.get('created_at', ''),
            content.get('original_title', '')
        ]
        
        for col, value in enumerate(data, 1):
            cell = ws.cell(row=row_idx, column=col, value=value)
            cell.alignment = content_alignment
            cell.border = thin_border
    
    # 设置列宽
    column_widths = {
        1: 6,   # 序号
        2: 40,  # 标题
        3: 12,  # 关键词
        4: 60,  # 内容
        5: 30,  # 标签
        6: 40,  # 发布建议
        7: 20,  # 创建时间
        8: 40   # 原始标题
    }
    
    for col, width in column_widths.items():
        ws.column_dimensions[get_column_letter(col)].width = width
    
    # 设置行高
    for row in range(2, len(contents) + 2):
        ws.row_dimensions[row].height = 100
    
    # 冻结首行
    ws.freeze_panes = 'A2'
    
    # 添加统计信息表
    ws_stats = wb.create_sheet("统计信息")
    ws_stats['A1'] = "赛道名称"
    ws_stats['B1'] = track_name
    ws_stats['A2'] = "生成时间"
    ws_stats['B2'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ws_stats['A3'] = "内容数量"
    ws_stats['B3'] = len(contents)
    
    ws_stats['A1'].font = Font(bold=True)
    ws_stats['A2'].font = Font(bold=True)
    ws_stats['A3'].font = Font(bold=True)
    
    ws_stats.column_dimensions['A'].width = 15
    ws_stats.column_dimensions['B'].width = 30
    
    # 保存文件
    wb.save(filepath)
    print(f"Excel 文件已保存: {filepath}")


if __name__ == "__main__":
    # 测试
    test_contents = [
        {
            "title": "测试标题1",
            "original_keyword": "健身",
            "content": "这是测试内容..." * 10,
            "tags": ["健身", "健康", "干货"],
            "publish_suggestion": "建议上午发布",
            "created_at": "2024-01-01 10:00:00",
            "original_title": "原始标题1"
        }
    ]
    export_to_excel(test_contents, "/tmp/test.xlsx", "健康生活")
