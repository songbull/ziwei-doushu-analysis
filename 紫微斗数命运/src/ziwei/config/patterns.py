# -*- coding: utf-8 -*-
"""格局配置

集中管理所有格局的定义、判断规则和描述信息。
消除 ziwei_calculator.py 和 deep_analysis_engine.py 中的硬编码格局判断。
"""
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum


class PatternLevel(str, Enum):
    """格局等级"""
    UPPER = "上格"      # 上格：命格高，成就大
    MIDDLE = "中格"     # 中格：中等成就
    LOWER = "下格"      # 下格：需要努力


@dataclass
class PatternDefinition:
    """格局定义"""
    name: str                           # 格局名称
    level: PatternLevel                 # 格局等级
    score: float                        # 格局评分（0-10）
    description: str                    # 格局描述
    conditions: List[str]               # 形成条件
    main_star: Optional[str] = None     # 主星（如果是坐命格局）
    combination: Optional[List[str]] = None  # 组合格局的星曜


# ═══════════════════════════════════════════════════════════
# 主星坐命格局（紫微星系、天府星系）
# ═══════════════════════════════════════════════════════════

MAIN_STAR_PATTERNS: Dict[str, PatternDefinition] = {
    "紫微": PatternDefinition(
        name="紫微坐命",
        level=PatternLevel.UPPER,
        score=9.0,
        description="紫微为帝星，坐命主贵，为人有领导才能，一生有贵人相助",
        conditions=["紫微在命宫"],
        main_star="紫微"
    ),
    "天机": PatternDefinition(
        name="天机坐命",
        level=PatternLevel.MIDDLE,
        score=7.5,
        description="天机为智星，坐命主智慧，为人聪明机智，善于策划",
        conditions=["天机在命宫"],
        main_star="天机"
    ),
    "太阳": PatternDefinition(
        name="太阳坐命",
        level=PatternLevel.MIDDLE,
        score=8.0,
        description="太阳为日星，坐命主光明，为人热情大方，光明磊落",
        conditions=["太阳在命宫"],
        main_star="太阳"
    ),
    "武曲": PatternDefinition(
        name="武曲坐命",
        level=PatternLevel.MIDDLE,
        score=7.8,
        description="武曲为财星，坐命主财，为人坚毅果断，理财能力强",
        conditions=["武曲在命宫"],
        main_star="武曲"
    ),
    "天同": PatternDefinition(
        name="天同坐命",
        level=PatternLevel.MIDDLE,
        score=7.2,
        description="天同为福星，坐命主福，为人乐观知足，人缘好",
        conditions=["天同在命宫"],
        main_star="天同"
    ),
    "廉贞": PatternDefinition(
        name="廉贞坐命",
        level=PatternLevel.MIDDLE,
        score=7.0,
        description="廉贞为官星，坐命主事业，为人有才华，竞争力强",
        conditions=["廉贞在命宫"],
        main_star="廉贞"
    ),
    "天府": PatternDefinition(
        name="天府坐命",
        level=PatternLevel.UPPER,
        score=8.5,
        description="天府为财库，坐命主富，为人稳重保守，善于守成",
        conditions=["天府在命宫"],
        main_star="天府"
    ),
    "太阴": PatternDefinition(
        name="太阴坐命",
        level=PatternLevel.MIDDLE,
        score=7.8,
        description="太阴为月星，坐命主温柔，为人细腻体贴，善于理财",
        conditions=["太阴在命宫"],
        main_star="太阴"
    ),
    "贪狼": PatternDefinition(
        name="贪狼坐命",
        level=PatternLevel.MIDDLE,
        score=7.3,
        description="贪狼为桃花才艺星，坐命主多才多艺，善于交际",
        conditions=["贪狼在命宫"],
        main_star="贪狼"
    ),
    "巨门": PatternDefinition(
        name="巨门坐命",
        level=PatternLevel.MIDDLE,
        score=7.0,
        description="巨门为暗星，坐命主口才，为人观察力强，口才好",
        conditions=["巨门在命宫"],
        main_star="巨门"
    ),
    "天相": PatternDefinition(
        name="天相坐命",
        level=PatternLevel.MIDDLE,
        score=7.5,
        description="天相为印星，坐命主公正，为人正直，善于协调",
        conditions=["天相在命宫"],
        main_star="天相"
    ),
    "天梁": PatternDefinition(
        name="天梁坐命",
        level=PatternLevel.MIDDLE,
        score=8.0,
        description="天梁为寿星，坐命主清高正直，有贵人助",
        conditions=["天梁在命宫"],
        main_star="天梁"
    ),
    "七杀": PatternDefinition(
        name="七杀坐命",
        level=PatternLevel.MIDDLE,
        score=7.6,
        description="七杀为将星，坐命主开创，为人刚强果断",
        conditions=["七杀在命宫"],
        main_star="七杀"
    ),
    "破军": PatternDefinition(
        name="破军坐命",
        level=PatternLevel.MIDDLE,
        score=7.4,
        description="破军为先锋，坐命主变革，为人勇于创新",
        conditions=["破军在命宫"],
        main_star="破军"
    ),
}

# ═══════════════════════════════════════════════════════════
# 组合格局
# ═══════════════════════════════════════════════════════════

COMBINATION_PATTERNS: Dict[str, PatternDefinition] = {
    "紫府同宫格": PatternDefinition(
        name="紫府同宫格",
        level=PatternLevel.UPPER,
        score=9.5,
        description="紫微天府同宫，帝王之格，大富大贵",
        conditions=["紫微天府同在一宫"],
        combination=["紫微", "天府"]
    ),
    "三奇佳会格": PatternDefinition(
        name="三奇佳会格",
        level=PatternLevel.UPPER,
        score=9.0,
        description="化禄化权化科三奇同宫或会照，主富贵荣华",
        conditions=["化禄、化权、化科三奇聚集"],
        combination=["化禄", "化权", "化科"]
    ),
    "日月同宫格": PatternDefinition(
        name="日月同宫格",
        level=PatternLevel.UPPER,
        score=8.5,
        description="太阳太阴同宫，阴阳调和，主贵",
        conditions=["太阳太阴同在一宫"],
        combination=["太阳", "太阴"]
    ),
    "日月并明格": PatternDefinition(
        name="日月并明格",
        level=PatternLevel.UPPER,
        score=8.5,
        description="太阳太阴分别在命宫三方，主贵显",
        conditions=["太阳太阴在命宫三方四正"],
        combination=["太阳", "太阴"]
    ),
    "君臣庆会格": PatternDefinition(
        name="君臣庆会格",
        level=PatternLevel.UPPER,
        score=9.0,
        description="紫微与六吉星会照，君臣相配，主大贵",
        conditions=["紫微在命宫，六吉星在三方四正"],
        combination=["紫微"]
    ),
    "明珠出海格": PatternDefinition(
        name="明珠出海格",
        level=PatternLevel.UPPER,
        score=8.5,
        description="太阴在未宫守命，主富贵",
        conditions=["太阴在未宫守命"],
        combination=["太阴"]
    ),
    "巨机同临格": PatternDefinition(
        name="巨机同临格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="巨门天机同宫在卯酉，主聪明善辩",
        conditions=["巨门天机同宫在卯或酉"],
        combination=["巨门", "天机"]
    ),
    "武贪同行格": PatternDefinition(
        name="武贪同行格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="武曲贪狼同宫在未宫，主大富贵",
        conditions=["武曲贪狼同宫在未宫"],
        combination=["武曲", "贪狼"]
    ),
    "七杀朝斗格": PatternDefinition(
        name="七杀朝斗格",
        level=PatternLevel.UPPER,
        score=8.5,
        description="七杀在寅申宫守命，对宫紫微天府，主大将之才",
        conditions=["七杀守命，紫微天府在对宫"],
        combination=["七杀", "紫微", "天府"]
    ),
    "马头带箭格": PatternDefinition(
        name="马头带箭格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="天同在巳亥宫，与擎羊同宫，主建功立业",
        conditions=["天同在巳或亥宫，与擎羊同宫"],
        combination=["天同", "擎羊"]
    ),
    "石中隐玉格": PatternDefinition(
        name="石中隐玉格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="巨门在子午宫守命，得禄权科，主大富贵",
        conditions=["巨门在子或午宫守命，有吉化"],
        combination=["巨门"]
    ),
    "火贪格": PatternDefinition(
        name="火贪格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="火星与贪狼同宫，暴发之格",
        conditions=["火星与贪狼同宫"],
        combination=["火星", "贪狼"]
    ),
    "铃贪格": PatternDefinition(
        name="铃贪格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="铃星与贪狼同宫，暴发之格",
        conditions=["铃星与贪狼同宫"],
        combination=["铃星", "贪狼"]
    ),
    "贪武同行格": PatternDefinition(
        name="贪武同行格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="贪狼武曲同宫在丑未，主富贵",
        conditions=["贪狼武曲同宫在丑或未"],
        combination=["贪狼", "武曲"]
    ),
    "左右夹命格": PatternDefinition(
        name="左右夹命格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="左辅右弼夹命宫，主大贵",
        conditions=["左辅右弼在命宫左右夹"],
        combination=["左辅", "右弼"]
    ),
    "昌曲夹命格": PatternDefinition(
        name="昌曲夹命格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="文昌文曲夹命宫，主聪明才智",
        conditions=["文昌文曲在命宫左右夹"],
        combination=["文昌", "文曲"]
    ),
    "魁钺夹命格": PatternDefinition(
        name="魁钺夹命格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="天魁天钺夹命宫，主贵人相助",
        conditions=["天魁天钺在命宫左右夹"],
        combination=["天魁", "天钺"]
    ),
    "辅拱文星格": PatternDefinition(
        name="辅拱文星格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="文昌文曲在命宫三方，主才华出众",
        conditions=["文昌文曲在命宫三方四正"],
        combination=["文昌", "文曲"]
    ),
    "禄马交驰格": PatternDefinition(
        name="禄马交驰格",
        level=PatternLevel.UPPER,
        score=8.0,
        description="禄存天马在命宫或三方，主富贵",
        conditions=["禄存天马同宫或在三方四正"],
        combination=["禄存", "天马"]
    ),
}

# ═══════════════════════════════════════════════════════════
# 辅助函数
# ═══════════════════════════════════════════════════════════


def get_pattern_by_main_star(main_star: str) -> Optional[PatternDefinition]:
    """根据主星获取坐命格局定义

    Args:
        main_star: 主星名称

    Returns:
        格局定义或None
    """
    return MAIN_STAR_PATTERNS.get(main_star)


def get_pattern_by_name(name: str) -> Optional[PatternDefinition]:
    """根据格局名称获取格局定义

    Args:
        name: 格局名称

    Returns:
        格局定义或None
    """
    if name in MAIN_STAR_PATTERNS:
        return MAIN_STAR_PATTERNS[name]
    if name in COMBINATION_PATTERNS:
        return COMBINATION_PATTERNS[name]
    return None


def get_all_patterns() -> Dict[str, PatternDefinition]:
    """获取所有格局定义

    Returns:
        格局名称到定义的映射
    """
    all_patterns = {}
    all_patterns.update(MAIN_STAR_PATTERNS)
    all_patterns.update(COMBINATION_PATTERNS)
    return all_patterns


def get_patterns_by_level(level: PatternLevel) -> List[PatternDefinition]:
    """根据等级获取格局列表

    Args:
        level: 格局等级

    Returns:
        格局定义列表
    """
    result = []
    for pattern in MAIN_STAR_PATTERNS.values():
        if pattern.level == level:
            result.append(pattern)
    for pattern in COMBINATION_PATTERNS.values():
        if pattern.level == level:
            result.append(pattern)
    return result


def get_pattern_dict(main_star: str) -> Optional[Dict[str, Any]]:
    """获取格局字典（用于兼容旧接口）

    Args:
        main_star: 主星名称

    Returns:
        格局字典或None
    """
    pattern = MAIN_STAR_PATTERNS.get(main_star)
    if pattern:
        return {
            'name': pattern.name,
            'level': pattern.level.value,
            'score': pattern.score,
        }
    return None
