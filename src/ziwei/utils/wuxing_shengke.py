"""
WuxingShengke - 五行生克工具

提供五行相生相克计算
原著依据：紫微斗数五行生克章节
"""

from typing import Dict, List, Tuple, Optional
from enum import Enum


class Wuxing(Enum):
    """五行枚举"""
    JIN = "金"
    MU = "木"
    SHUI = "水"
    HUO = "火"
    TU = "土"


class WuxingShengke:
    """
    五行生克工具
    
    五行相生：木→火→土→金→水→木
    五行相克：木克土→土克水→水克火→火克金→金克木
    """
    
    # 相生关系
    SHENG = {
        "木": "火",
        "火": "土",
        "土": "金",
        "金": "水",
        "水": "木"
    }
    
    # 相克关系
    KE = {
        "木": "土",
        "土": "水",
        "水": "火",
        "火": "金",
        "金": "木"
    }
    
    # 天干五行
    TIANGAN_WUXING = {
        "甲": "木", "乙": "木",
        "丙": "火", "丁": "火",
        "戊": "土", "己": "土",
        "庚": "金", "辛": "金",
        "壬": "水", "癸": "水"
    }
    
    # 地支五行
    DIZHI_WUXING = {
        "寅": "木", "卯": "木",
        "巳": "火", "午": "火",
        "辰": "土", "戌": "土", "丑": "土", "未": "土",
        "申": "金", "酉": "金",
        "亥": "水", "子": "水"
    }
    
    # 星曜五行（主要星）
    STAR_WUXING = {
        "紫微": "土",
        "天机": "木",
        "太阳": "火",
        "武曲": "金",
        "天同": "水",
        "廉贞": "火",
        "天府": "土",
        "太阴": "水",
        "贪狼": "木",
        "巨门": "水",
        "天相": "水",
        "天梁": "土",
        "七杀": "金",
        "破军": "水",
        "文昌": "金",
        "文曲": "水",
        "左辅": "土",
        "右弼": "土",
        "天魁": "火",
        "天钺": "火",
        "擎羊": "金",
        "陀罗": "金",
        "火星": "火",
        "铃星": "火",
        "地空": "火",
        "地劫": "火"
    }
    
    @classmethod
    def get_sheng(cls, wuxing: str) -> str:
        """获取相生五行"""
        return cls.SHENG.get(wuxing, "")
    
    @classmethod
    def get_ke(cls, wuxing: str) -> str:
        """获取相克五行"""
        return cls.KE.get(wuxing, "")
    
    @classmethod
    def get_tiangan_wuxing(cls, tiangan: str) -> str:
        """获取天干五行"""
        return cls.TIANGAN_WUXING.get(tiangan, "")
    
    @classmethod
    def get_dizhi_wuxing(cls, dizhi: str) -> str:
        """获取地支五行"""
        return cls.DIZHI_WUXING.get(dizhi, "")
    
    @classmethod
    def get_star_wuxing(cls, star: str) -> str:
        """获取星曜五行"""
        return cls.STAR_WUXING.get(star, "")
    
    @classmethod
    def analyze_relation(cls, wx1: str, wx2: str) -> str:
        """
        分析两个五行的关系
        
        Args:
            wx1: 第一个五行
            wx2: 第二个五行
            
        Returns:
            关系描述："生"/"克"/"被生"/"被克"/"同"
        """
        if wx1 == wx2:
            return "同"
        
        if cls.get_sheng(wx1) == wx2:
            return "生"
        
        if cls.get_ke(wx1) == wx2:
            return "克"
        
        if cls.get_sheng(wx2) == wx1:
            return "被生"
        
        if cls.get_ke(wx2) == wx1:
            return "被克"
        
        return "无"
    
    @classmethod
    def is_shengke_influence(cls, star1: str, star2: str) -> Tuple[bool, str]:
        """
        检查两星是否有五行生克影响
        
        Returns:
            (是否有影响, 影响描述)
        """
        wx1 = cls.get_star_wuxing(star1)
        wx2 = cls.get_star_wuxing(star2)
        
        if not wx1 or not wx2:
            return False, ""
        
        relation = cls.analyze_relation(wx1, wx2)
        
        if relation == "生":
            return True, f"{star1}({wx1})生{star2}({wx2})，增强力量"
        elif relation == "克":
            return True, f"{star1}({wx1})克{star2}({wx2})，削弱力量"
        
        return False, ""


if __name__ == "__main__":
    # 测试
    print(f"木生火: {WuxingShengke.get_sheng('木')}")
    print(f"木克土: {WuxingShengke.get_ke('木')}")
    print(f"紫微星五行: {WuxingShengke.get_star_wuxing('紫微')}")
    
    has_effect, desc = WuxingShengke.is_shengke_influence("紫微", "武曲")
    if has_effect:
        print(desc)
