"""
紫微斗数分析系统（全球版）
Ziwei Doushu Analysis System (Global Edition)

以 ziwei_calculator.py 为基础构建的完整分析层
"""

__version__ = "1.0.0"
__author__ = "Ziwei Analysis Team"

# 核心排盘器（延迟导入避免循环导入）
import sys
import os

# 添加父目录到路径以导入 ziwei_calculator
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 延迟导入 ZiweiCalculator
_ZiweiCalculator = None


def _get_calculator():
    global _ZiweiCalculator
    if _ZiweiCalculator is None:
        from ziwei_calculator import ZiweiCalculator as _ZC

        _ZiweiCalculator = _ZC
    return _ZiweiCalculator


# 在模块级别提供 ZiweiCalculator 类
class ZiweiCalculator:
    """延迟加载的 ZiweiCalculator 包装类"""

    def __new__(cls, *args, **kwargs):
        real_cls = _get_calculator()
        return real_cls(*args, **kwargs)


# 时间系统 (Phase 1)
from .core.timing_system import TimingSystem
from .core.location_converter import LocationConverter
from .core.doujun_calculator import DoujunCalculator

# 分析系统 (Phase 2-4)
from .analysis.specialized.focal_analyzer import FocalAnalyzer
from .analysis.specialized.sanfang_sizheng import SanfangSizhengAnalyzer
from .analysis.specialized.jiagong_analyzer import JiagongAnalyzer
from .analysis.specialized.sihua_tracker import SihuaTracker
from .analysis.specialized.xiongege_checker import XionggeChecker
from .analysis.specialized.liuyue_analyzer import LiuyueAnalyzer
from .analysis.comprehensive_analyzer import ComprehensiveAnalyzer

# 改运建议系统 (Phase 6)
from .advisor.fengxiong_jiming import FengxiongJimingAnalyzer
from .advisor.yixing_huandou import YixingHuandou
from .advisor.location_advisor import LocationAdvisor
from .advisor.text_generator import TextGenerator
from .advisor.star_advantage import StarAdvantage
from .advisor.career_advisor import CareerAdvisor

# 工具模块
from .utils.wuxing_shengke import WuxingShengke

__all__ = [
    # 核心
    "ZiweiCalculator",
    # Phase 1
    "TimingSystem",
    "LocationConverter",
    "DoujunCalculator",
    # Phase 2-4
    "FocalAnalyzer",
    "SanfangSizhengAnalyzer",
    "JiagongAnalyzer",
    "SihuaTracker",
    "XionggeChecker",
    "LiuyueAnalyzer",
    "ComprehensiveAnalyzer",
    # Phase 6
    "FengxiongJimingAnalyzer",
    "YixingHuandou",
    "LocationAdvisor",
    "TextGenerator",
    "StarAdvantage",
    "CareerAdvisor",
    # 工具
    "WuxingShengke",
]
