"""
StarBrightness - 星曜庙旺等级查询模块

提供十四主星在十二宫位的亮度等级查询

原著依据: 《紫微斗数精成》第460-465行
庙旺平陷七级亮度定义:
- 庙(+3): 最亮，吉星最吉，凶星不凶
- 旺(+2): 次亮，大吉
- 得地/地(+1): 中吉
- 利(0): 小吉
- 平(-1): 无力
- 不得地(-2): 弱
- 陷(-3): 全无力，吉星不吉，凶星最凶
"""

from typing import Dict, Tuple, Optional
from dataclasses import dataclass


@dataclass
class BrightnessInfo:
    """星曜亮度信息"""
    star: str           # 星曜名称
    palace: str         # 宫位地支
    brightness: str     # 亮度等级
    score: int          # 分数
    description: str    # 描述


class StarBrightness:
    """
    星曜亮度查询器
    
    基于《紫微斗数精成》的庙旺等级数据
    提供星曜在各宫位的亮度查询
    """
    
    # 亮度等级序列（从高到低）
    BRIGHTNESS_LEVELS = ["庙", "旺", "得地", "利益", "平和", "不得地", "陷"]
    
    # 亮度分数
    BRIGHTNESS_SCORES = {
        "庙": 3,
        "旺": 2,
        "得地": 1,
        "利益": 0,
        "平和": -1,
        "不得地": -2,
        "陷": -3,
        "平": 0,
    }
    
    # 十四主星在十二宫位的亮度数据
    # 数据来源: 《紫微斗数精成》星曜亮度表
    STAR_BRIGHTNESS_DATA: Dict[str, Dict[str, str]] = {
        # 紫微星亮度 (第460-465行)
        "紫微": {
            "子": "平",      "丑": "庙",      "寅": "旺",
            "卯": "得地",    "辰": "庙",      "巳": "旺",
            "午": "庙",      "未": "旺",      "申": "得地",
            "酉": "陷",      "戌": "得地",    "亥": "平"
        },
        # 天机星亮度
        "天机": {
            "子": "旺",      "丑": "陷",      "寅": "庙",
            "卯": "旺",      "辰": "得地",    "巳": "陷",
            "午": "平",      "未": "陷",      "申": "庙",
            "酉": "旺",      "戌": "得地",    "亥": "庙"
        },
        # 太阳星亮度
        "太阳": {
            "子": "陷",      "丑": "不得地",  "寅": "庙",
            "卯": "庙",      "辰": "庙",      "巳": "旺",
            "午": "庙",      "未": "陷",      "申": "平",
            "酉": "不得地",  "戌": "得地",    "亥": "陷"
        },
        # 武曲星亮度
        "武曲": {
            "子": "庙",      "丑": "旺",      "寅": "得地",
            "卯": "旺",      "辰": "庙",      "巳": "得地",
            "午": "旺",      "未": "庙",      "申": "得地",
            "酉": "平",      "戌": "庙",      "亥": "陷"
        },
        # 天同星亮度
        "天同": {
            "子": "旺",      "丑": "陷",      "寅": "庙",
            "卯": "庙",      "辰": "平",      "巳": "陷",
            "午": "平",      "未": "陷",      "申": "庙",
            "酉": "庙",      "戌": "平",      "亥": "旺"
        },
        # 廉贞星亮度
        "廉贞": {
            "子": "陷",      "丑": "陷",      "寅": "庙",
            "卯": "庙",      "辰": "旺",      "巳": "庙",
            "午": "旺",      "未": "庙",      "申": "平",
            "酉": "平",      "戌": "陷",      "亥": "陷"
        },
        # 天府星亮度
        "天府": {
            "子": "庙",      "丑": "庙",      "寅": "庙",
            "卯": "庙",      "辰": "庙",      "巳": "庙",
            "午": "庙",      "未": "庙",      "申": "庙",
            "酉": "庙",      "戌": "庙",      "亥": "庙"
        },
        # 太阴星亮度
        "太阴": {
            "子": "庙",      "丑": "陷",      "寅": "庙",
            "卯": "庙",      "辰": "庙",      "巳": "旺",
            "午": "陷",      "未": "不得地",  "申": "庙",
            "酉": "庙",      "戌": "庙",      "亥": "庙"
        },
        # 贪狼星亮度
        "贪狼": {
            "子": "陷",      "丑": "陷",      "寅": "旺",
            "卯": "庙",      "辰": "平",      "巳": "陷",
            "午": "旺",      "未": "庙",      "申": "得地",
            "酉": "平",      "戌": "庙",      "亥": "陷"
        },
        # 巨门星亮度
        "巨门": {
            "子": "庙",      "丑": "陷",      "寅": "旺",
            "卯": "旺",      "辰": "庙",      "巳": "陷",
            "午": "旺",      "未": "陷",      "申": "庙",
            "酉": "旺",      "戌": "庙",      "亥": "陷"
        },
        # 天相星亮度
        "天相": {
            "子": "庙",      "丑": "庙",      "寅": "庙",
            "卯": "庙",      "辰": "庙",      "巳": "旺",
            "午": "陷",      "未": "庙",      "申": "庙",
            "酉": "庙",      "戌": "庙",      "亥": "庙"
        },
        # 天梁星亮度
        "天梁": {
            "子": "庙",      "丑": "庙",      "寅": "庙",
            "卯": "庙",      "辰": "庙",      "巳": "庙",
            "午": "庙",      "未": "庙",      "申": "庙",
            "酉": "庙",      "戌": "庙",      "亥": "庙"
        },
        # 七杀星亮度
        "七杀": {
            "子": "旺",      "丑": "庙",      "寅": "庙",
            "卯": "陷",      "辰": "庙",      "巳": "旺",
            "午": "庙",      "未": "庙",      "申": "旺",
            "酉": "庙",      "戌": "庙",      "亥": "陷"
        },
        # 破军星亮度
        "破军": {
            "子": "旺",      "丑": "陷",      "寅": "庙",
            "卯": "陷",      "辰": "庙",      "巳": "旺",
            "午": "庙",      "未": "旺",      "申": "得地",
            "酉": "陷",      "戌": "庙",      "亥": "旺"
        },
    }
    
    @classmethod
    def get_brightness(cls, star: str, palace: str) -> str:
        """
        获取星曜在指定宫位的亮度等级
        
        Args:
            star: 星曜名称
            palace: 宫位地支
            
        Returns:
            亮度等级(庙/旺/得地/利益/平和/不得地/陷)
            如找不到数据，返回"平"
        """
        if star in cls.STAR_BRIGHTNESS_DATA:
            return cls.STAR_BRIGHTNESS_DATA[star].get(palace, "平")
        return "平"
    
    @classmethod
    def get_brightness_score(cls, brightness: str) -> int:
        """
        获取亮度等级对应的分数
        
        Args:
            brightness: 亮度等级
            
        Returns:
            分数(庙=3, 旺=2, 得地=1, 利益=0, 平和=-1, 不得地=-2, 陷=-3)
        """
        return cls.BRIGHTNESS_SCORES.get(brightness, 0)
    
    @classmethod
    def get_full_info(cls, star: str, palace: str) -> BrightnessInfo:
        """
        获取星曜亮度的完整信息
        
        Args:
            star: 星曜名称
            palace: 宫位地支
            
        Returns:
            BrightnessInfo 对象
        """
        brightness = cls.get_brightness(star, palace)
        score = cls.get_brightness_score(brightness)
        
        # 生成描述
        descriptions = {
            "庙": f"{star}在{palace}宫入庙，光芒最盛，吉星最吉，凶星不凶",
            "旺": f"{star}在{palace}宫旺地，光芒盛大，力量最强",
            "得地": f"{star}在{palace}宫得地，得其所，吉祥如意",
            "利益": f"{star}在{palace}宫利益，有所收益",
            "平和": f"{star}在{palace}宫平和，力量普通",
            "不得地": f"{star}在{palace}宫不得地，力量较弱",
            "陷": f"{star}在{palace}宫落陷，光芒全失，吉星不吉，凶星最凶"
        }
        
        return BrightnessInfo(
            star=star,
            palace=palace,
            brightness=brightness,
            score=score,
            description=descriptions.get(brightness, f"{star}在{palace}宫亮度为{brightness}")
        )
    
    @classmethod
    def get_all_stars_in_palace(cls, palace: str) -> Dict[str, str]:
        """
        获取指定宫位所有主星的亮度
        
        Args:
            palace: 宫位地支
            
        Returns:
            字典 {星曜: 亮度}
        """
        result = {}
        for star, brightness_map in cls.STAR_BRIGHTNESS_DATA.items():
            if palace in brightness_map:
                result[star] = brightness_map[palace]
        return result
    
    @classmethod
    def get_palaces_by_brightness(cls, star: str, brightness: str) -> list:
        """
        获取指定星曜具有特定亮度的所有宫位
        
        Args:
            star: 星曜名称
            brightness: 亮度等级
            
        Returns:
            宫位地支列表
        """
        if star not in cls.STAR_BRIGHTNESS_DATA:
            return []
        
        return [
            palace for palace, b in cls.STAR_BRIGHTNESS_DATA[star].items()
            if b == brightness
        ]
    
    @classmethod
    def compare_brightness(cls, brightness1: str, brightness2: str) -> int:
        """
        比较两个亮度等级
        
        Args:
            brightness1: 第一个亮度等级
            brightness2: 第二个亮度等级
            
        Returns:
            正数表示 brightness1 更亮，负数表示 brightness2 更亮，0 表示相等
        """
        score1 = cls.get_brightness_score(brightness1)
        score2 = cls.get_brightness_score(brightness2)
        return score1 - score2


def get_star_brightness(star: str, palace: str) -> str:
    """
    便捷的星曜亮度查询函数
    
    Args:
        star: 星曜名称
        palace: 宫位地支
        
    Returns:
        亮度等级
    """
    return StarBrightness.get_brightness(star, palace)


def get_brightness_score(brightness: str) -> int:
    """
    便捷的亮度分数查询函数
    
    Args:
        brightness: 亮度等级
        
    Returns:
        分数
    """
    return StarBrightness.get_brightness_score(brightness)


# 导出
__all__ = [
    'StarBrightness',
    'BrightnessInfo',
    'get_star_brightness',
    'get_brightness_score'
]
