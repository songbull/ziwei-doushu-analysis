"""
数据导出器
支持导出为 CSV、JSON、Excel 格式
"""

import csv
import json
from typing import List
from datetime import datetime

from .models import PlateRecord, AnalysisRecord


class PlateDataExporter:
    """数据导出器"""

    @staticmethod
    def to_csv(plates: List[PlateRecord], file_path: str):
        """导出为CSV"""
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            # 写入表头
            writer.writerow(
                [
                    "id",
                    "name",
                    "birth_date",
                    "birth_hour",
                    "gender",
                    "ming_gong",
                    "shen_gong",
                    "ganzhi_year",
                    "wuxing_ju",
                    "created_at",
                ]
            )
            # 写入数据
            for plate in plates:
                writer.writerow(
                    [
                        plate.id,
                        plate.name,
                        plate.birth_date,
                        plate.birth_hour,
                        plate.gender,
                        plate.ming_gong,
                        plate.shen_gong,
                        plate.ganzhi_year,
                        plate.wuxing_ju,
                        plate.created_at,
                    ]
                )

    @staticmethod
    def to_json(plates: List[PlateRecord], file_path: str):
        """导出为JSON"""
        data = []
        for plate in plates:
            data.append(
                {
                    "id": plate.id,
                    "name": plate.name,
                    "birth_date": plate.birth_date,
                    "birth_hour": plate.birth_hour,
                    "is_lunar": plate.is_lunar,
                    "gender": plate.gender,
                    "ming_gong": plate.ming_gong,
                    "shen_gong": plate.shen_gong,
                    "ganzhi_year": plate.ganzhi_year,
                    "wuxing_ju": plate.wuxing_ju,
                    "plate_data": json.loads(plate.plate_json)
                    if plate.plate_json
                    else {},
                    "created_at": plate.created_at,
                }
            )

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    @staticmethod
    def to_excel(plates: List[PlateRecord], file_path: str):
        """导出为Excel（需要openpyxl）"""
        try:
            from openpyxl import Workbook
            from openpyxl.styles import Font, Alignment
        except ImportError:
            raise ImportError("请安装 openpyxl: pip install openpyxl")

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "命盘数据"

        # 设置表头
        headers = [
            "ID",
            "姓名",
            "出生日期",
            "出生时辰",
            "性别",
            "命宫",
            "身宫",
            "年柱",
            "五行局",
            "创建时间",
        ]

        for col, header in enumerate(headers, 1):
            cell = sheet.cell(row=1, column=col, value=header)
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal="center")

        # 写入数据
        for row, plate in enumerate(plates, 2):
            sheet.cell(row=row, column=1, value=plate.id)
            sheet.cell(row=row, column=2, value=plate.name)
            sheet.cell(row=row, column=3, value=plate.birth_date)
            sheet.cell(row=row, column=4, value=f"{plate.birth_hour}:00")
            sheet.cell(row=row, column=5, value=plate.gender)
            sheet.cell(row=row, column=6, value=plate.ming_gong)
            sheet.cell(row=row, column=7, value=plate.shen_gong)
            sheet.cell(row=row, column=8, value=plate.ganzhi_year)
            sheet.cell(row=row, column=9, value=plate.wuxing_ju)
            sheet.cell(row=row, column=10, value=plate.created_at)

        # 调整列宽
        for col in sheet.columns:
            max_length = 0
            column = col[0].column_letter
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except (TypeError, AttributeError):
                    pass
            adjusted_width = min(max_length + 2, 50)
            sheet.column_dimensions[column].width = adjusted_width

        workbook.save(file_path)

    @staticmethod
    def export_analysis_report(
        analyses: List[AnalysisRecord], file_path: str, format: str = "markdown"
    ):
        """导出分析报告"""
        if format == "markdown":
            content = f"""# 命盘分析报告

生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## 分析列表

| ID | 类型 | 年份 | 摘要 | 风险等级 |
|----|------|------|------|----------|
"""
            for analysis in analyses:
                content += f"| {analysis.id[:8]} | {analysis.analysis_type} | {analysis.target_year or '-'} | {analysis.summary[:30]} | {analysis.risk_level or '-'} |\n"

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)

        elif format == "json":
            data = [
                {
                    "id": a.id,
                    "plate_id": a.plate_id,
                    "type": a.analysis_type,
                    "year": a.target_year,
                    "summary": a.summary,
                    "risk_level": a.risk_level,
                    "result": json.loads(a.result_json) if a.result_json else {},
                }
                for a in analyses
            ]
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
