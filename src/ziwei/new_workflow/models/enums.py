"""
枚举定义模块
"""

from enum import Enum


class RiskLevel(Enum):
    """风险等级枚举"""
    LOW = "低"
    MEDIUM = "中"
    HIGH = "高"


class PalaceName(Enum):
    """宫位名称枚举"""
    MING = "命宫"
    FUQI = "夫妻宫"
    CAIBO = "财帛宫"
    GUANLU = "官禄宫"
    QIANYI = "迁移宫"
    JIAOJI = "交友宫"
    JIE = "疾厄宫"
    ZAI = "子女宫"
    FUMU = "父母宫"
    TIANZHAI = "田宅宫"
    XIONGDI = "兄弟宫"
    SHEN = "身宫"


class StarType(Enum):
    """星曜类型枚举"""
    MAIN = "主星"
    AUXILIARY = "辅星"
    SHA = "煞星"
    FLOWER = "桃花"
    LUCKY = "吉星"


class BrightnessLevel(Enum):
    """亮度等级枚举"""
    MIAO = "庙"      # 最亮
    WANG = "旺"
    DE = "得"
    LI = "利"
    PING = "平"
    BU = "不"
    XIAN = "陷"      # 最暗
