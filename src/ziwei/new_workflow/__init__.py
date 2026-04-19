"""
新工作流系统

重新设计的命盘分析工作流，提供标准化的模块接口和类型约束。
"""

from .system import ZiweiAnalysisSystem
from .workflow import NewPlateWorkflow
from .models import (
    PlateData,
    PlateRecord,
    NatalResult,
    DaxianResult,
    LiunianResult,
    JimingResult,
    MarriageResult,
    RiskLevel,
    StandardResponse,
)
from .interfaces import (
    INatalAnalyzer,
    IDaxianAnalyzer,
    ILiunianAnalyzer,
    IJimingAdvisor,
    IMarriageAdvisor,
)
from .adapters import PlateDataAdapter, ResultAdapter
from .analyzers import NatalAnalyzer, DaxianAnalyzer, LiunianAnalyzer
from .advisors import JimingAdvisor, MarriageAdvisor

__all__ = [
    # 主系统
    "ZiweiAnalysisSystem",
    # 工作流
    "NewPlateWorkflow",
    # 数据模型
    "PlateData",
    "PlateRecord",
    "NatalResult",
    "DaxianResult",
    "LiunianResult",
    "JimingResult",
    "MarriageResult",
    "RiskLevel",
    "StandardResponse",
    # 接口
    "INatalAnalyzer",
    "IDaxianAnalyzer",
    "ILiunianAnalyzer",
    "IJimingAdvisor",
    "IMarriageAdvisor",
    # 适配器
    "PlateDataAdapter",
    "ResultAdapter",
    # 分析器
    "NatalAnalyzer",
    "DaxianAnalyzer",
    "LiunianAnalyzer",
    # 建议器
    "JimingAdvisor",
    "MarriageAdvisor",
]
