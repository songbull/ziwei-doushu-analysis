"""
ShapolangAnalyzer - 杀破狼分析器

分析七杀、破军、贪狼三星的组合与分布

原著依据: 《紫微斗数精成》
- 杀破狼: 七杀、破军、贪狼三星的组合
- 三星性质: 主变动、开创、冲击
- 格局分析: 三星在命盘不同宫位的组合效应
"""

from typing import Dict, List, Any, Tuple, Optional
from dataclasses import dataclass, field
from enum import Enum


class ShapolangPattern(Enum):
    """杀破狼格局类型"""
    MING_JU = "命宫有杀破狼"
    XIAN_XING = "限运逢杀破狼"
    LIU_NIAN = "流年逢杀破狼"
    SAN_FANG = "三方会杀破狼"
    ZHU_LUO_SAN_XIAN = "竹罗三限"  # 命、限、流年都见杀破狼
    SHA_QI_CHONG_JU = "杀破狼重逢"


@dataclass
class ShapolangResult:
    """杀破狼分析结果"""
    pattern: ShapolangPattern        # 格局类型
    detected: bool                 # 是否检测到
    stars_present: List[str]       # 出现的杀破狼星
    palaces: List[str]             # 出现的宫位
    description: str               # 格局描述
    effect: str                    # 影响分析
    risk_level: str                # 风险等级(高/中/低)
    advice: str                    # 建议


class ShapolangAnalyzer:
    """
    杀破狼分析器
    
    检测和分析七杀、破军、贪狼三星的组合格局
    """
    
    # 杀破狼三星
    SHAPOLANG_STARS = ["七杀", "破军", "贪狼"]
    
    # 三方局
    SANFANG_GROUPS = {
        "申": ["子", "辰"], "子": ["辰", "申"], "辰": ["申", "子"],  # 水局
        "巳": ["酉", "丑"], "酉": ["丑", "巳"], "丑": ["巳", "酉"],  # 金局
        "寅": ["午", "戌"], "午": ["戌", "寅"], "戌": ["寅", "午"],  # 火局
        "亥": ["卯", "未"], "卯": ["未", "亥"], "未": ["亥", "卯"],  # 木局
    }
    
    def __init__(self):
        self.results: List[ShapolangResult] = []
    
    def analyze_natal_chart(
        self, 
        natal_palaces: Dict[str, Dict[str, Any]]
    ) -> List[ShapolangResult]:
        """
        分析本命盘的杀破狼格局
        
        Args:
            natal_palaces: 本命十二宫信息
            
        Returns:
            杀破狼分析结果列表
        """
        results = []
        
        # 1. 检查命宫是否有杀破狼
        ming_palace = natal_palaces.get("命宫", {})
        ming_stars = ming_palace.get("stars", [])
        shapolang_in_ming = [s for s in ming_stars if s in self.SHAPOLANG_STARS]
        
        if shapolang_in_ming:
            result = ShapolangResult(
                pattern=ShapolangPattern.MING_JU,
                detected=True,
                stars_present=shapolang_in_ming,
                palaces=["命宫"],
                description=f"命宫有{'、'.join(shapolang_in_ming)}",
                effect="主开创、变动，性格刚强，喜冒险",
                risk_level="中",
                advice="宜武职、技术、创业，不宜安守本分"
            )
            results.append(result)
        
        # 2. 检查三方四正会杀破狼
        sanfang_result = self._check_sanfang_sizheng(natal_palaces)
        if sanfang_result:
            results.append(sanfang_result)
        
        return results
    
    def _check_sanfang_sizheng(
        self, 
        palaces: Dict[str, Dict[str, Any]]
    ) -> Optional[ShapolangResult]:
        """
        检查三方四正会杀破狼
        
        Args:
            palaces: 宫位信息
            
        Returns:
            如有会照，返回分析结果
        """
        # 检查每个宫位的三方是否有杀破狼
        for palace_name, palace_info in palaces.items():
            dizhi = palace_info.get("dizhi", "")
            if not dizhi:
                continue
            
            # 获取本宫星曜
            local_stars = palace_info.get("stars", [])
            local_shapolang = [s for s in local_stars if s in self.SHAPOLANG_STARS]
            
            # 获取三方星曜
            sanfang_dizhi = self.SANFANG_GROUPS.get(dizhi, [])
            sanfang_stars = []
            
            for sf_dizhi in sanfang_dizhi:
                for name, info in palaces.items():
                    if info.get("dizhi") == sf_dizhi:
                        sf_stars = info.get("stars", [])
                        sanfang_stars.extend([
                            s for s in sf_stars if s in self.SHAPOLANG_STARS
                        ])
            
            # 统计杀破狼数量
            all_shapolang = local_shapolang + sanfang_stars
            
            if len(set(all_shapolang)) >= 2:  # 至少两颗
                return ShapolangResult(
                    pattern=ShapolangPattern.SAN_FANG,
                    detected=True,
                    stars_present=list(set(all_shapolang)),
                    palaces=[palace_name] + [
                        name for name, info in palaces.items()
                        if info.get("dizhi") in sanfang_dizhi
                    ],
                    description=f"{palace_name}三方会{'、'.join(set(all_shapolang))}",
                    effect="三方会照杀破狼，变动力量强，人生多起伏",
                    risk_level="中",
                    advice="把握变动机会，注意风险控制"
                )
        
        return None
    
    def check_zhuluo_sanxian(
        self,
        natal_palaces: Dict[str, Dict[str, Any]],
        daxian_palaces: Dict[str, Dict[str, Any]],
        liunian_palaces: Dict[str, Dict[str, Any]]
    ) -> Optional[ShapolangResult]:
        """
        检查竹罗三限
        
        原著第4531行: "竹罗三限: 命宫、大限、流年都为杀破狼坐守"
        
        Args:
            natal_palaces: 本命盘
            daxian_palaces: 大限盘
            liunian_palaces: 流年盘
            
        Returns:
            如有竹罗三限，返回分析结果
        """
        # 检查本命命宫
        natal_ming = natal_palaces.get("命宫", {})
        natal_stars = [s for s in natal_ming.get("stars", []) if s in self.SHAPOLANG_STARS]
        
        # 检查大限命宫
        daxian_ming = daxian_palaces.get("命宫", {})
        daxian_stars = [s for s in daxian_ming.get("stars", []) if s in self.SHAPOLANG_STARS]
        
        # 检查流年命宫
        liunian_ming = liunian_palaces.get("命宫", {})
        liunian_stars = [s for s in liunian_ming.get("stars", []) if s in self.SHAPOLANG_STARS]
        
        # 三层都有杀破狼
        if natal_stars and daxian_stars and liunian_stars:
            all_stars = list(set(natal_stars + daxian_stars + liunian_stars))
            
            # 判断凶险程度
            # 如果三星都失陷，大凶
            risk_level = "高"
            for stars_list in [natal_stars, daxian_stars, liunian_stars]:
                for star in stars_list:
                    brightness = self._get_brightness(star, "命")  # 简化判断
                    if brightness in ["庙", "旺"]:
                        risk_level = "中"
            
            return ShapolangResult(
                pattern=ShapolangPattern.ZHU_LUO_SAN_XIAN,
                detected=True,
                stars_present=all_stars,
                palaces=["本命命宫", "大限命宫", "流年命宫"],
                description=f"竹罗三限: 本命、大限、流年都见{'、'.join(all_stars)}",
                effect="三层杀破狼重叠，人生重大变动关口",
                risk_level=risk_level,
                advice="此年宜静不宜动，谨慎决策，注意安全"
            )
        
        return None
    
    def _get_brightness(self, star: str, palace: str) -> str:
        """获取星曜亮度(简化版)"""
        # 实际应从 star_brightness 模块查询
        return "平"
    
    def analyze_star_combination(
        self, 
        star1: str, 
        star2: str,
        palace: str
    ) -> str:
        """
        分析两颗杀破狼星的组合效应
        
        Args:
            star1: 第一颗星
            star2: 第二颗星
            palace: 宫位
            
        Returns:
            组合效应描述
        """
        combinations = {
            ("七杀", "破军"): "七杀破军同宫，冲锋陷阵，开创力强但易孤克",
            ("七杀", "贪狼"): "七杀贪狼同宫，威权出众，善交际但多欲望",
            ("破军", "贪狼"): "破军贪狼同宫，破旧立新，变动极大",
        }
        
        key = tuple(sorted([star1, star2]))
        return combinations.get(key, f"{star1}与{star2}同宫")
    
    def get_shapolang_effect_by_palace(
        self, 
        star: str, 
        palace_name: str
    ) -> str:
        """
        获取杀破狼星在特定宫位的效应
        
        Args:
            star: 星曜名称
            palace_name: 宫位名称
            
        Returns:
            效应描述
        """
        effects = {
            "命宫": {
                "七杀": "性格刚强果断，有领导力，宜武职",
                "破军": "开创力强，破旧立新，人生多变动",
                "贪狼": "多才多艺，善于交际，欲望较强"
            },
            "兄弟宫": {
                "七杀": "兄弟缘薄，或有刑克",
                "破军": "兄弟关系多变动",
                "贪狼": "兄弟中有才艺出众者"
            },
            "夫妻宫": {
                "七杀": "配偶性格刚强，宜迟婚",
                "破军": "婚姻多波折，宜晚婚",
                "贪狼": "配偶多才多艺，感情丰富"
            },
            "财帛宫": {
                "七杀": "求财果断，宜风险性投资",
                "破军": "财运起伏大，破后得立",
                "贪狼": "财源多路，善于理财"
            },
            "官禄宫": {
                "七杀": "事业有成，宜武职、管理",
                "破军": "事业多变动，宜创业",
                "贪狼": "事业多才多艺，宜演艺"
            }
        }
        
        return effects.get(palace_name, {}).get(star, f"{star}在{palace_name}")
    
    def calculate_risk_score(
        self, 
        shapolang_results: List[ShapolangResult]
    ) -> int:
        """
        计算杀破狼风险分数
        
        Args:
            shapolang_results: 分析结果列表
            
        Returns:
            风险分数(0-100)，越高越凶险
        """
        base_score = 0
        
        for result in shapolang_results:
            if result.pattern == ShapolangPattern.ZHU_LUO_SAN_XIAN:
                base_score += 80
            elif result.pattern == ShapolangPattern.SHA_QI_CHONG_JU:
                base_score += 60
            elif result.pattern == ShapolangPattern.SAN_FANG:
                base_score += 40
            elif result.pattern == ShapolangPattern.MING_JU:
                base_score += 30
            
            # 根据风险等级调整
            if result.risk_level == "高":
                base_score += 10
        
        return min(100, base_score)


# 便捷函数
def analyze_shapolang_natal(natal_palaces: Dict[str, Dict[str, Any]]) -> List[ShapolangResult]:
    """
    便捷函数：分析本命盘杀破狼
    
    Args:
        natal_palaces: 本命十二宫
        
    Returns:
        分析结果列表
    """
    analyzer = ShapolangAnalyzer()
    return analyzer.analyze_natal_chart(natal_palaces)


def check_zhuluo_sanxian(
    natal_palaces: Dict[str, Dict[str, Any]],
    daxian_palaces: Dict[str, Dict[str, Any]],
    liunian_palaces: Dict[str, Dict[str, Any]]
) -> Optional[ShapolangResult]:
    """
    便捷函数：检查竹罗三限
    
    Args:
        natal_palaces: 本命盘
        daxian_palaces: 大限盘
        liunian_palaces: 流年盘
        
    Returns:
        如有竹罗三限，返回结果
    """
    analyzer = ShapolangAnalyzer()
    return analyzer.check_zhuluo_sanxian(natal_palaces, daxian_palaces, liunian_palaces)


__all__ = [
    'ShapolangAnalyzer',
    'ShapolangResult',
    'ShapolangPattern',
    'analyze_shapolang_natal',
    'check_zhuluo_sanxian'
]
