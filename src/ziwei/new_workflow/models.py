"""
新工作流数据模型
"""

import json
from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class PlateRecord:
    """
    命盘记录

    只保存必要信息和完整命盘JSON
    """

    id: str
    name: str
    birth_date: str  # YYYY-MM-DD
    birth_hour: int  # 0-23
    is_lunar: bool
    gender: str
    plate_json: str  # 完整命盘字典的JSON
    created_at: str

    def get_plate_data(self) -> Dict[str, Any]:
        """
        获取完整命盘字典

        Returns:
            命盘数据字典
        """
        return json.loads(self.plate_json)

    def get_palace(self, palace_name: str) -> Dict[str, Any]:
        """
        获取指定宫位信息

        Args:
            palace_name: 宫位名称，如"命宫"、"夫妻宫"

        Returns:
            宫位信息字典
        """
        plate_data = self.get_plate_data()
        return plate_data.get(palace_name, {})

    def get_ming_gong(self) -> str:
        """获取命宫地支"""
        ming = self.get_palace("命宫")
        return ming.get("地支", "")

    def get_ganzhi_year(self) -> str:
        """获取年柱"""
        plate_data = self.get_plate_data()
        return plate_data.get("年柱", "")

    def get_wuxing_ju(self) -> str:
        """获取五行局"""
        plate_data = self.get_plate_data()
        return plate_data.get("五行局", "")
