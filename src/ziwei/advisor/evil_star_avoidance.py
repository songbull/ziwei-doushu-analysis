"""
EvilStarAvoidance - 凶星避忌策略

提供凶星（擎羊、陀罗等）的避忌方法
原著依据：《紫微斗数精成》解灾12法

核心原则：
- 擎羊陀罗忌西北行
- 火星铃星防南方
- 地空地劫慎动土
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass


@dataclass
class EvilStarAvoidanceResult:
    """凶星避忌结果"""
    detected_evil_stars: List[str]       # 检测到的凶星
    risk_directions: List[str]             # 风险方位
    risk_times: List[str]                  # 风险时段
    avoidance_methods: List[str]           # 避忌方法
    protective_measures: List[str]         # 保护措施
    emergency_advice: str                    # 应急建议


class EvilStarAvoidance:
    """
    凶星避忌策略器
    
    针对特定凶星提供避忌建议
    """
    
    # 凶星与避忌信息
    EVIL_STAR_INFO = {
        "擎羊": {
            "性质": "刑克、冲动、外伤",
            "忌方位": ["西北", "西"],
            "忌时段": ["申时", "酉时"],
            "忌行为": ["远行", "争执", "手术"],
            "化解": "佩戴金属饰品、白色衣物"
        },
        "陀罗": {
            "性质": "拖延、暗伤、纠缠",
            "忌方位": ["西北", "东北"],
            "忌时段": ["丑时", "未时"],
            "忌行为": ["签约", "决策", "诉讼"],
            "化解": "佩戴玉器、黄色衣物"
        },
        "火星": {
            "性质": "急躁、火灾、血光",
            "忌方位": ["南方"],
            "忌时段": ["午时", "巳时"],
            "忌行为": ["用火", "争吵", "投资"],
            "化解": "佩戴水晶、黑色衣物"
        },
        "铃星": {
            "性质": "暗火、突发、惊吓",
            "忌方位": ["南方", "东南"],
            "忌时段": ["午时", "卯时"],
            "忌行为": ["夜行", "冒险", "投机"],
            "化解": "佩戴珍珠、蓝色衣物"
        },
        "地空": {
            "性质": "空虚、失落、破财",
            "忌方位": ["中央", "本地"],
            "忌时段": ["辰时", "戌时"],
            "忌行为": ["动土", "置业", "重大投资"],
            "化解": "佩戴铜器、红色衣物"
        },
        "地劫": {
            "性质": "劫难、盗窃、损失",
            "忌方位": ["中央", "本地"],
            "忌时段": ["丑时", "未时"],
            "忌行为": ["远行", "借贷", "合伙"],
            "化解": "佩戴银饰、白色衣物"
        },
        "天刑": {
            "性质": "官非、刑罚、灾病",
            "忌方位": ["西北"],
            "忌时段": ["酉时", "申时"],
            "忌行为": ["违法", "诉讼", "手术"],
            "化解": "多行善事、念经忏悔"
        }
    }
    
    def __init__(self):
        pass
    
    def analyze_evil_stars(
        self,
        natal_plate: Dict[str, Any],
        current_palaces: Optional[Dict] = None
    ) -> EvilStarAvoidanceResult:
        """
        分析凶星避忌
        
        Args:
            natal_plate: 本命盘
            current_palaces: 当前限运宫位（可选）
            
        Returns:
            EvilStarAvoidanceResult 避忌建议
        """
        # 检测凶星
        detected_stars = self._detect_evil_stars(natal_plate, current_palaces)
        
        # 收集风险信息
        risk_directions = []
        risk_times = []
        avoidance_methods = []
        protective_measures = []
        
        for star in detected_stars:
            info = self.EVIL_STAR_INFO.get(star, {})
            
            # 风险方位
            for direction in info.get("忌方位", []):
                if direction not in risk_directions:
                    risk_directions.append(direction)
            
            # 风险时段
            for time in info.get("忌时段", []):
                if time not in risk_times:
                    risk_times.append(time)
            
            # 避忌方法
            for action in info.get("忌行为", []):
                method = f"{star}星：避免{action}"
                if method not in avoidance_methods:
                    avoidance_methods.append(method)
            
            # 保护措施
            protective = info.get("化解", "")
            if protective and protective not in protective_measures:
                protective_measures.append(protective)
        
        # 应急建议
        emergency = self._emergency_advice(detected_stars)
        
        return EvilStarAvoidanceResult(
            detected_evil_stars=detected_stars,
            risk_directions=risk_directions,
            risk_times=risk_times,
            avoidance_methods=avoidance_methods,
            protective_measures=protective_measures,
            emergency_advice=emergency
        )
    
    def _detect_evil_stars(
        self,
        natal_plate: Dict,
        current_palaces: Optional[Dict]
    ) -> List[str]:
        """检测凶星"""
        detected = []
        
        # 检查本命盘
        for palace_info in natal_plate.values():
            if not isinstance(palace_info, dict):
                continue
            
            stars = palace_info.get("星曜", [])
            sha_stars = palace_info.get("煞星", [])
            
            for star in stars + sha_stars:
                if star in self.EVIL_STAR_INFO and star not in detected:
                    detected.append(star)
        
        # 检查当前限运
        if current_palaces:
            for palace_info in current_palaces.values():
                if not isinstance(palace_info, dict):
                    continue
                
                stars = palace_info.get("星曜", [])
                for star in stars:
                    if star in self.EVIL_STAR_INFO and star not in detected:
                        detected.append(star)
        
        return detected
    
    def _emergency_advice(self, evil_stars: List[str]) -> str:
        """生成应急建议"""
        if not evil_stars:
            return "命盘无明显凶星，正常行事即可"
        
        # 根据凶星组合提供建议
        if "擎羊" in evil_stars and "陀罗" in evil_stars:
            return "羊陀并临，大事不宜，宜静守，避免远行和重大决策"
        
        if "火星" in evil_stars and "铃星" in evil_stars:
            return "火铃相遇，急躁冲动，需控制情绪，防火防盗"
        
        if "地空" in evil_stars and "地劫" in evil_stars:
            return "空劫同宫，财来财去，不宜投资，守成为上"
        
        # 单星建议
        primary_star = evil_stars[0]
        advice_map = {
            "擎羊": "擎羊主刑，避免冲突和外伤，西北方向谨慎",
            "陀罗": "陀罗主暗，避免拖延决策，签约需仔细",
            "火星": "火星主急，控制脾气，防火防灾",
            "铃星": "铃星主惊，避免冒险，注意安全",
            "地空": "地空主虚，避免空想，脚踏实地",
            "地劫": "地劫主劫，防盗防骗，谨慎借贷"
        }
        
        return advice_map.get(primary_star, "注意凶星影响，谨慎行事")
    
    def get_star_specific_advice(self, star: str) -> Dict[str, Any]:
        """
        获取特定星曜的详细建议
        
        Args:
            star: 星曜名称
            
        Returns:
            详细建议
        """
        return self.EVIL_STAR_INFO.get(star, {})


# 便捷函数
def check_evil_star_avoidance(
    natal_plate: Dict[str, Any],
    current_palaces: Optional[Dict] = None
) -> EvilStarAvoidanceResult:
    """
    便捷函数：检查凶星避忌
    
    Args:
        natal_plate: 本命盘
        current_palaces: 当前限运宫位
        
    Returns:
        凶星避忌建议
    """
    advisor = EvilStarAvoidance()
    return advisor.analyze_evil_stars(natal_plate, current_palaces)


__all__ = [
    'EvilStarAvoidance',
    'EvilStarAvoidanceResult',
    'check_evil_star_avoidance'
]
