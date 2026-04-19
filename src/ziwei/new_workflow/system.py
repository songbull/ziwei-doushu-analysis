"""
紫微斗数分析系统主入口

协调各个模块的统一接口
"""

import uuid
import json
from datetime import datetime
from typing import Dict, Any, Optional

from ziwei_calculator import ZiweiCalculator

from .models.dto import PlateData
from .database import PlateDatabase, PlateRecord
from .adapters import PlateDataAdapter, ResultAdapter
from .analyzers import NatalAnalyzer, DaxianAnalyzer, LiunianAnalyzer
from .advisors import JimingAdvisor, MarriageAdvisor


class ZiweiAnalysisSystem:
    """
    紫微斗数分析系统主入口

    使用示例:
        >>> system = ZiweiAnalysisSystem()
        >>> plate_id = system.create_plate({
        ...     "year": 1985, "month": 8, "day": 12, "hour": 20,
        ...     "gender": "男"
        ... })
        >>> result = system.analyze(plate_id, "natal")
        >>> if result.is_success:
        ...     natal_result = result.data
        ...     print(f"命宫: {natal_result.ming_gong.dizhi}")
    """

    def __init__(self, db_path: str = "ziwei_system.db"):
        """
        初始化系统

        Args:
            db_path: 数据库文件路径
        """
        self.calculator = ZiweiCalculator()
        self.db = PlateDatabase(db_path)

    def create_plate(self, birth_data: Dict[str, Any], name: str = "") -> str:
        """
        创建命盘

        Args:
            birth_data: 出生数据 {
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

        # 获取完整命盘数据
        if hasattr(plate, "raw_plate_data"):
            raw_data = plate.raw_plate_data
        elif isinstance(plate, dict):
            raw_data = plate
        else:
            raw_data = {}

        # 创建记录
        record = PlateRecord(
            id=str(uuid.uuid4()),
            name=name,
            birth_date=f"{birth_data['year']}-{birth_data['month']:02d}-{birth_data['day']:02d}",
            birth_hour=birth_data["hour"],
            is_lunar=birth_data.get("is_lunar", False),
            gender=birth_data.get("gender", ""),
            plate_json=json.dumps(raw_data, ensure_ascii=False),
            created_at=datetime.now().isoformat(),
        )

        # 保存到数据库
        self.db.save(record)

        return record.id

    def get_plate_data(self, plate_id: str) -> Optional[PlateData]:
        """
        获取命盘数据

        Args:
            plate_id: 命盘ID

        Returns:
            PlateData 对象，如果不存在返回 None
        """
        record = self.db.get(plate_id)
        if not record:
            return None

        return PlateDataAdapter.adapt(record.get_plate_data())

    def get_plate_info(self, plate_id: str) -> Optional[Dict[str, Any]]:
        """
        获取命盘基本信息

        Args:
            plate_id: 命盘ID

        Returns:
            命盘基本信息字典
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

    def analyze(self, plate_id: str, analyzer_type: str, **kwargs):
        """
        执行分析

        Args:
            plate_id: 命盘ID
            analyzer_type: 分析器类型
                - "natal": 本命分析
                - "daxian": 大限分析
                - "liunian": 流年分析
                - "jiming": 改运建议
                - "marriage": 婚姻建议
            **kwargs: 额外参数

        Returns:
            StandardResponse: 标准响应对象
        """
        # 读取命盘
        plate_data = self.get_plate_data(plate_id)
        if not plate_data:
            return ResultAdapter.to_standard_response(
                {"error": "命盘不存在"}, analyzer_type
            )

        # 创建分析器
        try:
            analyzer = self._create_analyzer(analyzer_type, plate_data, **kwargs)
        except ValueError as e:
            return ResultAdapter.to_standard_response({"error": str(e)}, analyzer_type)

        # 执行分析
        try:
            result = analyzer.analyze()
            return ResultAdapter.to_standard_response(result, analyzer_type)
        except Exception as e:
            return ResultAdapter.to_standard_response(
                {"error": f"分析失败: {str(e)}"}, analyzer_type
            )

    def _create_analyzer(self, analyzer_type: str, plate_data: PlateData, **kwargs):
        """
        工厂方法：创建分析器

        Args:
            analyzer_type: 分析器类型
            plate_data: 命盘数据
            **kwargs: 额外参数

        Returns:
            分析器实例
        """
        analyzers = {
            "natal": lambda: NatalAnalyzer(plate_data),
            "daxian": lambda: DaxianAnalyzer(plate_data, kwargs.get("year", 2026)),
            "liunian": lambda: LiunianAnalyzer(plate_data, kwargs.get("year", 2026)),
            "jiming": lambda: JimingAdvisor(plate_data, kwargs.get("year", 2026)),
            "marriage": lambda: MarriageAdvisor(
                plate_data,
                kwargs.get("gender", "男"),
                kwargs.get("current_age", 30),
            ),
        }

        factory = analyzers.get(analyzer_type)
        if not factory:
            raise ValueError(f"未知的分析器类型: {analyzer_type}")

        return factory()

    def list_plates(self, limit: int = 100) -> list:
        """
        列出所有命盘

        Args:
            limit: 数量限制

        Returns:
            命盘记录列表
        """
        return self.db.list_all(limit)

    def close(self):
        """关闭资源"""
        self.db.close()
