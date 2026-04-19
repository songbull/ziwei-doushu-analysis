"""
批量分析数据模型
"""

from dataclasses import dataclass, field
from typing import Dict, Any, Optional, List
from datetime import datetime
import uuid


@dataclass
class PlateRecord:
    """命盘记录"""
    id: str
    name: str
    birth_date: str  # YYYY-MM-DD
    birth_hour: int  # 0-23
    is_lunar: bool
    gender: str  # "男" / "女"
    ming_gong: str  # 命宫地支
    shen_gong: str  # 身宫地支
    ganzhi_year: str  # 年柱
    wuxing_ju: str  # 五行局
    plate_json: str  # 完整命盘JSON
    created_at: str
    
    @classmethod
    def create(
        cls,
        name: str,
        birth_date: str,
        birth_hour: int,
        is_lunar: bool = False,
        gender: str = "",
        ming_gong: str = "",
        shen_gong: str = "",
        ganzhi_year: str = "",
        wuxing_ju: str = "",
        plate_json: str = ""
    ) -> "PlateRecord":
        """创建新记录"""
        return cls(
            id=str(uuid.uuid4()),
            name=name,
            birth_date=birth_date,
            birth_hour=birth_hour,
            is_lunar=is_lunar,
            gender=gender,
            ming_gong=ming_gong,
            shen_gong=shen_gong,
            ganzhi_year=ganzhi_year,
            wuxing_ju=wuxing_ju,
            plate_json=plate_json,
            created_at=datetime.now().isoformat()
        )


@dataclass
class AnalysisRecord:
    """分析结果记录"""
    id: str
    plate_id: str  # 关联命盘ID
    analysis_type: str  # "natal", "daxian", "liunian", "jiming"
    target_year: Optional[int]  # 目标年份（用于流年分析）
    result_json: str  # 分析结果JSON
    summary: str  # 分析摘要
    risk_level: Optional[str]  # 风险等级
    created_at: str
    
    @classmethod
    def create(
        cls,
        plate_id: str,
        analysis_type: str,
        target_year: Optional[int] = None,
        result_json: str = "",
        summary: str = "",
        risk_level: Optional[str] = None
    ) -> "AnalysisRecord":
        """创建新分析记录"""
        return cls(
            id=str(uuid.uuid4()),
            plate_id=plate_id,
            analysis_type=analysis_type,
            target_year=target_year,
            result_json=result_json,
            summary=summary,
            risk_level=risk_level,
            created_at=datetime.now().isoformat()
        )


@dataclass
class ComparisonRecord:
    """对比报告记录"""
    id: str
    name: str  # 对比报告名称
    plate_ids: List[str]  # 参与对比的命盘ID列表
    comparison_type: str  # "career", "wealth", "marriage", "general"
    result_json: str  # 对比结果JSON
    created_at: str
    
    @classmethod
    def create(
        cls,
        name: str,
        plate_ids: List[str],
        comparison_type: str,
        result_json: str = ""
    ) -> "ComparisonRecord":
        """创建新对比记录"""
        return cls(
            id=str(uuid.uuid4()),
            name=name,
            plate_ids=plate_ids,
            comparison_type=comparison_type,
            result_json=result_json,
            created_at=datetime.now().isoformat()
        )
