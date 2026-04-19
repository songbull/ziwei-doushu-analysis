"""
SanfangSizhengAnalyzer - 三方四正分析器

分析三方（三合）和四正（对冲）宫位关系
原著依据：紫微斗数精成三方四正章节
"""

from typing import List, Dict, Tuple
from dataclasses import dataclass


@dataclass
class PalaceRelation:
    """宫位关系"""
    target_palace: str      # 目标宫位地支
    relation_type: str       # "三方" 或 "四正"
    stars: List[str]         # 该宫位的主星
    influence: str           # 影响描述


class SanfangSizhengAnalyzer:
    """
    三方四正分析器
    
    三方：三合地支（如子午卯酉）
    四正：对冲地支（如子午）
    """
    
    # 地支
    DIZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
    
    # 三合表（三方）
    SANFANG = {
        "申": ["子", "辰"],
        "子": ["辰", "申"],
        "辰": ["申", "子"],
        "巳": ["酉", "丑"],
        "酉": ["丑", "巳"],
        "丑": ["巳", "酉"],
        "寅": ["午", "戌"],
        "午": ["戌", "寅"],
        "戌": ["寅", "午"],
        "亥": ["卯", "未"],
        "卯": ["未", "亥"],
        "未": ["亥", "卯"]
    }
    
    # 四正（六冲）
    SIZHENG = {
        "子": "午", "午": "子",
        "丑": "未", "未": "丑",
        "寅": "申", "申": "寅",
        "卯": "酉", "酉": "卯",
        "辰": "戌", "戌": "辰",
        "巳": "亥", "亥": "巳"
    }
    
    def __init__(self, natal_plate: Dict):
        """
        初始化三方四正分析器
        
        Args:
            natal_plate: 本命盘数据
        """
        self.natal_plate = natal_plate
    
    def get_sanfang(self, palace_dizhi: str) -> List[str]:
        """
        获取某宫位的三方宫位
        
        Args:
            palace_dizhi: 宫位地支
            
        Returns:
            三方宫位列表
        """
        return self.SANFANG.get(palace_dizhi, [])
    
    def get_sizheng(self, palace_dizhi: str) -> str:
        """
        获取某宫位的四正（对冲）宫位
        
        Args:
            palace_dizhi: 宫位地支
            
        Returns:
            四正宫位
        """
        return self.SIZHENG.get(palace_dizhi, "")
    
    def analyze_palace_relations(self, palace_dizhi: str) -> Dict:
        """
        分析某宫位的三方四正关系
        
        Args:
            palace_dizhi: 宫位地支
            
        Returns:
            包含三方四正分析结果的字典
        """
        # 获取三方宫位
        sanfang_dizhis = self.get_sanfang(palace_dizhi)
        sanfang_relations = []
        
        for dz in sanfang_dizhis:
            palace_data = self.natal_plate.get("palaces", {}).get(dz, {})
            main_stars = [s.get("name", "") for s in palace_data.get("main_stars", [])]
            
            relation = PalaceRelation(
                target_palace=dz,
                relation_type="三方",
                stars=main_stars,
                influence=f"{dz}宫主星: {', '.join(main_stars) if main_stars else '无'}"
            )
            sanfang_relations.append(relation)
        
        # 获取四正宫位
        sizheng_dizhi = self.get_sizheng(palace_dizhi)
        sizheng_palace = self.natal_plate.get("palaces", {}).get(sizheng_dizhi, {})
        sizheng_stars = [s.get("name", "") for s in sizheng_palace.get("main_stars", [])]
        
        sizheng_relation = PalaceRelation(
            target_palace=sizheng_dizhi,
            relation_type="四正",
            stars=sizheng_stars,
            influence=f"{sizheng_dizhi}宫主星: {', '.join(sizheng_stars) if sizheng_stars else '无'}"
        )
        
        return {
            "source_palace": palace_dizhi,
            "sanfang": [
                {
                    "palace": r.target_palace,
                    "stars": r.stars,
                    "influence": r.influence
                }
                for r in sanfang_relations
            ],
            "sizheng": {
                "palace": sizheng_relation.target_palace,
                "stars": sizheng_relation.stars,
                "influence": sizheng_relation.influence
            },
            "all_related": sanfang_dizhis + [sizheng_dizhi]  # 三方四正所有宫位
        }
    
    def check_star_influence(self, palace_dizhi: str, target_star: str) -> bool:
        """
        检查某星是否在本宫或三方四正
        
        Args:
            palace_dizhi: 本宫地支
            target_star: 目标星曜
            
        Returns:
            是否存在
        """
        # 检查本宫
        palace_data = self.natal_plate.get("palaces", {}).get(palace_dizhi, {})
        main_stars = [s.get("name", "") for s in palace_data.get("main_stars", [])]
        if target_star in main_stars:
            return True
        
        # 检查三方
        relations = self.analyze_palace_relations(palace_dizhi)
        for sanfang in relations["sanfang"]:
            if target_star in sanfang["stars"]:
                return True
        
        # 检查四正
        if target_star in relations["sizheng"]["stars"]:
            return True
        
        return False


if __name__ == "__main__":
    # 测试
    sample_plate = {
        "palaces": {
            "子": {"main_stars": [{"name": "紫微"}]},
            "辰": {"main_stars": [{"name": "天府"}]},
            "申": {"main_stars": [{"name": "七杀"}]},
            "午": {"main_stars": [{"name": "太阳"}]}
        }
    }
    
    analyzer = SanfangSizhengAnalyzer(sample_plate)
    result = analyzer.analyze_palace_relations("子")
    print(f"子宫三方: {[s['palace'] for s in result['sanfang']]}")
    print(f"子宫四正: {result['sizheng']['palace']}")
