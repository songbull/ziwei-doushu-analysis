# -*- coding: utf-8 -*-
"""紫微斗数系统配置模块

集中管理所有配置数据和规则定义。
"""
from .star_positions import (
    STAR_POSITION_RULES,
    LUCUN_POSITIONS,
    KUIYUE_POSITIONS,
    TIANGUAN_POSITIONS,
    TIANFU_STAR_POSITIONS,
    YINSHA_POSITIONS,
    SHIXI_STAR_BASE,
    get_star_dizhi_by_niangan,
    get_star_dizhi_by_month,
    get_star_dizhi_by_hour,
)
from .patterns import (
    MAIN_STAR_PATTERNS,
    COMBINATION_PATTERNS,
    PatternLevel,
    PatternDefinition,
    get_pattern_by_main_star,
    get_pattern_by_name,
    get_all_patterns,
    get_pattern_dict,
)

__all__ = [
    # 星曜位置配置
    'STAR_POSITION_RULES',
    'LUCUN_POSITIONS',
    'KUIYUE_POSITIONS',
    'TIANGUAN_POSITIONS',
    'TIANFU_STAR_POSITIONS',
    'YINSHA_POSITIONS',
    'SHIXI_STAR_BASE',
    'get_star_dizhi_by_niangan',
    'get_star_dizhi_by_month',
    'get_star_dizhi_by_hour',
    # 格局配置
    'MAIN_STAR_PATTERNS',
    'COMBINATION_PATTERNS',
    'PatternLevel',
    'PatternDefinition',
    'get_pattern_by_main_star',
    'get_pattern_by_name',
    'get_all_patterns',
    'get_pattern_dict',
]
