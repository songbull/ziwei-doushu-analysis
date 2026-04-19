"""
StarAdvantage - 星曜利弊分析器

分析各星曜的利弊特性，提供趋避建议
原著依据：紫微斗数精成星曜特性章节
"""

from typing import List, Dict, Optional
from dataclasses import dataclass


@dataclass
class StarAnalysis:
    """星曜分析结果"""

    star_name: str
    brightness: str
    advantage: List[str]
    disadvantage: List[str]
    advice: str


class StarAdvantage:
    """
    星曜利弊分析器

    分析命盘中各星曜的庙旺失陷状态
    提供趋吉避凶的星曜层面建议
    """

    # 十四主星的利弊特性
    MAIN_STAR_TRAITS = {
        "紫微": {
            "advantage": ["领导力强", "贵人相助", "事业稳定"],
            "disadvantage": ["易自负", "过于保守"],
            "advice": "宜把握领导机会，注意谦虚待人",
        },
        "天机": {
            "advantage": ["智慧过人", "善于谋划", "反应敏捷"],
            "disadvantage": ["思虑过多", "易焦虑"],
            "advice": "宜从事策划、咨询类工作，注意放松心态",
        },
        "太阳": {
            "advantage": ["光明磊落", "精力充沛", "积极向上"],
            "disadvantage": ["过于张扬", "易劳累"],
            "advice": "宜从事公益、教育、媒体行业，注意劳逸结合",
        },
        "武曲": {
            "advantage": ["财运亨通", "执行力强", "坚韧不拔"],
            "disadvantage": ["过于固执", "不善变通"],
            "advice": "宜从事金融、管理、实业，注意灵活应变",
        },
        "天同": {
            "advantage": ["福气深厚", "性格温和", "人缘好"],
            "disadvantage": ["易懒散", "缺乏进取心"],
            "advice": "宜把握福气，培养自律习惯",
        },
        "廉贞": {
            "advantage": ["精明能干", "事业心强", "善交际"],
            "disadvantage": ["易冲动", "感情复杂"],
            "advice": "宜从事公职、法务、政界，注意情绪管理",
        },
        "天府": {
            "advantage": ["财库丰盈", "稳重保守", "积累能力强"],
            "disadvantage": ["缺乏创新", "过于谨慎"],
            "advice": "宜守成经营，适度尝试新事物",
        },
        "太阴": {
            "advantage": ["温柔细腻", "善于理财", "艺术天赋"],
            "disadvantage": ["情绪化", "易受外界影响"],
            "advice": "宜从事艺术、财务、服务领域，注意情绪调节",
        },
        "贪狼": {
            "advantage": ["多才多艺", "社交能力强", "创意丰富"],
            "disadvantage": ["欲望强烈", "易走偏门"],
            "advice": "宜从事艺术、娱乐、创意产业，注意节制欲望",
        },
        "巨门": {
            "advantage": ["口才出众", "思辨能力强", "深入研究"],
            "disadvantage": ["易招口舌", "疑心重"],
            "advice": "宜从事律师、研究、传播行业，注意言辞谨慎",
        },
        "天相": {
            "advantage": ["公正廉洁", "服务精神", "人缘佳"],
            "disadvantage": ["依赖性强", "独立性不足"],
            "advice": "宜从事服务业、公务员、人事管理",
        },
        "天梁": {
            "advantage": ["正直善良", "解厄能力", "长寿"],
            "disadvantage": ["过于严肃", "易孤立"],
            "advice": "宜从事医疗、教育、宗教、慈善领域",
        },
        "七杀": {
            "advantage": ["勇猛果断", "开创力强", "竞争意识"],
            "disadvantage": ["过于刚烈", "易冲动"],
            "advice": "宜从事军警、外科、技术、创业，注意收敛锋芒",
        },
        "破军": {
            "advantage": ["改革创新", "破旧立新", "不畏艰难"],
            "disadvantage": ["破坏性大", "起伏剧烈"],
            "advice": "宜从事改革、创新、技术突破领域，注意风险控制",
        },
    }

    # 吉星特性
    LUCKY_STAR_TRAITS = {
        "文昌": {
            "advantage": ["学业优秀", "文采出众"],
            "disadvantage": ["易骄傲"],
            "advice": "宜重视学业，保持谦虚",
        },
        "文曲": {
            "advantage": ["才艺出众", "口才佳"],
            "disadvantage": ["易虚荣"],
            "advice": "宜发展才艺，脚踏实地",
        },
        "左辅": {
            "advantage": ["辅助能力强", "人缘好"],
            "disadvantage": [],
            "advice": "宜做幕后辅助，善用人脉",
        },
        "右弼": {
            "advantage": ["执行力强", "协助能力佳"],
            "disadvantage": [],
            "advice": "宜协助他人，共同成长",
        },
        "天魁": {
            "advantage": ["男性贵人多", "逢凶化吉"],
            "disadvantage": [],
            "advice": "宜结交男性长辈贵人",
        },
        "天钺": {
            "advantage": ["女性贵人多", "逢凶化吉"],
            "disadvantage": [],
            "advice": "宜结交女性长辈贵人",
        },
        "禄存": {
            "advantage": ["财运稳定", "积蓄能力强"],
            "disadvantage": ["过于保守"],
            "advice": "宜稳健理财，适度投资",
        },
        "天马": {
            "advantage": ["行动力强", "变动机会"],
            "disadvantage": ["不稳定"],
            "advice": "宜把握机会，注意风险",
        },
    }

    # 煞星特性
    SHA_STAR_TRAITS = {
        "擎羊": {
            "advantage": ["突破力强"],
            "disadvantage": ["易冲动", "刑伤"],
            "advice": "宜控制情绪，避免冲动",
        },
        "陀罗": {
            "advantage": ["钻研精神"],
            "disadvantage": ["拖延", "纠结"],
            "advice": "宜果断决策，避免拖延",
        },
        "火星": {
            "advantage": ["爆发力强"],
            "disadvantage": ["急躁", "易怒"],
            "advice": "宜冷静思考，控制脾气",
        },
        "铃星": {
            "advantage": ["警觉性高"],
            "disadvantage": ["易焦虑", "暗中损伤"],
            "advice": "宜放松心情，不必过度警觉",
        },
        "地空": {
            "advantage": ["创新思维"],
            "disadvantage": ["空想", "失落"],
            "advice": "宜脚踏实地，避免空想",
        },
        "地劫": {
            "advantage": ["突破常规"],
            "disadvantage": ["损失", "突变"],
            "advice": "宜稳健行事，控制风险",
        },
    }

    def __init__(self, natal_plate: Dict):
        """
        初始化星曜利弊分析器

        Args:
            natal_plate: 本命盘数据
        """
        self.natal_plate = natal_plate
        self.palaces = natal_plate.get("palaces", {})

    def analyze_all_stars(self) -> List[StarAnalysis]:
        """
        分析命盘中所有星曜的利弊

        Returns:
            星曜分析结果列表
        """
        results = []

        for palace_name, palace_data in self.palaces.items():
            stars = palace_data.get("stars", [])
            for star in stars:
                analysis = self._analyze_single_star(star, palace_name)
                if analysis:
                    results.append(analysis)

        return results

    def _analyze_single_star(
        self, star: Dict, palace_name: str
    ) -> Optional[StarAnalysis]:
        """分析单个星曜"""
        star_name = star.get("name", "")
        brightness = star.get("brightness", "平")

        traits = None
        if star_name in self.MAIN_STAR_TRAITS:
            traits = self.MAIN_STAR_TRAITS[star_name]
        elif star_name in self.LUCKY_STAR_TRAITS:
            traits = self.LUCKY_STAR_TRAITS[star_name]
        elif star_name in self.SHA_STAR_TRAITS:
            traits = self.SHA_STAR_TRAITS[star_name]

        if traits:
            # 根据亮度调整利弊
            advantage = list(traits["advantage"])
            disadvantage = list(traits["disadvantage"])

            if brightness in ["庙", "旺", "得地"]:
                advantage.append("星曜状态良好，优势可充分发挥")
            elif brightness in ["陷", "不"]:
                disadvantage.append("星曜失陷，负面影响增强")

            return StarAnalysis(
                star_name=star_name,
                brightness=brightness,
                advantage=advantage,
                disadvantage=disadvantage,
                advice=traits["advice"],
            )

        return None

    def get_ming_gong_analysis(self) -> Optional[StarAnalysis]:
        """获取命宫主星分析（最重要的星曜）"""
        ming_gong_dizhi = self.natal_plate.get("ming_gong_dizhi")
        if not ming_gong_dizhi:
            return None

        palace = self.palaces.get(ming_gong_dizhi, {})
        stars = palace.get("stars", [])

        # 找主星
        for star in stars:
            if star.get("type") == "主星":
                return self._analyze_single_star(star, "命宫")

        return None

    def get_advice_for_bingdian(self, bingdian_stars: List[str]) -> List[str]:
        """
        针对病点星曜给出趋避建议

        Args:
            bingdian_stars: 病点星曜列表

        Returns:
            建议列表
        """
        advice = []
        for star_name in bingdian_stars:
            if star_name in self.SHA_STAR_TRAITS:
                advice.append(
                    f"{star_name}: {self.SHA_STAR_TRAITS[star_name]['advice']}"
                )
            elif star_name in self.MAIN_STAR_TRAITS:
                if self.MAIN_STAR_TRAITS[star_name]["disadvantage"]:
                    advice.append(
                        f"{star_name}: {self.MAIN_STAR_TRAITS[star_name]['advice']}"
                    )

        return advice


if __name__ == "__main__":
    # 简单测试
    print("StarAdvantage 模块已创建")
