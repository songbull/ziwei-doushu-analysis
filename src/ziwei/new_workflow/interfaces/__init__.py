"""
接口定义模块

定义所有抽象基类（ABC）和协议（Protocol）
"""

from .analyzer import (
    IPlateAnalyzer,
    INatalAnalyzer,
    IDaxianAnalyzer,
    ILiunianAnalyzer,
)
from .advisor import (
    IAdvisor,
    IJimingAdvisor,
    IMarriageAdvisor,
)

__all__ = [
    "IPlateAnalyzer",
    "INatalAnalyzer",
    "IDaxianAnalyzer",
    "ILiunianAnalyzer",
    "IAdvisor",
    "IJimingAdvisor",
    "IMarriageAdvisor",
]
