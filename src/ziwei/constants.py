# -*- coding: utf-8 -*-
"""紫微斗数系统常量定义

此模块集中管理所有紫微斗数相关的常量定义，消除分散在各文件中的重复定义。
参考《紫微斗数精成》原著规则。
"""
from __future__ import annotations

from enum import Enum
from typing import Dict, List, Tuple, FrozenSet


class DiZhi(str, Enum):
    """十二地支枚举"""
    ZI = "子"      # 0
    CHOU = "丑"   # 1
    YIN = "寅"    # 2
    MAO = "卯"    # 3
    CHEN = "辰"   # 4
    SI = "巳"     # 5
    WU = "午"     # 6
    WEI = "未"    # 7
    SHEN = "申"   # 8
    YOU = "酉"    # 9
    XU = "戌"     # 10
    HAI = "亥"    # 11


class TianGan(str, Enum):
    """十天干枚举"""
    JIA = "甲"    # 0 - 阳
    YI = "乙"     # 1 - 阴
    BING = "丙"   # 2 - 阳
    DING = "丁"   # 3 - 阴
    WU = "戊"     # 4 - 阳
    JI = "己"     # 5 - 阴
    GENG = "庚"   # 6 - 阳
    XIN = "辛"    # 7 - 阴
    REN = "壬"    # 8 - 阳
    GUI = "癸"    # 9 - 阴


class Palace(str, Enum):
    """十二宫位枚举（按命盘顺序）"""
    MING = "命宫"
    XIONGDI = "兄弟宫"
    FUQI = "夫妻宫"
    ZINU = "子女宫"
    CAIBO = "财帛宫"
    JIE = "疾厄宫"
    QIANYI = "迁移宫"
    NUPU = "奴仆宫"
    GUANLU = "官禄宫"
    TIANZHAI = "田宅宫"
    FUDE = "福德宫"
    FUMU = "父母宫"


class MainStar(str, Enum):
    """十四主星枚举"""
    ZIWEI = "紫微"
    TIANJI = "天机"
    TAIYANG = "太阳"
    WUQU = "武曲"
    TIANTONG = "天同"
    LIANZHEN = "廉贞"
    TIANFU = "天府"
    TAIYIN = "太阴"
    TANLANG = "贪狼"
    JUMEN = "巨门"
    TIANXIANG = "天相"
    TIANLIANG = "天梁"
    QISHA = "七杀"
    POJUN = "破军"


class LuckyStar(str, Enum):
    """吉星/六吉星枚举"""
    ZUOFU = "左辅"
    YOUBI = "右弼"
    TIANKUI = "天魁"
    TIANYUE = "天钺"
    WENCHANG = "文昌"
    WENQU = "文曲"
    LUCUN = "禄存"
    TIANMA = "天马"
    HUALU = "化禄"
    HUAQUAN = "化权"
    HUAKE = "化科"


class ShaStar(str, Enum):
    """煞星/六煞星枚举"""
    QINGYANG = "擎羊"
    TUOLUO = "陀罗"
    HUOXING = "火星"
    LINGXING = "铃星"
    DIKONG = "地空"
    DIJIE = "地劫"
    HUAJI = "化忌"


# ═══════════════════════════════════════════════════════════
# 基础序列定义
# ═══════════════════════════════════════════════════════════

# 十二地支序列（按标准顺序）
DIZHI_SEQUENCE: Tuple[str, ...] = tuple(d.value for d in DiZhi)

# 十天干序列
TIANGAN_SEQUENCE: Tuple[str, ...] = tuple(t.value for t in TianGan)

# 十二宫位序列（按命盘顺序：命宫开始）
PALACE_SEQUENCE: Tuple[str, ...] = tuple(p.value for p in Palace)

# 十四主星序列
FOURTEEN_MAIN_STARS: Tuple[str, ...] = tuple(s.value for s in MainStar)

# 六吉星
SIX_LUCKY_STARS: Tuple[str, ...] = ("左辅", "右弼", "天魁", "天钺", "文昌", "文曲")

# 六煞星
SIX_SHA_STARS: Tuple[str, ...] = ("擎羊", "陀罗", "火星", "铃星", "地空", "地劫")

# 四化星
FOUR_HUA_STARS: Tuple[str, ...] = ("化禄", "化权", "化科", "化忌")


# ═══════════════════════════════════════════════════════════
# 映射关系定义
# ═══════════════════════════════════════════════════════════

# 阳干（用于顺逆行判断）
YANG_TIANGAN: FrozenSet[str] = frozenset({"甲", "丙", "戊", "庚", "壬"})

# 阴干
YIN_TIANGAN: FrozenSet[str] = frozenset({"乙", "丁", "己", "辛", "癸"})

# 天干配数（纳音五行计算用）
TIANGAN_NUMS: Dict[str, int] = {
    "甲": 1, "乙": 1,
    "丙": 2, "丁": 2,
    "戊": 3, "己": 3,
    "庚": 4, "辛": 4,
    "壬": 5, "癸": 5,
}

# 地支配数（纳音五行计算用）
DIZHI_NUMS: Dict[str, int] = {
    "子": 1, "丑": 1, "午": 1, "未": 1,
    "寅": 2, "卯": 2, "申": 2, "酉": 2,
    "辰": 3, "巳": 3, "戌": 3, "亥": 3,
}

# 数字 → 纳音五行
NAYIN_WUXING: Dict[int, str] = {1: "木", 2: "金", 3: "水", 4: "火", 5: "土"}

# 五行 → 局数
WUXING_JU_NUMS: Dict[str, int] = {"水": 2, "木": 3, "金": 4, "土": 5, "火": 6}

# 五行局名称映射
WUXING_JU_NAMES: Dict[str, str] = {
    "水二局": "水二局",
    "木三局": "木三局",
    "金四局": "金四局",
    "土五局": "土五局",
    "火六局": "火六局",
}

# ═══════════════════════════════════════════════════════════
# 三合局映射
# ═══════════════════════════════════════════════════════════

SANHE_MAP: Dict[str, Tuple[str, str]] = {
    "子": ("申", "辰"),
    "申": ("子", "辰"),
    "辰": ("子", "申"),
    "丑": ("巳", "酉"),
    "巳": ("丑", "酉"),
    "酉": ("丑", "巳"),
    "寅": ("午", "戌"),
    "午": ("寅", "戌"),
    "戌": ("寅", "午"),
    "卯": ("未", "亥"),
    "未": ("卯", "亥"),
    "亥": ("卯", "未"),
}

# ═══════════════════════════════════════════════════════════
# 六冲映射
# ═══════════════════════════════════════════════════════════

LIUCHONG_MAP: Dict[str, str] = {
    "子": "午", "丑": "未", "寅": "申", "卯": "酉",
    "辰": "戌", "巳": "亥", "午": "子", "未": "丑",
    "申": "寅", "酉": "卯", "戌": "辰", "亥": "巳",
}

# ═══════════════════════════════════════════════════════════
# 六条线定义
# ═══════════════════════════════════════════════════════════

SIX_LINES: Dict[str, Tuple[str, str]] = {
    "命迁线": ("命宫", "迁移宫"),
    "兄友线": ("兄弟宫", "奴仆宫"),
    "夫官线": ("夫妻宫", "官禄宫"),
    "子田线": ("子女宫", "田宅宫"),
    "财福线": ("财帛宫", "福德宫"),
    "父疾线": ("父母宫", "疾厄宫"),
}

# ═══════════════════════════════════════════════════════════
# 四化表（生年四化）
# ═══════════════════════════════════════════════════════════

BIRTH_HUA_TABLE: Dict[str, Dict[str, str]] = {
    "甲": {"廉贞": "化禄", "破军": "化权", "武曲": "化科", "太阳": "化忌"},
    "乙": {"天机": "化禄", "天梁": "化权", "紫微": "化科", "太阴": "化忌"},
    "丙": {"天同": "化禄", "天机": "化权", "文昌": "化科", "廉贞": "化忌"},
    "丁": {"太阴": "化禄", "天同": "化权", "天机": "化科", "巨门": "化忌"},
    "戊": {"贪狼": "化禄", "太阴": "化权", "右弼": "化科", "天机": "化忌"},
    "己": {"武曲": "化禄", "贪狼": "化权", "天梁": "化科", "文曲": "化忌"},
    "庚": {"太阳": "化禄", "武曲": "化权", "太阴": "化科", "天同": "化忌"},
    "辛": {"巨门": "化禄", "太阳": "化权", "文曲": "化科", "文昌": "化忌"},
    "壬": {"天梁": "化禄", "紫微": "化权", "左辅": "化科", "武曲": "化忌"},
    "癸": {"破军": "化禄", "巨门": "化权", "太阴": "化科", "贪狼": "化忌"},
}

# ═══════════════════════════════════════════════════════════
# 星曜亮度级别
# ═══════════════════════════════════════════════════════════

STAR_BRIGHTNESS_LEVELS: Tuple[str, ...] = ("庙", "旺", "得地", "利益", "平和", "不得地", "陷")

# 亮度级别数值分数（用于计算）
BRIGHTNESS_SCORES: Dict[str, int] = {
    "庙": 3,
    "旺": 2,
    "得地": 1,
    "利益": 0,
    "平和": -1,
    "不得地": -2,
    "陷": -3,
    "平": 0,  # 未知状态
}

# ═══════════════════════════════════════════════════════════
# 知识库必需分区
# ═══════════════════════════════════════════════════════════

REQUIRED_KNOWLEDGE_SECTIONS: FrozenSet[str] = frozenset({
    "star_properties",
    "four_transformations",
    "palace_meanings",
    "patterns",
})

REQUIRED_MAIN_STARS: FrozenSet[str] = frozenset(FOURTEEN_MAIN_STARS)

REQUIRED_PALACES: FrozenSet[str] = frozenset(PALACE_SEQUENCE)

# ═══════════════════════════════════════════════════════════
# 辅助函数
# ═══════════════════════════════════════════════════════════

def get_dizhi_index(dizhi: str) -> int:
    """获取地支索引（0-11）"""
    return DIZHI_SEQUENCE.index(dizhi)


def get_tiangan_index(tiangan: str) -> int:
    """获取天干索引（0-9）"""
    return TIANGAN_SEQUENCE.index(tiangan)


def is_yang_tiangan(tiangan: str) -> bool:
    """判断是否为阳干"""
    return tiangan in YANG_TIANGAN


def get_sanhe(dizhi: str) -> Tuple[str, str]:
    """获取地支的三合局"""
    return SANHE_MAP.get(dizhi, ("", ""))


def get_liuchong(dizhi: str) -> str:
    """获取地支的六冲"""
    return LIUCHONG_MAP.get(dizhi, "")


def get_brightness_score(level: str) -> int:
    """获取亮度级别分数"""
    return BRIGHTNESS_SCORES.get(level, 0)


def get_wuxing_ju_start_age(ju_name: str) -> int:
    """获取五行局起限年龄"""
    ju_age_map = {
        "水二局": 2,
        "木三局": 3,
        "金四局": 4,
        "土五局": 5,
        "火六局": 6,
    }
    return ju_age_map.get(ju_name, 2)
