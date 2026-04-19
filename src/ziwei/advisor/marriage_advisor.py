"""
MarriageAdvisor - 配偶选择建议

根据命盘夫妻宫情况提供配偶选择建议
原著依据：《紫微斗数精成》第十六章方法3（第7154行）

核心原则：
- 夫妻宫与事业宫成一线，互相影响
- 夫妻宫不佳者可考虑：晚婚、公证、分床、离婚再寻
- 选择配偶应考虑属相、五行互补
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum

from ..core.context import PlateDependentModule, PlateContext


class MarriageStrategy(Enum):
    """婚姻策略"""

    NORMAL = "正常婚姻"
    LATE_MARRIAGE = "晚婚"
    CIVIL_UNION = "先公证"
    SEPARATE_BEDS = "分床睡"
    REMARRY = "离婚再寻"
    AVOID = "暂不宜婚"


@dataclass
class SpouseSuggestion:
    """配偶建议"""

    recommended_zodiac: List[str]  # 推荐属相
    avoid_zodiac: List[str]  # 避免属相
    wuxing_match: str  # 五行匹配建议
    age_difference: str  # 年龄差距建议
    personality_traits: List[str]  # 性格特质建议


@dataclass
class MarriageAdvice:
    """婚姻建议结果"""

    palace_assessment: str  # 夫妻宫评估
    risk_level: str  # 风险等级
    recommended_strategy: MarriageStrategy  # 推荐策略
    spouse_suggestion: SpouseSuggestion  # 配偶建议
    timing_suggestion: str  # 时机建议
    precautions: List[str]  # 注意事项
    improvement_methods: List[str]  # 改善方法


class MarriageAdvisor(PlateDependentModule):
    """
    配偶选择建议器

    分析夫妻宫状况，提供婚姻策略和配偶选择建议
    """

    # 地支六合（适合婚配）
    LIUHE = {
        "子": "丑",
        "丑": "子",
        "寅": "亥",
        "亥": "寅",
        "卯": "戌",
        "戌": "卯",
        "辰": "酉",
        "酉": "辰",
        "巳": "申",
        "申": "巳",
        "午": "未",
        "未": "午",
    }

    # 地支三合（适合婚配）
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
        "未": ["亥", "卯"],
    }

    # 地支相冲（避免婚配）
    CHONG = {
        "子": "午",
        "午": "子",
        "丑": "未",
        "未": "丑",
        "寅": "申",
        "申": "寅",
        "卯": "酉",
        "酉": "卯",
        "辰": "戌",
        "戌": "辰",
        "巳": "亥",
        "亥": "巳",
    }

    # 地支相害（避免婚配）
    HAI = {
        "子": "未",
        "未": "子",
        "丑": "午",
        "午": "丑",
        "寅": "巳",
        "巳": "寅",
        "卯": "辰",
        "辰": "卯",
        "申": "亥",
        "亥": "申",
        "酉": "戌",
        "戌": "酉",
    }

    # 生肖对照
    ZODIAC = {
        "子": "鼠",
        "丑": "牛",
        "寅": "虎",
        "卯": "兔",
        "辰": "龙",
        "巳": "蛇",
        "午": "马",
        "未": "羊",
        "申": "猴",
        "酉": "鸡",
        "戌": "狗",
        "亥": "猪",
    }

    def __init__(self, context: Optional[PlateContext] = None):
        super().__init__(context)
        self.fuqing_analysis: Dict[str, Any] = {}

    def analyze_marriage(
        self, natal_plate: Optional[Dict] = None, gender: str = "", current_age: int = 0
    ) -> MarriageAdvice:
        """
        分析婚姻情况并提供建议

        Args:
            natal_plate: 本命盘信息（可选，默认从上下文获取）
            gender: 性别 ("男"或"女")
            current_age: 当前年龄(用于晚婚建议)

        Returns:
            MarriageAdvice 婚姻建议
        """
        # 如果没有提供命盘，从上下文获取
        if natal_plate is None:
            natal_plate = (
                self.plate_data.raw_plate_data
                if hasattr(self.plate_data, "raw_plate_data")
                else {}
            )

        # 获取夫妻宫信息
        fuqi_palace = (
            natal_plate.get("夫妻宫", {})
            if isinstance(natal_plate, dict)
            else self.get_palace("夫妻宫")
        )
        fuqi_dizhi = fuqi_palace.get("地支", "")
        fuqi_stars = fuqi_palace.get("星曜", [])

        # 评估夫妻宫
        assessment = self._assess_fuqing_palace(fuqi_palace)
        risk_level = assessment["risk_level"]

        # 确定策略
        strategy = self._determine_strategy(assessment, gender, current_age, fuqi_stars)

        # 配偶建议
        spouse = self._suggest_spouse(
            natal_plate.get("命宫", {}).get("地支", ""), fuqi_dizhi, gender
        )

        # 时机建议
        timing = self._timing_suggestion(strategy, current_age)

        # 注意事项
        precautions = self._generate_precautions(assessment, fuqi_stars)

        # 改善方法
        improvements = self._improvement_methods(assessment)

        return MarriageAdvice(
            palace_assessment=assessment["description"],
            risk_level=risk_level,
            recommended_strategy=strategy,
            spouse_suggestion=spouse,
            timing_suggestion=timing,
            precautions=precautions,
            improvement_methods=improvements,
        )

    def _assess_fuqing_palace(self, fuqi_palace: Dict) -> Dict:
        """
        评估夫妻宫状况

        Args:
            fuqi_palace: 夫妻宫信息

        Returns:
            评估结果字典
        """
        stars = fuqi_palace.get("星曜", [])
        sha_stars = fuqi_palace.get("煞星", [])

        # 凶星列表
        evil_stars = ["七杀", "破军", "贪狼", "擎羊", "陀罗", "火星", "铃星"]

        # 吉星列表
        lucky_stars = ["紫微", "天府", "天相", "天梁", "文昌", "文曲", "天魁", "天钺"]

        # 桃花星
        peach_stars = ["贪狼", "廉贞", "红鸾", "天喜", "咸池", "天姚"]

        evil_count = sum(1 for s in stars if s in evil_stars)
        lucky_count = sum(1 for s in stars if s in lucky_stars)
        peach_count = sum(1 for s in stars if s in peach_stars)
        sha_count = len(sha_stars)

        # 评估风险等级
        if evil_count >= 2 or sha_count >= 2:
            risk_level = "高"
            description = f"夫妻宫凶星较多({evil_count}颗)，婚姻易有波折"
        elif evil_count == 1 or sha_count == 1:
            risk_level = "中"
            description = f"夫妻宫有凶星({evil_count}颗)，需注意经营"
        elif peach_count >= 2:
            risk_level = "中"
            description = "夫妻宫桃花星多，感情丰富但易有变化"
        else:
            risk_level = "低"
            description = "夫妻宫状况良好，适合正常婚姻"

        return {
            "risk_level": risk_level,
            "description": description,
            "evil_count": evil_count,
            "lucky_count": lucky_count,
            "peach_count": peach_count,
            "sha_count": sha_count,
        }

    def _determine_strategy(
        self, assessment: Dict, gender: str, current_age: int, fuqi_stars: List[str]
    ) -> MarriageStrategy:
        """
        确定婚姻策略

        Args:
            assessment: 夫妻宫评估
            gender: 性别
            current_age: 当前年龄
            fuqi_stars: 夫妻宫星曜

        Returns:
            推荐策略
        """
        risk = assessment["risk_level"]

        # 高风险的夫妻宫
        if risk == "高":
            # 检查是否有解救星
            save_stars = ["天梁", "天相", "左辅", "右弼"]
            has_save = any(s in fuqi_stars for s in save_stars)

            if has_save:
                # 有解救星可尝试晚婚
                if current_age < 30:
                    return MarriageStrategy.LATE_MARRIAGE
                else:
                    return MarriageStrategy.CIVIL_UNION
            else:
                # 无解救星，建议谨慎
                if "破军" in fuqi_stars or "七杀" in fuqi_stars:
                    return MarriageStrategy.REMARRY  # 可能有婚变
                return MarriageStrategy.AVOID

        # 中等风险
        elif risk == "中":
            if current_age < 28:
                return MarriageStrategy.LATE_MARRIAGE
            elif any(s in fuqi_stars for s in ["贪狼", "廉贞"]):
                return MarriageStrategy.CIVIL_UNION
            else:
                return MarriageStrategy.NORMAL

        # 低风险
        else:
            return MarriageStrategy.NORMAL

    def _suggest_spouse(
        self, ming_dizhi: str, fuqi_dizhi: str, gender: str
    ) -> SpouseSuggestion:
        """
        建议配偶类型

        Args:
            ming_dizhi: 命宫地支
            fuqi_dizhi: 夫妻宫地支
            gender: 性别

        Returns:
            配偶建议
        """
        # 推荐属相：六合或三合
        recommended = []

        # 六合属相
        if fuqi_dizhi in self.LIUHE:
            liuhe = self.LIUHE[fuqi_dizhi]
            recommended.append(self.ZODIAC[liuhe])

        # 三合属相
        if fuqi_dizhi in self.SANHE:
            for sanhe in self.SANHE[fuqi_dizhi]:
                recommended.append(self.ZODIAC[sanhe])

        # 避免属相：相冲或相害
        avoid = []
        if fuqi_dizhi in self.CHONG:
            chong = self.CHONG[fuqi_dizhi]
            avoid.append(self.ZODIAC[chong])

        if fuqi_dizhi in self.HAI:
            hai = self.HAI[fuqi_dizhi]
            avoid.append(self.ZODIAC[hai])

        # 五行匹配建议
        wuxing_match = self._wuxing_compatibility(ming_dizhi, fuqi_dizhi)

        # 年龄建议
        age_diff = "大3-6岁或同龄" if gender == "男" else "小3-6岁或同龄"

        # 性格特质
        personality = self._suggest_personality(fuqi_dizhi)

        return SpouseSuggestion(
            recommended_zodiac=list(set(recommended)),
            avoid_zodiac=list(set(avoid)),
            wuxing_match=wuxing_match,
            age_difference=age_diff,
            personality_traits=personality,
        )

    def _wuxing_compatibility(self, ming_dizhi: str, fuqi_dizhi: str) -> str:
        """五行匹配建议"""
        # 简化版：根据地支五行属性
        wuxing_map = {
            "子": "水",
            "丑": "土",
            "寅": "木",
            "卯": "木",
            "辰": "土",
            "巳": "火",
            "午": "火",
            "未": "土",
            "申": "金",
            "酉": "金",
            "戌": "土",
            "亥": "水",
        }

        ming_wx = wuxing_map.get(ming_dizhi, "")
        fuqi_wx = wuxing_map.get(fuqi_dizhi, "")

        if ming_wx and fuqi_wx:
            if ming_wx == fuqi_wx:
                return f"五行{ming_wx}相同，性格相近，易沟通"
            elif (
                (ming_wx == "金" and fuqi_wx == "水")
                or (ming_wx == "水" and fuqi_wx == "木")
                or (ming_wx == "木" and fuqi_wx == "火")
                or (ming_wx == "火" and fuqi_wx == "土")
                or (ming_wx == "土" and fuqi_wx == "金")
            ):
                return f"五行{ming_wx}生{fuqi_wx}，互相生旺"
            else:
                return f"五行{ming_wx}与{fuqi_wx}，互补性强"

        return "选择五行互补的配偶为佳"

    def _suggest_personality(self, fuqi_dizhi: str) -> List[str]:
        """建议配偶性格特质"""
        traits_map = {
            "子": ["聪明机灵", "适应力强"],
            "丑": ["稳重踏实", "有耐心"],
            "寅": ["有领导力", "积极进取"],
            "卯": ["温和善良", "善解人意"],
            "辰": ["有责任感", "处事稳重"],
            "巳": ["热情开朗", "善于沟通"],
            "午": ["热情大方", "有魅力"],
            "未": ["温柔体贴", "顾家"],
            "申": ["聪明灵活", "善于理财"],
            "酉": ["精明能干", "注重细节"],
            "戌": ["忠诚可靠", "有正义感"],
            "亥": ["善良宽容", "有同情心"],
        }

        return traits_map.get(fuqi_dizhi, ["性格温和", "品德良好"])

    def _timing_suggestion(self, strategy: MarriageStrategy, current_age: int) -> str:
        """时机建议"""
        if strategy == MarriageStrategy.LATE_MARRIAGE:
            target_age = 30 if current_age < 28 else current_age + 3
            return f"建议{target_age}岁后结婚，先立业再成家"
        elif strategy == MarriageStrategy.CIVIL_UNION:
            return "建议先公证同居，稳定后再考虑正式婚礼"
        elif strategy == MarriageStrategy.REMARRY:
            return "如有婚变，可慎重考虑再寻良缘"
        elif strategy == MarriageStrategy.AVOID:
            return "当前运势不宜婚配，建议先改善自身运势"
        else:
            return "运势适合正常婚姻，把握良缘"

    def _generate_precautions(
        self, assessment: Dict, fuqi_stars: List[str]
    ) -> List[str]:
        """生成注意事项"""
        precautions = []

        if assessment["risk_level"] == "高":
            precautions.append("婚前充分了解对方，避免冲动")
            precautions.append("婚后注意沟通方式，避免争执")
            precautions.append("可考虑婚前财产公证")

        if "破军" in fuqi_stars:
            precautions.append("婚姻易有变动，需多包容")

        if "七杀" in fuqi_stars:
            precautions.append("配偶性格可能较强，注意相处方式")

        if assessment["peach_count"] >= 2:
            precautions.append("注意桃花过多带来的感情困扰")

        if not precautions:
            precautions.append("婚姻状况良好，正常经营即可")

        return precautions

    def _improvement_methods(self, assessment: Dict) -> List[str]:
        """改善方法"""
        methods = []

        if assessment["risk_level"] in ["高", "中"]:
            methods.append("选择吉利的结婚年份（化科、化禄之年）")
            methods.append("婚礼方位选择命盘吉方")
            methods.append("可佩戴相生属相饰物增缘")
            methods.append("多行善积德，改善婚姻运势")

        return methods if methods else ["保持现状，珍惜良缘"]


# 便捷函数
def get_marriage_advice(
    natal_plate: Dict[str, Any], gender: str, current_age: int = 0
) -> MarriageAdvice:
    """
    便捷函数：获取婚姻建议

    Args:
        natal_plate: 本命盘
        gender: 性别
        current_age: 当前年龄

    Returns:
        婚姻建议
    """
    advisor = MarriageAdvisor()
    return advisor.analyze_marriage(natal_plate, gender, current_age)


__all__ = [
    "MarriageAdvisor",
    "MarriageAdvice",
    "SpouseSuggestion",
    "MarriageStrategy",
    "get_marriage_advice",
]
