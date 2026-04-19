"""
SpecialPalaceAnalyzer - 特殊宫位分析器

分析四马之地、四库之地、四败之地、天罗地网等特殊宫位性质

原著依据: 《紫微斗数精成》第467-469行, 第110-120行

特殊宫位:
1. 四马之地(寅申巳亥): 主辛劳、离乡背井
2. 四库之地(辰戌丑未): 主孤独、刑克、游移
3. 四败之地(子午卯酉): 主风流、桃花、飘荡
4. 天罗地网(辰戌宫): 主困顿、艰难
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum


class SpecialPalaceType(Enum):
    """特殊宫位类型"""
    SI_MA = "四马之地"
    SI_KU = "四库之地"
    SI_BAI = "四败之地"
    TIAN_LUO = "天罗"
    DI_WANG = "地网"
    NONE = "普通宫位"


@dataclass
class SpecialPalaceResult:
    """特殊宫位分析结果"""
    palace_dizhi: str               # 宫位地支
    palace_name: str               # 宫位名称
    special_type: SpecialPalaceType  # 特殊类型
    description: str               # 性质描述
    effect_on_ming: str            # 对命主的影响
    suitable_for: List[str]        # 适合的事项
    unsuitable_for: List[str]      # 不适合的事项
    stars_effect: str              # 主星在此的效果
    advice: str                    # 建议


class SpecialPalaceAnalyzer:
    """
    特殊宫位分析器
    
    分析命盘中特殊宫位的性质和影响
    """
    
    # 四马之地 - 寅申巳亥
    SI_MA_ZHI = ["寅", "申", "巳", "亥"]
    
    # 四库之地 - 辰戌丑未
    SI_KU_ZHI = ["辰", "戌", "丑", "未"]
    
    # 四败之地 - 子午卯酉
    SI_BAI_ZHI = ["子", "午", "卯", "酉"]
    
    # 天罗地网
    TIAN_LUO = "辰"  # 天罗
    DI_WANG = "戌"   # 地网
    
    # 宫位特性详细描述
    PALACE_CHARACTERISTICS = {
        "四马之地": {
            "基本性质": "主辛劳、动迁、奔波",
            "正面特质": ["适应力强", "善于交际", "见多识广", "行动力强"],
            "负面特质": ["辛劳", "离乡背井", "居无定所", "漂泊"],
            "适合行业": ["外交", "贸易", "运输", "旅游", "跨国业务"],
            "不适合": ["守业", "固定工作", "安坐家中"],
            "主星效果": {
                "紫微": "紫徽在外，威权四方",
                "天机": "天机在外，变动中求发展",
                "太阳": "太阳在外，宜向外发展",
                "武曲": "武曲在外，财运在外乡",
                "天同": "天同在外，福气在远方",
                "廉贞": "廉贞在外，事业有成",
            }
        },
        "四库之地": {
            "基本性质": "主孤独、刑克、收藏、积蓄",
            "正面特质": ["收藏", "积蓄", "稳重", "有始有终"],
            "负面特质": ["孤独", "刑克", "游移不定", "反复"],
            "适合行业": ["仓储", "金融", "档案管理", "研究工作"],
            "不适合": ["开创", "社交频繁的工作"],
            "主星效果": {
                "紫微": "紫微入库，收敛威权",
                "天府": "天府入库，财库充盈",
                "天相": "天相入库，印绶有力",
                "天梁": "天梁入库，荫庇有力",
            }
        },
        "四败之地": {
            "基本性质": "主桃花、风流、酒色、飘荡",
            "正面特质": ["多才多艺", "有魅力", "善于交际", "生活丰富"],
            "负面特质": ["风流", "酒色", "飘荡", "奢侈"],
            "适合行业": ["演艺", "娱乐", "餐饮", "服务业", "艺术创作"],
            "不适合": ["需要定力的工作", "金融投资"],
            "主星效果": {
                "贪狼": "贪狼在桃花地，桃花最旺",
                "廉贞": "廉贞在桃花地，次桃花",
                "太阴": "太阴在桃花地，感情丰富",
                "天同": "天同在桃花地，享乐",
            }
        },
        "天罗": {
            "基本性质": "主困顿、艰难、男忌",
            "描述": "辰宫为天罗，男性居此多困顿",
            "适合": ["坚韧不拔的工作", "需要耐心的工作"],
            "不宜": ["急功近利", "投机取巧"],
        },
        "地网": {
            "基本性质": "主困顿、艰难、女忌",
            "描述": "戌宫为地网，女性居此多困顿",
            "适合": ["稳定工作", "守成"],
            "不宜": ["冒险", "变动太大"],
        }
    }
    
    def analyze_palace(
        self, 
        palace_dizhi: str,
        palace_name: str = ""
    ) -> SpecialPalaceResult:
        """
        分析单个宫位的特殊性质
        
        Args:
            palace_dizhi: 宫位地支
            palace_name: 宫位名称
            
        Returns:
            分析结果
        """
        # 判断宫位类型
        if palace_dizhi in self.SI_MA_ZHI:
            return self._analyze_si_ma(palace_dizhi, palace_name)
        elif palace_dizhi in self.SI_KU_ZHI:
            return self._analyze_si_ku(palace_dizhi, palace_name)
        elif palace_dizhi in self.SI_BAI_ZHI:
            return self._analyze_si_bai(palace_dizhi, palace_name)
        elif palace_dizhi == self.TIAN_LUO:
            return self._analyze_tian_luo(palace_name)
        elif palace_dizhi == self.DI_WANG:
            return self._analyze_di_wang(palace_name)
        
        return SpecialPalaceResult(
            palace_dizhi=palace_dizhi,
            palace_name=palace_name,
            special_type=SpecialPalaceType.NONE,
            description="普通宫位，无特殊性质",
            effect_on_ming="无特殊影响",
            suitable_for=[],
            unsuitable_for=[],
            stars_effect="按星曜本义分析",
            advice="正常发挥"
        )
    
    def _analyze_si_ma(self, dizhi: str, palace_name: str) -> SpecialPalaceResult:
        """分析四马之地"""
        char = self.PALACE_CHARACTERISTICS["四马之地"]
        
        return SpecialPalaceResult(
            palace_dizhi=dizhi,
            palace_name=palace_name,
            special_type=SpecialPalaceType.SI_MA,
            description=f"{dizhi}为四马之地，{char['基本性质']}",
            effect_on_ming="主奔波劳碌，宜动不宜静，离乡发展反吉",
            suitable_for=char["适合行业"],
            unsuitable_for=char["不适合"],
            stars_effect="主星在此多主在外发展",
            advice="宜从事需要奔波的工作，或外乡发展"
        )
    
    def _analyze_si_ku(self, dizhi: str, palace_name: str) -> SpecialPalaceResult:
        """分析四库之地"""
        char = self.PALACE_CHARACTERISTICS["四库之地"]
        
        return SpecialPalaceResult(
            palace_dizhi=dizhi,
            palace_name=palace_name,
            special_type=SpecialPalaceType.SI_KU,
            description=f"{dizhi}为四库之地，{char['基本性质']}",
            effect_on_ming="主孤独、刑克，但宜积蓄、收藏",
            suitable_for=char["适合行业"],
            unsuitable_for=char["不适合"],
            stars_effect="主星在此多主收敛、积蓄",
            advice="宜守成，不宜开创，注意人际关系"
        )
    
    def _analyze_si_bai(self, dizhi: str, palace_name: str) -> SpecialPalaceResult:
        """分析四败之地"""
        char = self.PALACE_CHARACTERISTICS["四败之地"]
        
        return SpecialPalaceResult(
            palace_dizhi=dizhi,
            palace_name=palace_name,
            special_type=SpecialPalaceType.SI_BAI,
            description=f"{dizhi}为四败之地，{char['基本性质']}",
            effect_on_ming="主风流、酒色、生活丰富",
            suitable_for=char["适合行业"],
            unsuitable_for=char["不适合"],
            stars_effect="桃花星在此更旺",
            advice="注意节制，善用艺术才华"
        )
    
    def _analyze_tian_luo(self, palace_name: str) -> SpecialPalaceResult:
        """分析天罗"""
        char = self.PALACE_CHARACTERISTICS["天罗"]
        
        return SpecialPalaceResult(
            palace_dizhi="辰",
            palace_name=palace_name,
            special_type=SpecialPalaceType.TIAN_LUO,
            description=char["描述"],
            effect_on_ming="男性居此多困顿，宜耐心突破",
            suitable_for=char["适合"],
            unsuitable_for=char["不宜"],
            stars_effect="主星陷地则凶，庙旺可解",
            advice="宜稳健行事，不宜冒进"
        )
    
    def _analyze_di_wang(self, palace_name: str) -> SpecialPalaceResult:
        """分析地网"""
        char = self.PALACE_CHARACTERISTICS["地网"]
        
        return SpecialPalaceResult(
            palace_dizhi="戌",
            palace_name=palace_name,
            special_type=SpecialPalaceType.DI_WANG,
            description=char["描述"],
            effect_on_ming="女性居此多困顿，宜守成",
            suitable_for=char["适合"],
            unsuitable_for=char["不宜"],
            stars_effect="主星陷地则凶，庙旺可解",
            advice="宜守不宜攻，注意保护自己"
        )
    
    def analyze_ming_palace(self, ming_palace: Dict[str, Any]) -> SpecialPalaceResult:
        """
        分析命宫的特殊性质
        
        Args:
            ming_palace: 命宫信息
            
        Returns:
            分析结果
        """
        dizhi = ming_palace.get("dizhi", "")
        return self.analyze_palace(dizhi, "命宫")
    
    def get_palace_nature_summary(self, dizhi: str) -> str:
        """
        获取宫位性质简要描述
        
        Args:
            dizhi: 地支
            
        Returns:
            简要描述
        """
        if dizhi in self.SI_MA_ZHI:
            return f"{dizhi}为四马之地，主辛劳、动迁"
        elif dizhi in self.SI_KU_ZHI:
            return f"{dizhi}为四库之地，主孤独、收藏"
        elif dizhi in self.SI_BAI_ZHI:
            return f"{dizhi}为四败之地，主桃花、风流"
        elif dizhi == self.TIAN_LUO:
            return "辰为天罗，主困顿，男忌"
        elif dizhi == self.DI_WANG:
            return "戌为地网，主困顿，女忌"
        return "普通宫位"
    
    def check_tianluo_diwan(
        self, 
        palace_dizhi: str,
        gender: str = "男"
    ) -> Dict[str, Any]:
        """
        检查天罗地网影响
        
        Args:
            palace_dizhi: 宫位地支
            gender: 性别
            
        Returns:
            检查结果
        """
        if palace_dizhi == self.TIAN_LUO:
            return {
                "is_tianluo_diwan": True,
                "type": "天罗",
                "effect": "主困顿艰难",
                "gender_warning": "男" if gender == "男" else None,
                "advice": "宜稳健行事，不宜冒进"
            }
        elif palace_dizhi == self.DI_WANG:
            return {
                "is_tianluo_diwan": True,
                "type": "地网",
                "effect": "主困顿艰难",
                "gender_warning": "女" if gender == "女" else None,
                "advice": "宜守不宜攻，注意保护自己"
            }
        
        return {"is_tianluo_diwan": False}


# 便捷函数
def analyze_palace_nature(palace_dizhi: str, palace_name: str = "") -> SpecialPalaceResult:
    """
    便捷函数：分析宫位性质
    
    Args:
        palace_dizhi: 宫位地支
        palace_name: 宫位名称
        
    Returns:
        分析结果
    """
    analyzer = SpecialPalaceAnalyzer()
    return analyzer.analyze_palace(palace_dizhi, palace_name)


def get_nature_summary(dizhi: str) -> str:
    """
    便捷函数：获取宫位性质摘要
    
    Args:
        dizhi: 地支
        
    Returns:
        摘要
    """
    analyzer = SpecialPalaceAnalyzer()
    return analyzer.get_palace_nature_summary(dizhi)


__all__ = [
    'SpecialPalaceAnalyzer',
    'SpecialPalaceResult',
    'SpecialPalaceType',
    'analyze_palace_nature',
    'get_nature_summary'
]
