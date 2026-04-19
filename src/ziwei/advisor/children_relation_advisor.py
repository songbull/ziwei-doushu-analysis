"""
ChildrenRelationAdvisor - 子女关系化解

为克子女者提供化解建议
原著依据：《紫微斗数精成》第十六章方法7（第7157行）

核心原则：
- 克子女者可认义父义母
- 子女可寄养或分离
- 通过化解减轻刑克
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum


class ChildrenStrategy(Enum):
    """子女化解策略"""
    ADOPTIVE_PARENTS = "认义父母"
    FOSTER_CARE = "寄养他处"
    SEPARATE_LIVING = "分离居住"
    DELAY_BIRTH = "推迟生育"
    MERIT_ACCUMULATION = "积德化解"
    NORMAL = "正常养育"


@dataclass
class ChildrenRelationResult:
    """子女关系分析结果"""
    has_clash: bool                    # 是否克子女
    clash_level: str                    # 刑克程度
    affected_palace: str                # 影响宫位
    clash_stars: List[str]              # 刑克星曜
    recommended_strategy: ChildrenStrategy  # 推荐策略
    methods: List[str]                  # 具体方法
    timing_advice: str                  # 生育时机建议
    parenting_guidelines: List[str]     # 养育指导


class ChildrenRelationAdvisor:
    """
    子女关系化解建议器
    
    分析命盘与子女关系，提供化解建议
    """
    
    # 克子女星曜
    CLASH_STARS = [
        "擎羊", "陀罗", "火星", "铃星",  # 四煞
        "地空", "地劫",                     # 空劫
        "七杀", "破军",                     # 将星
        "天刑", "天虚", "天哭"              # 刑耗
    ]
    
    # 子女宫相关
    ZI_NV_PALACE = "子女宫"
    
    # 六合属相（用于认干亲）
    LIUHE = {
        "子": "丑", "丑": "子",
        "寅": "亥", "亥": "寅",
        "卯": "戌", "戌": "卯",
        "辰": "酉", "酉": "辰",
        "巳": "申", "申": "巳",
        "午": "未", "未": "午"
    }
    
    def __init__(self):
        pass
    
    def analyze_children_relation(
        self,
        natal_plate: Dict[str, Any],
        gender: str,
        has_children: bool = False
    ) -> ChildrenRelationResult:
        """
        分析子女关系
        
        Args:
            natal_plate: 本命盘
            gender: 性别
            has_children: 是否已有子女
            
        Returns:
            ChildrenRelationResult 分析结果
        """
        # 检查子女宫
        zinv_palace = natal_plate.get(self.ZI_NV_PALACE, {})
        zinv_stars = zinv_palace.get("星曜", [])
        zinv_sha = zinv_palace.get("煞星", [])
        zinv_dizhi = zinv_palace.get("地支", "")
        
        # 检测刑克
        clash_stars = self._detect_clash(zinv_stars + zinv_sha)
        has_clash = len(clash_stars) > 0
        
        # 评估程度
        clash_level = self._assess_clash_level(clash_stars, zinv_palace)
        
        # 确定策略
        strategy = self._determine_strategy(clash_level, has_children)
        
        # 具体方法
        methods = self._generate_methods(
            strategy, clash_stars, zinv_dizhi, gender
        )
        
        # 时机建议
        timing = self._timing_advice(clash_level, has_children)
        
        # 养育指导
        guidelines = self._parenting_guidelines(clash_level, clash_stars)
        
        return ChildrenRelationResult(
            has_clash=has_clash,
            clash_level=clash_level,
            affected_palace=self.ZI_NV_PALACE,
            clash_stars=clash_stars,
            recommended_strategy=strategy,
            methods=methods,
            timing_advice=timing,
            parenting_guidelines=guidelines
        )
    
    def _detect_clash(self, stars: List[str]) -> List[str]:
        """检测刑克星"""
        return [s for s in stars if s in self.CLASH_STARS]
    
    def _assess_clash_level(
        self,
        clash_stars: List[str],
        palace_info: Dict
    ) -> str:
        """评估刑克程度"""
        star_count = len(clash_stars)
        sha_count = len(palace_info.get("煞星", []))
        
        # 检查主星亮度
        has_fallen_major = False
        main_stars = palace_info.get("主星", [])
        for star in main_stars:
            brightness = palace_info.get("亮度", "")
            if brightness in ["陷", "不得地"]:
                has_fallen_major = True
        
        if star_count >= 3 or (star_count >= 2 and has_fallen_major):
            return "重"
        elif star_count >= 2 or sha_count >= 1:
            return "中"
        elif star_count >= 1:
            return "轻"
        else:
            return "无"
    
    def _determine_strategy(
        self,
        clash_level: str,
        has_children: bool
    ) -> ChildrenStrategy:
        """确定策略"""
        if clash_level == "重":
            if has_children:
                return ChildrenStrategy.FOSTER_CARE
            else:
                return ChildrenStrategy.DELAY_BIRTH
        elif clash_level == "中":
            if has_children:
                return ChildrenStrategy.MERIT_ACCUMULATION
            else:
                return ChildrenStrategy.ADOPTIVE_PARENTS
        elif clash_level == "轻":
            return ChildrenStrategy.MERIT_ACCUMULATION
        else:
            return ChildrenStrategy.NORMAL
    
    def _generate_methods(
        self,
        strategy: ChildrenStrategy,
        clash_stars: List[str],
        palace_dizhi: str,
        gender: str
    ) -> List[str]:
        """生成具体方法"""
        methods = []
        
        if strategy == ChildrenStrategy.ADOPTIVE_PARENTS:
            # 认义父母
            liuhe = self.LIUHE.get(palace_dizhi, "")
            zodiac = self._dizhi_to_zodiac(liuhe)
            methods.append(f"为子女认{liuhe}宫({zodiac}年)属相的义父母")
            methods.append("义父母宜善良有德，家境稳定")
            methods.append("通过仪式正式认亲")
            
        elif strategy == ChildrenStrategy.FOSTER_CARE:
            methods.append("子女可寄养在亲戚家")
            methods.append("或由祖父母照顾")
            methods.append("定期探望，保持感情")
            
        elif strategy == ChildrenStrategy.SEPARATE_LIVING:
            methods.append("子女住校或独立房间")
            methods.append("保持适当距离")
            methods.append("多电话关心")
            
        elif strategy == ChildrenStrategy.DELAY_BIRTH:
            methods.append("建议晚育，等运势好转")
            methods.append("选择吉年生育")
            methods.append("孕前调理身体")
            
        elif strategy == ChildrenStrategy.MERIT_ACCUMULATION:
            methods.append("多行善积德")
            methods.append("放生、捐助")
            methods.append("诵经祈福")
        
        # 根据刑克星增加建议
        if "擎羊" in clash_stars or "陀罗" in clash_stars:
            methods.append("注意子女安全，避免意外伤害")
        
        if "火星" in clash_stars or "铃星" in clash_stars:
            methods.append("耐心教育，避免粗暴")
        
        return methods
    
    def _timing_advice(self, clash_level: str, has_children: bool) -> str:
        """生育时机建议"""
        if has_children:
            return "已有子女，重在化解"
        
        if clash_level == "重":
            return "建议35岁后生育，等刑克减轻"
        elif clash_level == "中":
            return "可选择化科、化禄年份生育"
        elif clash_level == "轻":
            return "正常生育，注意孕期调理"
        else:
            return "时机适宜，可正常生育"
    
    def _parenting_guidelines(
        self,
        clash_level: str,
        clash_stars: List[str]
    ) -> List[str]:
        """养育指导"""
        guidelines = [
            "多陪伴，增进感情",
            "理解包容，少责备"
        ]
        
        if clash_level in ["重", "中"]:
            guidelines.extend([
                "避免长期同住，适当分离",
                "通过第三方沟通",
                "重视子女教育投资"
            ])
        
        if "七杀" in clash_stars or "破军" in clash_stars:
            guidelines.append("尊重子女独立意愿")
        
        return guidelines
    
    def _dizhi_to_zodiac(self, dizhi: str) -> str:
        """地支转生肖"""
        zodiac_map = {
            "子": "鼠", "丑": "牛", "寅": "虎", "卯": "兔",
            "辰": "龙", "巳": "蛇", "午": "马", "未": "羊",
            "申": "猴", "酉": "鸡", "戌": "狗", "亥": "猪"
        }
        return zodiac_map.get(dizhi, "")


# 便捷函数
def analyze_children_relation(
    natal_plate: Dict[str, Any],
    gender: str,
    has_children: bool = False
) -> ChildrenRelationResult:
    """
    便捷函数：分析子女关系
    
    Args:
        natal_plate: 本命盘
        gender: 性别
        has_children: 是否已有子女
        
    Returns:
        子女关系分析结果
    """
    advisor = ChildrenRelationAdvisor()
    return advisor.analyze_children_relation(natal_plate, gender, has_children)


__all__ = [
    'ChildrenRelationAdvisor',
    'ChildrenRelationResult',
    'ChildrenStrategy',
    'analyze_children_relation'
]
