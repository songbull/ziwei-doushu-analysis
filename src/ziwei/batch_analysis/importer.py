"""
数据导入器
支持从 CSV、JSON 导入出生数据
"""

import csv
import json
from typing import List, Dict, Any


class PlateDataImporter:
    """数据导入器"""

    @staticmethod
    def from_csv(file_path: str) -> List[Dict[str, Any]]:
        """
        从CSV导入出生数据

        CSV格式:
        name,year,month,day,hour,gender,is_lunar
        张三,1990,6,15,12,男,false
        李四,1985,8,12,20,女,false
        """
        birth_data_list = []

        with open(file_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                birth_data = {
                    "name": row.get("name", ""),
                    "year": int(row["year"]),
                    "month": int(row["month"]),
                    "day": int(row["day"]),
                    "hour": int(row["hour"]),
                    "gender": row.get("gender", ""),
                    "is_lunar": row.get("is_lunar", "false").lower() == "true",
                }
                birth_data_list.append(birth_data)

        return birth_data_list

    @staticmethod
    def from_json(file_path: str) -> List[Dict[str, Any]]:
        """
        从JSON导入出生数据

        JSON格式:
        [
            {"name": "张三", "year": 1990, "month": 6, "day": 15, "hour": 12, "gender": "男"},
            {"name": "李四", "year": 1985, "month": 8, "day": 12, "hour": 20, "gender": "女"}
        ]
        """
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # 确保是列表
        if isinstance(data, dict) and "data" in data:
            data = data["data"]

        birth_data_list = []
        for item in data:
            birth_data = {
                "name": item.get("name", ""),
                "year": int(item["year"]),
                "month": int(item["month"]),
                "day": int(item["day"]),
                "hour": int(item["hour"]),
                "gender": item.get("gender", ""),
                "is_lunar": item.get("is_lunar", False),
            }
            birth_data_list.append(birth_data)

        return birth_data_list

    @staticmethod
    def from_excel(file_path: str) -> List[Dict[str, Any]]:
        """
        从Excel导入（需要openpyxl）

        列名同CSV格式
        """
        try:
            from openpyxl import load_workbook
        except ImportError:
            raise ImportError("请安装 openpyxl: pip install openpyxl")

        workbook = load_workbook(file_path)
        sheet = workbook.active

        # 获取表头
        headers = [cell.value for cell in sheet[1]]

        birth_data_list = []
        for row in sheet.iter_rows(min_row=2, values_only=True):
            row_dict = dict(zip(headers, row))
            birth_data = {
                "name": row_dict.get("name", ""),
                "year": int(row_dict["year"]),
                "month": int(row_dict["month"]),
                "day": int(row_dict["day"]),
                "hour": int(row_dict["hour"]),
                "gender": row_dict.get("gender", ""),
                "is_lunar": str(row_dict.get("is_lunar", "")).lower()
                in ["true", "1", "yes"],
            }
            birth_data_list.append(birth_data)

        return birth_data_list
