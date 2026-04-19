"""
改运建议模块 (Phase 6)

提供逢凶化吉、趋吉避凶、解灾建议
原著依据：紫微斗数精成第十六章
"""

from .fengxiong_jiming import FengxiongJimingAnalyzer
from .yixing_huandou import YixingHuandou
from .location_advisor import LocationAdvisor

__all__ = [
    "FengxiongJimingAnalyzer",
    "YixingHuandou",
    "LocationAdvisor",
]
