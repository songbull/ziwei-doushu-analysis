# -*- coding: utf-8 -*-
"""星曜位置配置

集中管理所有星曜位置计算规则，消除硬编码。
参考《紫微斗数精成》原著第八章。
"""

from typing import Dict, Tuple, Optional
from dataclasses import dataclass
from enum import Enum


class PositionType(str, Enum):
    """位置计算类型"""

    NIANGAN = "niangan"  # 按年干定位
    MONTH = "month"  # 按月份定位
    HOUR = "hour"  # 按时辰定位
    DAY = "day"  # 按日定位
    FIXED = "fixed"  # 固定位置
    RELATIVE = "relative"  # 相对位置（如从某星顺/逆数）


class Direction(str, Enum):
    """顺逆方向"""

    FORWARD = "forward"  # 顺时针/顺行
    BACKWARD = "backward"  # 逆时针/逆行


@dataclass
class PositionRule:
    """星曜位置规则定义"""

    star_name: str  # 星曜名称
    position_type: PositionType  # 位置类型
    # 类型为 NIANGAN 时的配置
    niangan_map: Optional[Dict[str, str]] = None  # 年干->地支映射
    niangan_groups: Optional[Dict[str, Tuple[str, ...]]] = None  # 年干分组
    # 类型为 MONTH 时的配置
    month_map: Optional[Dict[int, str]] = None  # 月份->地支映射
    # 类型为 HOUR 时的配置
    base_dizhi: Optional[str] = None  # 起始地支
    direction: Optional[Direction] = None  # 顺逆方向
    # 类型为 RELATIVE 时的配置
    relative_star: Optional[str] = None  # 相对星曜
    offset: int = 0  # 偏移量（+顺行，-逆行）


# ═══════════════════════════════════════════════════════════
# 年干系星曜位置配置
# ═══════════════════════════════════════════════════════════

# 禄存位置配置
# 口诀: 甲禄在寅乙禄卯，丙戊在巳丁己午，庚禄居申辛禄酉，壬禄居亥癸禄子
LUCUN_POSITIONS: Dict[str, str] = {
    "甲": "寅",
    "乙": "卯",
    "丙": "巳",
    "丁": "午",
    "戊": "巳",
    "己": "午",
    "庚": "申",
    "辛": "酉",
    "壬": "亥",
    "癸": "子",
}

# 天魁天钺位置配置
# 口诀: 甲戊庚丑未，乙己子申乡，辛逢午寅是，丙丁亥酉位，壬癸卯巳藏
KUIYUE_POSITIONS: Dict[str, Tuple[str, str]] = {
    # 天魁在前，天钺在后
    "甲": ("丑", "未"),
    "戊": ("丑", "未"),
    "庚": ("丑", "未"),
    "乙": ("子", "申"),
    "己": ("子", "申"),
    "辛": ("午", "寅"),
    "丙": ("亥", "酉"),
    "丁": ("亥", "酉"),
    "壬": ("卯", "巳"),
    "癸": ("卯", "巳"),
}

# 天官位置配置
# 口诀: 甲未乙辰丙巳丁寅戊卯己酉庚亥辛酉壬午癸巳
TIANGUAN_POSITIONS: Dict[str, str] = {
    "甲": "未",
    "乙": "辰",
    "丙": "巳",
    "丁": "寅",
    "戊": "卯",
    "己": "酉",
    "庚": "亥",
    "辛": "酉",
    "壬": "午",
    "癸": "巳",
}

# 天福位置配置
# 口诀: 甲酉乙申丙子丁亥戊卯己寅庚午辛巳壬辰癸卯
TIANFU_STAR_POSITIONS: Dict[str, str] = {
    "甲": "酉",
    "乙": "申",
    "丙": "子",
    "丁": "亥",
    "戊": "卯",
    "己": "寅",
    "庚": "午",
    "辛": "巳",
    "壬": "辰",
    "癸": "卯",
}

# ═══════════════════════════════════════════════════════════
# 月系星曜位置配置
# ═══════════════════════════════════════════════════════════

# 阴煞位置配置
# 口诀: 正七月在寅，二八月在子，三九月在戌，四十月在申，五及十一午，六及十二辰
YINSHA_POSITIONS: Dict[int, str] = {
    1: "寅",
    2: "子",
    3: "戌",
    4: "申",
    5: "午",
    6: "辰",
    7: "寅",
    8: "子",
    9: "戌",
    10: "申",
    11: "午",
    12: "辰",
}

# ═══════════════════════════════════════════════════════════
# 时系星曜位置配置
# ═══════════════════════════════════════════════════════════

# 时系星曜起始位置配置
# 格式: {星曜名: (起始地支, 方向)}
SHIXI_STAR_BASE = {
    "文昌": ("戌", Direction.BACKWARD),  # 从戌起子时，逆数至生时
    "文曲": ("辰", Direction.FORWARD),  # 从辰起子时，顺数至生时
    "地空": ("亥", Direction.BACKWARD),  # 从亥起子时，逆数至生时
    "地劫": ("亥", Direction.FORWARD),  # 从亥起子时，顺数至生时
    "台辅": ("午", Direction.FORWARD),  # 从午起子时，顺数至生时
    "封诰": ("寅", Direction.FORWARD),  # 从寅起子时，顺数至生时
}

# ═══════════════════════════════════════════════════════════
# 相对位置星曜配置
# ═══════════════════════════════════════════════════════════

# 擎羊陀罗位置配置（相对于禄存）
# 擎羊: 禄存前一位（顺时针）
# 陀罗: 禄存后一位（逆时针）
QINGYANG_OFFSET = +1  # 顺行一位
TUOLUO_OFFSET = -1  # 逆行一位

# ═══════════════════════════════════════════════════════════
# 完整的星曜位置规则集合
# ═══════════════════════════════════════════════════════════

STAR_POSITION_RULES: Dict[str, PositionRule] = {
    "禄存": PositionRule(
        star_name="禄存",
        position_type=PositionType.NIANGAN,
        niangan_map=LUCUN_POSITIONS,
    ),
    "擎羊": PositionRule(
        star_name="擎羊",
        position_type=PositionType.RELATIVE,
        relative_star="禄存",
        offset=QINGYANG_OFFSET,
    ),
    "陀罗": PositionRule(
        star_name="陀罗",
        position_type=PositionType.RELATIVE,
        relative_star="禄存",
        offset=TUOLUO_OFFSET,
    ),
    "天魁": PositionRule(
        star_name="天魁",
        position_type=PositionType.NIANGAN,
        niangan_map={tg: pos[0] for tg, pos in KUIYUE_POSITIONS.items()},
    ),
    "天钺": PositionRule(
        star_name="天钺",
        position_type=PositionType.NIANGAN,
        niangan_map={tg: pos[1] for tg, pos in KUIYUE_POSITIONS.items()},
    ),
    "天官": PositionRule(
        star_name="天官",
        position_type=PositionType.NIANGAN,
        niangan_map=TIANGUAN_POSITIONS,
    ),
    "天福": PositionRule(
        star_name="天福",
        position_type=PositionType.NIANGAN,
        niangan_map=TIANFU_STAR_POSITIONS,
    ),
    "阴煞": PositionRule(
        star_name="阴煞", position_type=PositionType.MONTH, month_map=YINSHA_POSITIONS
    ),
    "文昌": PositionRule(
        star_name="文昌",
        position_type=PositionType.HOUR,
        base_dizhi="戌",
        direction=Direction.BACKWARD,
    ),
    "文曲": PositionRule(
        star_name="文曲",
        position_type=PositionType.HOUR,
        base_dizhi="辰",
        direction=Direction.FORWARD,
    ),
    "地空": PositionRule(
        star_name="地空",
        position_type=PositionType.HOUR,
        base_dizhi="亥",
        direction=Direction.BACKWARD,
    ),
    "地劫": PositionRule(
        star_name="地劫",
        position_type=PositionType.HOUR,
        base_dizhi="亥",
        direction=Direction.FORWARD,
    ),
    "台辅": PositionRule(
        star_name="台辅",
        position_type=PositionType.HOUR,
        base_dizhi="午",
        direction=Direction.FORWARD,
    ),
    "封诰": PositionRule(
        star_name="封诰",
        position_type=PositionType.HOUR,
        base_dizhi="寅",
        direction=Direction.FORWARD,
    ),
}


# ═══════════════════════════════════════════════════════════
# 辅助函数
# ═══════════════════════════════════════════════════════════


def get_star_dizhi_by_niangan(star_name: str, niangan: str) -> Optional[str]:
    """根据年干获取星曜所在地支

    Args:
        star_name: 星曜名称
        niangan: 年干

    Returns:
        地支或None（如果不适用）
    """
    rule = STAR_POSITION_RULES.get(star_name)
    if not rule or rule.position_type != PositionType.NIANGAN:
        return None
    return rule.niangan_map.get(niangan) if rule.niangan_map else None


def get_star_dizhi_by_month(star_name: str, month: int) -> Optional[str]:
    """根据月份获取星曜所在地支

    Args:
        star_name: 星曜名称
        month: 农历月份（1-12）

    Returns:
        地支或None（如果不适用）
    """
    rule = STAR_POSITION_RULES.get(star_name)
    if not rule or rule.position_type != PositionType.MONTH:
        return None
    return rule.month_map.get(month) if rule.month_map else None


def get_star_dizhi_by_hour(star_name: str, hour_dizhi: str) -> Optional[str]:
    """根据时辰获取星曜所在地支

    时系星曜的计算逻辑:
    1. 从起始地支开始
    2. 按方向数到时辰地支
    3. 所在宫即为星曜位置

    Args:
        star_name: 星曜名称
        hour_dizhi: 时辰地支（子、丑、寅...）

    Returns:
        地支或None（如果不适用）
    """
    from ..constants import DIZHI_SEQUENCE

    rule = STAR_POSITION_RULES.get(star_name)
    if not rule or rule.position_type != PositionType.HOUR:
        return None

    base_idx = DIZHI_SEQUENCE.index(rule.base_dizhi)
    hour_idx = DIZHI_SEQUENCE.index(hour_dizhi)

    if rule.direction == Direction.FORWARD:
        # 顺行: 从base起子时，顺数至生时
        # 公式: (base_idx + hour_idx) % 12
        # 例: 文曲从辰(4)起子，顺数至辰(4): (4+4)%12=8→申宫
        result_idx = (base_idx + hour_idx) % 12
    else:
        # 逆行: 从base起子时，逆数至生时
        # 公式: (base_idx - hour_idx) % 12
        # 例: 文昌从戌(10)起子，逆数至辰(4): (10-4)%12=6→午宫
        result_idx = (base_idx - hour_idx) % 12

    return DIZHI_SEQUENCE[result_idx]


def get_relative_star_dizhi(star_name: str, reference_dizhi: str) -> Optional[str]:
    """获取相对位置的星曜地支

    Args:
        star_name: 星曜名称（如擎羊、陀罗）
        reference_dizhi: 参考星曜的地支位置

    Returns:
        地支或None
    """
    from ..constants import DIZHI_SEQUENCE

    rule = STAR_POSITION_RULES.get(star_name)
    if not rule or rule.position_type != PositionType.RELATIVE:
        return None

    ref_idx = DIZHI_SEQUENCE.index(reference_dizhi)
    result_idx = (ref_idx + rule.offset) % 12
    return DIZHI_SEQUENCE[result_idx]


def get_niangan_stars(niangan: str) -> Dict[str, str]:
    """获取某年干下所有年干系星曜的位置

    Args:
        niangan: 年干

    Returns:
        {星曜名: 地支} 的字典
    """
    result = {}
    for star_name, rule in STAR_POSITION_RULES.items():
        if rule.position_type == PositionType.NIANGAN:
            if rule.niangan_map and niangan in rule.niangan_map:
                result[star_name] = rule.niangan_map[niangan]
    return result
