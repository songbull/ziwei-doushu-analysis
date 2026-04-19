"""
SocialRelationAdvisor - 交友谨慎指导

提供社交关系中的谨慎交友建议
原著依据：《紫微斗数精成》解灾12法

核心原则：
- 根据命盘交友宫情况选择朋友
- 避免与克我之人深交
- 识别小人，亲近贵人
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass


@dataclass
class SocialRelationResult:
    """社交关系指导结果"""
    friend_palace_status: str           # 交友宫状况
    suitable_friends: List[str]         # 适合交友的属相
    avoid_friends: List[str]            # 避免交友的属相
    friend_selection_criteria: List[str]  # 择友标准
    networking_advice: str              # 社交建议
    caution_signs: List[str]            # 警示信号


class SocialRelationAdvisor:
    """
    社交关系指导器
    
    提供交友择友的建议
    """
    
    # 交友宫
    JIAO_YOU_PALACE = "交友宫"
    
    # 六合属相（适合交友）
    LIUHE = {
        "子": "丑", "丑": "子",
        "寅": "亥", "亥": "寅",
        "卯": "戌", "戌": "卯",
        "辰": "酉", "酉": "辰",
        "巳": "申", "申": "巳",
        "午": "未", "未": "午"
    }
    
    # 三合属相（适合交友）
    SANHE = {
        "申": ["子", "辰"],
        "子": ["申", "辰"],
        "辰": ["申", "子"],
        "巳": ["酉", "丑"],
        "酉": ["巳", "丑"],
        "丑": ["巳", "酉"],
        "寅": ["午", "戌"],
        "午": ["寅", "戌"],
        "戌": ["寅", "午"],
        "亥": ["卯", "未"],
        "卯": ["亥", "未"],
        "未": ["亥", "卯"]
    }
    
    # 相冲属相（避免交友）
    XIANGCHONG = {
        "子": "午", "午": "子",
        "丑": "未", "未": "丑",
        "寅": "申", "申": "寅",
        "卯": "酉", "酉": "卯",
        "辰": "戌", "戌": "辰",
        "巳": "亥", "亥": "巳"
    }
    
    # 生肖对照
    ZODIAC = {
        "子": "鼠", "丑": "牛", "寅": "虎", "卯": "兔",
        "辰": "龙", "巳": "蛇", "午": "马", "未": "羊",
        "申": "猴", "酉": "鸡", "戌": "狗", "亥": "猪"
    }
    
    def __init__(self):
        pass
    
    def analyze_social_relations(
        self,
        natal_plate: Dict[str, Any]
    ) -> SocialRelationResult:
        """
        分析社交关系
        
        Args:
            natal_plate: 本命盘
            
        Returns:
            SocialRelationResult 社交建议
        """
        # 交友宫分析
        jiaoyou_palace = natal_plate.get(self.JIAO_YOU_PALACE, {})
        jiaoyou_dizhi = jiaoyou_palace.get("地支", "")
        jiaoyou_stars = jiaoyou_palace.get("星曜", [])
        jiaoyou_sha = jiaoyou_palace.get("煞星", [])
        
        # 评估交友宫状况
        palace_status = self._assess_palace(jiaoyou_stars, jiaoyou_sha)
        
        # 适合交友的属相
        suitable = self._suitable_friends(jiaoyou_dizhi)
        
        # 避免交友的属相
        avoid = self._avoid_friends(jiaoyou_dizhi)
        
        # 择友标准
        criteria = self._friend_criteria(jiaoyou_stars)
        
        # 社交建议
        networking = self._networking_advice(palace_status)
        
        # 警示信号
        caution = self._caution_signs(jiaoyou_stars)
        
        return SocialRelationResult(
            friend_palace_status=palace_status,
            suitable_friends=suitable,
            avoid_friends=avoid,
            friend_selection_criteria=criteria,
            networking_advice=networking,
            caution_signs=caution
        )
    
    def _assess_palace(self, stars: List[str], sha: List[str]) -> str:
        """评估交友宫状况"""
        # 凶星
        evil_stars = ["擎羊", "陀罗", "火星", "铃星", "地空", "地劫", "七杀", "破军"]
        evil_count = sum(1 for s in stars if s in evil_stars)
        
        # 吉星
        lucky_stars = ["紫微", "天府", "天相", "天梁", "天同", "太阳", "太阴"]
        lucky_count = sum(1 for s in stars if s in lucky_stars)
        
        if evil_count >= 2 or len(sha) >= 2:
            return "交友宫凶险，需特别谨慎交友"
        elif evil_count >= 1:
            return "交友宫有煞，交友需谨慎"
        elif lucky_count >= 2:
            return "交友宫吉利，可广结善缘"
        else:
            return "交友宫平，正常交友即可"
    
    def _suitable_friends(self, dizhi: str) -> List[str]:
        """适合交友的属相"""
        suitable = []
        
        # 六合属相
        if dizhi in self.LIUHE:
            liuhe = self.LIUHE[dizhi]
            suitable.append(self.ZODIAC[liuhe])
        
        # 三合属相
        if dizhi in self.SANHE:
            for sanhe in self.SANHE[dizhi]:
                zodiac = self.ZODIAC.get(sanhe)
                if zodiac and zodiac not in suitable:
                    suitable.append(zodiac)
        
        return suitable if suitable else ["各属相皆可，重在人品"]
    
    def _avoid_friends(self, dizhi: str) -> List[str]:
        """避免交友的属相"""
        avoid = []
        
        if dizhi in self.XIANGCHONG:
            chong = self.XIANGCHONG[dizhi]
            avoid.append(self.ZODIAC[chong])
        
        return avoid if avoid else ["无特别忌讳属相"]
    
    def _friend_criteria(self, stars: List[str]) -> List[str]:
        """择友标准"""
        criteria = [
            "选择品行端正之人",
            "远离口蜜腹剑之辈",
            "亲近诚信可靠之人"
        ]
        
        # 根据星曜调整
        if "巨门" in stars:
            criteria.append("避免口舌是非之人")
        
        if "廉贞" in stars:
            criteria.append("谨慎对待情绪化之人")
        
        if "贪狼" in stars:
            criteria.append("注意桃花纠纷")
        
        return criteria
    
    def _networking_advice(self, status: str) -> str:
        """社交建议"""
        if "凶险" in status:
            return "减少不必要的社交，精选朋友，避免损友拖累"
        elif "有煞" in status:
            return "社交需谨慎，不深交不明底细之人"
        elif "吉利" in status:
            return "多参加社交活动，广结善缘，易得贵人相助"
        else:
            return "正常社交，以诚待人"
    
    def _caution_signs(self, stars: List[str]) -> List[str]:
        """警示信号"""
        signs = [
            "言而无信之人",
            "爱说是非之人",
            "贪小便宜之人"
        ]
        
        if "擎羊" in stars or "陀罗" in stars:
            signs.append("性格暴躁、好斗之人")
        
        if "火星" in stars or "铃星" in stars:
            signs.append("冲动易怒之人")
        
        if "地空" in stars or "地劫" in stars:
            signs.append("不切实际、爱空想之人")
        
        return signs


# 便捷函数
def get_social_advice(natal_plate: Dict[str, Any]) -> SocialRelationResult:
    """
    便捷函数：获取社交建议
    
    Args:
        natal_plate: 本命盘
        
    Returns:
        社交关系建议
    """
    advisor = SocialRelationAdvisor()
    return advisor.analyze_social_relations(natal_plate)


__all__ = [
    'SocialRelationAdvisor',
    'SocialRelationResult',
    'get_social_advice'
]
