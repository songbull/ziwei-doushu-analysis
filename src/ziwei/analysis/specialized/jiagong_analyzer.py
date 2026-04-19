"""
JiagongAnalyzer - 夹宫分析器

分析夹宫（两宫夹一宫）关系
原著依据：紫微斗数精成夹宫章节
"""

from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass


@dataclass
class JiagongInfo:
    """夹宫信息"""
    target_palace: str      # 被夹的宫位
    left_palace: str        # 左夹宫
    right_palace: str       # 右夹宫
    left_stars: List[str]   # 左夹宫星曜
    right_stars: List[str]  # 右夹宫星曜
    jiagong_type: str       # 夹宫类型（日月夹、魁钺夹等）
    effect: str             # 影响


class JiagongAnalyzer:
    """
    夹宫分析器
    
    夹宫是指两个宫位夹着中间一个宫位
    特殊夹宫：日月夹命、魁钺夹命、羊陀夹忌等
    """
    
    # 地支顺序
    DIZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
    
    # 特殊夹宫类型
    SPECIAL_JIAGONG = {
        "日月夹": ["太阳", "太阴"],
        "魁钺夹": ["天魁", "天钺"],
        "羊陀夹": ["擎羊", "陀罗"],
        "火铃夹": ["火星", "铃星"],
        "空劫夹": ["地空", "地劫"]
    }
    
    def __init__(self, natal_plate: Dict):
        """
        初始化夹宫分析器
        
        Args:
            natal_plate: 本命盘
        """
        self.natal_plate = natal_plate
    
    def get_adjacent_palaces(self, palace_dizhi: str) -> Tuple[str, str]:
        """
        获取某宫位的左右相邻宫位（夹宫）
        
        Args:
            palace_dizhi: 目标宫位
            
        Returns:
            (左夹宫, 右夹宫)
        """
        idx = self.DIZHI.index(palace_dizhi)
        left_idx = (idx - 1) % 12
        right_idx = (idx + 1) % 12
        
        return self.DIZHI[left_idx], self.DIZHI[right_idx]
    
    def check_jiagong_type(self, left_stars: List[str], right_stars: List[str]) -> Optional[str]:
        """
        检查夹宫类型
        
        Args:
            left_stars: 左夹宫主星
            right_stars: 右夹宫主星
            
        Returns:
            夹宫类型或None
        """
        all_stars = set(left_stars + right_stars)
        
        for jiagong_type, required_stars in self.SPECIAL_JIAGONG.items():
            if set(required_stars).issubset(all_stars):
                return jiagong_type
        
        return None
    
    def analyze_palace_jiagong(self, palace_dizhi: str) -> Optional[JiagongInfo]:
        """
        分析某宫位的夹宫
        
        Args:
            palace_dizhi: 目标宫位
            
        Returns:
            夹宫信息
        """
        left_dizhi, right_dizhi = self.get_adjacent_palaces(palace_dizhi)
        
        # 获取宫位数据
        left_palace = self.natal_plate.get("palaces", {}).get(left_dizhi, {})
        right_palace = self.natal_plate.get("palaces", {}).get(right_dizhi, {})
        
        left_stars = [s.get("name", "") for s in left_palace.get("main_stars", [])]
        right_stars = [s.get("name", "") for s in right_palace.get("main_stars", [])]
        
        # 检查特殊夹宫
        jiagong_type = self.check_jiagong_type(left_stars, right_stars)
        
        if jiagong_type:
            effect = self._get_jiagong_effect(jiagong_type)
            return JiagongInfo(
                target_palace=palace_dizhi,
                left_palace=left_dizhi,
                right_palace=right_dizhi,
                left_stars=left_stars,
                right_stars=right_stars,
                jiagong_type=jiagong_type,
                effect=effect
            )
        
        return None
    
    def _get_jiagong_effect(self, jiagong_type: str) -> str:
        """获取夹宫影响描述"""
        effects = {
            "日月夹": "日月夹拱，主富贵双全，得人提携",
            "魁钺夹": "魁钺夹命，主贵人相助，逢凶化吉",
            "羊陀夹": "羊陀夹忌，主灾厄刑伤，需特别注意",
            "火铃夹": "火铃夹命，主性情急躁，易有灾祸",
            "空劫夹": "空劫夹命，主破财耗散，宜守不宜攻"
        }
        return effects.get(jiagong_type, "夹宫有影响")
    
    def analyze_all_jiagong(self) -> List[JiagongInfo]:
        """
        分析所有宫位的夹宫
        
        Returns:
            夹宫信息列表
        """
        jiagong_list = []
        
        for palace_dizhi in self.DIZHI:
            info = self.analyze_palace_jiagong(palace_dizhi)
            if info:
                jiagong_list.append(info)
        
        return jiagong_list


if __name__ == "__main__":
    sample_plate = {
        "palaces": {
            "亥": {"main_stars": [{"name": "太阳"}]},
            "丑": {"main_stars": [{"name": "太阴"}]},
            "子": {"main_stars": [{"name": "紫微"}]}
        }
    }
    
    analyzer = JiagongAnalyzer(sample_plate)
    result = analyzer.analyze_palace_jiagong("子")
    if result:
        print(f"子宫被{result.jiagong_type}: {result.effect}")
