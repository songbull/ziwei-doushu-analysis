"""
FocalAnalyzer - 焦点问题分析器

分析命盘中的病点、药点、致病点、致吉点

原著依据:
- 病点: 重病宫位中的问题星曜组合
- 药点: 可以治疗病点的宫位
- 致病点: 使主星化忌的天干
- 致吉点: 与致病点六合/三合的天干
"""

from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, field


@dataclass
class FocalPoint:
    """焦点问题"""
    palace_dizhi: str           # 宫位地支
    palace_name: str          # 宫位名称
    point_type: str           # "病点" 或 "药点"
    description: str            # 描述
    stars: List[str] = field(default_factory=list)  # 相关星曜
    severity: str = "中"       # 严重程度: 高/中/低


@dataclass
class BingdianInfo:
    """病点信息"""
    palace_dizhi: str
    palace_name: str
    main_star: str              # 主星
    brightness: str             # 亮度
    sha_stars: List[str]        # 煞星
    description: str


@dataclass
class ZhibingdianInfo:
    """致病点信息"""
    tiangan: str                # 天干
    palace_dizhi: str           # 所在宫位
    hua_ji_star: str            # 化忌星
    affected_palaces: List[str] # 影响的宫位


class FocalAnalyzer:
    """
    焦点问题分析器
    
    识别命盘中的病点、药点、致病点、致吉点
    """
    
    # 地支
    DIZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
    
    # 天干
    TIANGAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
    
    # 化忌表（天干→化忌星）
    HUA_JI = {
        "甲": "太阳",
        "乙": "太阴",
        "丙": "廉贞",
        "丁": "巨门",
        "戊": "天机",
        "己": "文曲",
        "庚": "天同",
        "辛": "文昌",
        "壬": "武曲",
        "癸": "贪狼"
    }
    
    # 六合表
    LIUHE = {
        "子": "丑", "丑": "子",
        "寅": "亥", "亥": "寅",
        "卯": "戌", "戌": "卯",
        "辰": "酉", "酉": "辰",
        "巳": "申", "申": "巳",
        "午": "未", "未": "午"
    }
    
    # 三合表
    SANHE = {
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
    
    # 亮度等级（数值越低越差）
    BRIGHTNESS_LEVELS = {
        "庙": 3,    # 最旺
        "旺": 2,
        "得地": 1,
        "利": 0,
        "平": -1,
        "不": -2,
        "陷": -3    # 最弱
    }
    
    def __init__(self, natal_plate: Dict):
        """
        初始化焦点分析器
        
        Args:
            natal_plate: 本命盘数据
        """
        self.natal_plate = natal_plate
        self.bingdian_list: List[BingdianInfo] = []
        self.yaodian_list: List[FocalPoint] = []
        self.zhibingdian_list: List[ZhibingdianInfo] = []
        self.zhijidian_list: List[Dict] = []
    
    def find_bingdian(self) -> List[BingdianInfo]:
        """
        查找病点
        
        定义: 重病宫位中主星失陷且有煞星的宫位
        
        Returns:
            病点列表
        """
        self.bingdian_list = []
        
        for palace_dizhi, palace_data in self.natal_plate.get("palaces", {}).items():
            # 检查主星亮度
            main_stars = palace_data.get("main_stars", [])
            sha_stars = palace_data.get("sha_stars", [])
            
            has_severe_star = False
            affected_main_star = None
            
            for star in main_stars:
                brightness = star.get("brightness", "平")
                brightness_level = self.BRIGHTNESS_LEVELS.get(brightness, 0)
                
                # 亮度为"不"或"陷"视为重病
                if brightness_level <= -2:
                    has_severe_star = True
                    affected_main_star = star.get("name", "")
                    break
            
            # 如果有失陷主星且有煞星，则为病点
            if has_severe_star and sha_stars:
                bingdian = BingdianInfo(
                    palace_dizhi=palace_dizhi,
                    palace_name=palace_data.get("name", ""),
                    main_star=affected_main_star,
                    brightness="失陷",
                    sha_stars=[s.get("name", "") for s in sha_stars],
                    description=f"{palace_data.get('name', '')}主星{affected_main_star}失陷，遇{len(sha_stars)}煞"
                )
                self.bingdian_list.append(bingdian)
        
        return self.bingdian_list
    
    def find_yaodian(self) -> List[FocalPoint]:
        """
        查找药点
        
        定义: 庙旺宫位且吉星集中的宫位，可以治疗病点
        
        Returns:
            药点列表
        """
        self.yaodian_list = []
        
        for palace_dizhi, palace_data in self.natal_plate.get("palaces", {}).items():
            main_stars = palace_data.get("main_stars", [])
            ji_stars = palace_data.get("ji_stars", [])  # 吉星
            
            has_strong_star = False
            strong_star_name = None
            
            for star in main_stars:
                brightness = star.get("brightness", "平")
                brightness_level = self.BRIGHTNESS_LEVELS.get(brightness, 0)
                
                # 亮度为"庙"或"旺"视为强旺
                if brightness_level >= 2:
                    has_strong_star = True
                    strong_star_name = star.get("name", "")
                    break
            
            # 如果有庙旺主星且有吉星，则为药点
            if has_strong_star and len(ji_stars) >= 2:
                yaodian = FocalPoint(
                    palace_dizhi=palace_dizhi,
                    palace_name=palace_data.get("name", ""),
                    point_type="药点",
                    description=f"{palace_data.get('name', '')}主星{strong_star_name}庙旺，吉星汇聚",
                    stars=[star.get("name", "") for star in main_stars + ji_stars],
                    severity="高" if len(ji_stars) >= 3 else "中"
                )
                self.yaodian_list.append(yaodian)
        
        return self.yaodian_list
    
    def find_zhibingdian(self) -> List[ZhibingdianInfo]:
        """
        查找致病点
        
        定义: 使重病宫位主星化忌的天干所在宫位
        
        Returns:
            致病点列表
        """
        self.zhibingdian_list = []
        
        # 获取命盘中各宫位的年干
        for palace_dizhi, palace_data in self.natal_plate.get("palaces", {}).items():
            tiangan = palace_data.get("year_gan", "")
            
            if not tiangan:
                continue
            
            # 该天干化忌的星
            hua_ji_star = self.HUA_JI.get(tiangan, "")
            
            # 检查是否有病点的主星被化忌
            affected_palaces = []
            for bingdian in self.bingdian_list:
                if bingdian.main_star == hua_ji_star:
                    affected_palaces.append(bingdian.palace_dizhi)
            
            if affected_palaces:
                zhibingdian = ZhibingdianInfo(
                    tiangan=tiangan,
                    palace_dizhi=palace_dizhi,
                    hua_ji_star=hua_ji_star,
                    affected_palaces=affected_palaces
                )
                self.zhibingdian_list.append(zhibingdian)
        
        return self.zhibingdian_list
    
    def find_zhijidian(self) -> List[Dict]:
        """
        查找致吉点
        
        定义: 与致病点形成六合或三合关系的天干所在宫位
        
        Returns:
            致吉点列表
        """
        self.zhijidian_list = []
        
        for zhibingdian in self.zhibingdian_list:
            zhibing_dizhi = zhibingdian.palace_dizhi
            
            # 查找六合宫位
            liuhe_dizhi = self.LIUHE.get(zhibing_dizhi)
            if liuhe_dizhi:
                # 获取该宫位的数据
                liuhe_palace = self.natal_plate.get("palaces", {}).get(liuhe_dizhi, {})
                liuhe_gan = liuhe_palace.get("year_gan", "")
                
                if liuhe_gan:
                    self.zhijidian_list.append({
                        "type": "六合",
                        "from_palace": zhibing_dizhi,
                        "to_palace": liuhe_dizhi,
                        "tiangan": liuhe_gan,
                        "description": f"{zhibing_dizhi}宫与{liuhe_dizhi}宫六合，可化解{zhibingdian.tiangan}宫化忌"
                    })
            
            # 查找三合宫位
            sanhe_dizhis = self.SANHE.get(zhibing_dizhi, [])
            for sanhe_dizhi in sanhe_dizhis:
                sanhe_palace = self.natal_plate.get("palaces", {}).get(sanhe_dizhi, {})
                sanhe_gan = sanhe_palace.get("year_gan", "")
                
                if sanhe_gan:
                    self.zhijidian_list.append({
                        "type": "三合",
                        "from_palace": zhibing_dizhi,
                        "to_palace": sanhe_dizhi,
                        "tiangan": sanhe_gan,
                        "description": f"{zhibing_dizhi}宫与{sanhe_dizhi}宫三合，可化解{zhibingdian.tiangan}宫化忌"
                    })
        
        return self.zhijidian_list
    
    def analyze_all(self) -> Dict:
        """
        执行完整焦点分析
        
        Returns:
            包含所有焦点的字典
        """
        return {
            "bingdian": self.find_bingdian(),
            "yaodian": self.find_yaodian(),
            "zhibingdian": self.find_zhibingdian(),
            "zhijidian": self.find_zhijidian(),
            "summary": self._generate_summary()
        }
    
    def _generate_summary(self) -> str:
        """生成焦点分析摘要"""
        summary_parts = []
        
        if self.bingdian_list:
            summary_parts.append(f"发现{len(self.bingdian_list)}个病点")
        
        if self.yaodian_list:
            summary_parts.append(f"发现{len(self.yaodian_list)}个药点")
        
        if self.zhibingdian_list:
            summary_parts.append(f"发现{len(self.zhibingdian_list)}个致病点")
        
        if self.zhijidian_list:
            summary_parts.append(f"发现{len(self.zhijidian_list)}个致吉点")
        
        return "；".join(summary_parts) if summary_parts else "无明显焦点问题"


# 测试代码
if __name__ == "__main__":
    # 示例命盘数据
    sample_plate = {
        "palaces": {
            "子": {
                "name": "命宫",
                "main_stars": [{"name": "紫微", "brightness": "庙"}],
                "ji_stars": [{"name": "左辅"}, {"name": "右弼"}, {"name": "天魁"}],
                "sha_stars": [],
                "year_gan": "甲"
            },
            "午": {
                "name": "迁移宫",
                "main_stars": [{"name": "七杀", "brightness": "陷"}],
                "ji_stars": [],
                "sha_stars": [{"name": "擎羊"}, {"name": "陀罗"}],
                "year_gan": "庚"
            }
        }
    }
    
    analyzer = FocalAnalyzer(sample_plate)
    result = analyzer.analyze_all()
    
    print("病点:", len(result["bingdian"]))
    print("药点:", len(result["yaodian"]))
    print("摘要:", result["summary"])
