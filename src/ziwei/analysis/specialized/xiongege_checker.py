"""
XionggeChecker - 凶格识别器

识别七杀重逢、羊陀迭并、竹罗三限等凶格
原著依据：紫微斗数精成凶格章节
"""

from typing import List, Dict, Optional
from dataclasses import dataclass


@dataclass
class XionggeRecord:
    """凶格记录"""
    xiongge_type: str       # 凶格类型
    severity: str           # 严重程度
    description: str        # 描述
    affected_palaces: List[str]  # 影响宫位


class XionggeChecker:
    """
    凶格识别器
    
    识别大限、流年中的凶格
    """
    
    # 煞星
    SHA_STARS = ["擎羊", "陀罗", "火星", "铃星", "地空", "地劫"]
    
    # 四恶曜
    SI_E_YAO = ["七杀", "破军", "贪狼", "廉贞"]
    
    def __init__(self, natal_plate: Dict):
        """
        初始化凶格识别器
        
        Args:
            natal_plate: 本命盘
        """
        self.natal_plate = natal_plate
        self.natal_main_stars = self._extract_main_stars(natal_plate)
    
    def _extract_main_stars(self, plate: Dict) -> List[str]:
        """提取主星列表"""
        stars = []
        for palace_data in plate.get("palaces", {}).values():
            for star in palace_data.get("main_stars", []):
                stars.append(star.get("name", ""))
        return stars
    
    def check_qisha_chongfeng(self, liunian_palace: Dict, daxian_palace: Dict) -> Optional[XionggeRecord]:
        """
        检查七杀重逢
        
        定义：七杀在本命、大限、流年都出现
        """
        # 检查本命是否有七杀
        if "七杀" not in self.natal_main_stars:
            return None
        
        # 检查流年和大限
        liunian_stars = [s.get("name", "") for s in liunian_palace.get("main_stars", [])]
        daxian_stars = [s.get("name", "") for s in daxian_palace.get("main_stars", [])]
        
        if "七杀" in liunian_stars and "七杀" in daxian_stars:
            return XionggeRecord(
                xiongge_type="七杀重逢",
                severity="高",
                description="七杀在本命、大限、流年都出现，主血光、官非",
                affected_palaces=[]
            )
        return None
    
    def check_yangtuo_diebing(self, natal_sha: List[str], liunian_sha: List[str]) -> Optional[XionggeRecord]:
        """
        检查羊陀迭并
        
        定义：原局有羊陀，流年又见羊陀
        """
        has_qingyang_natal = "擎羊" in natal_sha
        has_tuoluo_natal = "陀罗" in natal_sha
        
        has_qingyang_liunian = "擎羊" in liunian_sha
        has_tuoluo_liunian = "陀罗" in liunian_sha
        
        # 原局和流年都有擎羊或陀罗
        if (has_qingyang_natal and has_qingyang_liunian) or (has_tuoluo_natal and has_tuoluo_liunian):
            return XionggeRecord(
                xiongge_type="羊陀迭并",
                severity="高",
                description="擎羊陀罗叠见，主灾厄、刑伤",
                affected_palaces=[]
            )
        return None
    
    def check_zhuluo_sanxian(self, daxian_stars: List[str], liunian_stars: List[str]) -> Optional[XionggeRecord]:
        """
        检查竹罗三限
        
        定义：杀破狼在本命、大限、流年都出现
        """
        shapolang = ["七杀", "破军", "贪狼"]
        
        # 检查本命
        natal_has = any(s in self.natal_main_stars for s in shapolang)
        daxian_has = any(s in daxian_stars for s in shapolang)
        liunian_has = any(s in liunian_stars for s in shapolang)
        
        if natal_has and daxian_has and liunian_has:
            return XionggeRecord(
                xiongge_type="竹罗三限",
                severity="极高",
                description="杀破狼三层都出现，主大变动、大灾厄",
                affected_palaces=[]
            )
        return None
    
    def analyze_liunian(self, liunian_palace: Dict, daxian_palace: Dict, 
                        liunian_sha: List[str]) -> List[XionggeRecord]:
        """
        分析流年凶格
        
        Args:
            liunian_palace: 流年宫位
            daxian_palace: 大限宫位
            liunian_sha: 流年煞星
            
        Returns:
            凶格记录列表
        """
        records = []
        
        # 提取原局煞星
        natal_sha = []
        for palace_data in self.natal_plate.get("palaces", {}).values():
            for star in palace_data.get("sha_stars", []):
                natal_sha.append(star.get("name", ""))
        
        daxian_stars = [s.get("name", "") for s in daxian_palace.get("main_stars", [])]
        liunian_stars = [s.get("name", "") for s in liunian_palace.get("main_stars", [])]
        
        # 检查各种凶格
        if record := self.check_qisha_chongfeng(liunian_palace, daxian_palace):
            records.append(record)
        
        if record := self.check_yangtuo_diebing(natal_sha, liunian_sha):
            records.append(record)
        
        if record := self.check_zhuluo_sanxian(daxian_stars, liunian_stars):
            records.append(record)
        
        return records


if __name__ == "__main__":
    sample_plate = {
        "palaces": {
            "子": {"main_stars": [{"name": "七杀"}], "sha_stars": [{"name": "擎羊"}]}
        }
    }
    
    checker = XionggeChecker(sample_plate)
    print("凶格识别器初始化完成")
