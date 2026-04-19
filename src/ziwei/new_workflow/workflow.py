"""
新工作流管理器

重新设计的命盘分析工作流，提供统一的API。
"""

import json
import uuid
from datetime import datetime
from typing import Dict, Any, Optional

from ziwei_calculator import ZiweiCalculator
from .database import PlateDatabase, PlateRecord


class NewPlateWorkflow:
    """
    新命盘分析工作流

    使用示例:
        >>> workflow = NewPlateWorkflow()
        >>>
        >>> # 创建命盘
        >>> plate_id = workflow.create_plate({
        ...     "year": 1985, "month": 8, "day": 12, "hour": 20,
        ...     "gender": "男"
        ... }, name="张三")
        >>>
        >>> # 获取命盘数据
        >>> plate_data = workflow.get_plate_data(plate_id)
        >>> print(f"命宫: {plate_data['命宫']['地支']}")
        >>>
        >>> # 直接操作命盘进行分析
        >>> natal_result = workflow.analyze_natal(plate_id)
    """

    def __init__(self, db_path: str = "new_plates.db"):
        """
        初始化工作流

        Args:
            db_path: 数据库文件路径
        """
        self.calculator = ZiweiCalculator()
        self.db = PlateDatabase(db_path)

    def create_plate(self, birth_data: Dict[str, Any], name: str = "") -> str:
        """
        创建并保存命盘

        Args:
            birth_data: {
                "year": 1985,
                "month": 8,
                "day": 12,
                "hour": 20,
                "is_lunar": False,
                "gender": "男"
            }
            name: 姓名标识

        Returns:
            命盘ID
        """
        # 验证必要字段
        required = ["year", "month", "day", "hour"]
        for field in required:
            if field not in birth_data:
                raise ValueError(f"缺少必要字段: {field}")

        # 生成命盘
        plate = self.calculator.generate_plate(
            year=birth_data["year"],
            month=birth_data["month"],
            day=birth_data["day"],
            hour=birth_data["hour"],
            is_lunar=birth_data.get("is_lunar", False),
        )

        # 获取完整命盘字典
        if hasattr(plate, "raw_plate_data"):
            plate_data = plate.raw_plate_data
        elif isinstance(plate, dict):
            plate_data = plate
        else:
            plate_data = {}

        # 创建记录
        record = PlateRecord(
            id=str(uuid.uuid4()),
            name=name,
            birth_date=f"{birth_data['year']}-{birth_data['month']:02d}-{birth_data['day']:02d}",
            birth_hour=birth_data["hour"],
            is_lunar=birth_data.get("is_lunar", False),
            gender=birth_data.get("gender", ""),
            plate_json=json.dumps(plate_data, ensure_ascii=False),
            created_at=datetime.now().isoformat(),
        )

        # 保存到数据库
        self.db.save(record)

        return record.id

    def get_plate_data(self, plate_id: str) -> Dict[str, Any]:
        """
        获取命盘数据

        Args:
            plate_id: 命盘ID

        Returns:
            命盘字典
        """
        record = self.db.get(plate_id)
        if record:
            return record.get_plate_data()
        return {}

    def get_plate_info(self, plate_id: str) -> Optional[Dict[str, Any]]:
        """
        获取命盘基本信息

        Args:
            plate_id: 命盘ID

        Returns:
            命盘基本信息
        """
        record = self.db.get(plate_id)
        if not record:
            return None

        return {
            "id": record.id,
            "name": record.name,
            "birth_date": record.birth_date,
            "birth_hour": record.birth_hour,
            "ming_gong": record.get_ming_gong(),
            "ganzhi_year": record.get_ganzhi_year(),
            "wuxing_ju": record.get_wuxing_ju(),
        }

    def analyze_natal(self, plate_id: str) -> Dict[str, Any]:
        """
        本命分析

        Args:
            plate_id: 命盘ID

        Returns:
            分析结果
        """
        plate_data = self.get_plate_data(plate_id)
        if not plate_data:
            return {"error": "命盘不存在"}

        # 命宫分析
        ming = plate_data.get("命宫", {})

        return {
            "ming_gong": ming.get("地支", ""),
            "main_stars": ming.get("主星", []),
            "sha_stars": ming.get("煞星", []),
            "brightness": ming.get("亮度", ""),
            "summary": f"命宫在{ming.get('地支', '')}，主星：{ming.get('主星', [])}",
        }

    def close(self):
        """关闭资源"""
        self.db.close()
