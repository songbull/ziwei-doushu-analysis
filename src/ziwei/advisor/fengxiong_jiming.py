"""
FengxiongJimingAnalyzer - 逢凶化吉分析器

提供趋吉避凶、解灾改运建议
原著依据：紫微斗数精成第十六章
"""

from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass


@dataclass
class JimingAdvice:
    """改运建议"""

    advice_type: str  # 建议类型
    title: str  # 标题
    description: str  # 详细描述
    priority: str  # 优先级


class FengxiongJimingAnalyzer:
    """
    逢凶化吉分析器

    整合第十六章的趋吉避凶和解灾方法
    """

    # 六合表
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

    # 方位表
    DIRECTIONS = {
        "子": "北",
        "丑": "东北",
        "寅": "东北",
        "卯": "东",
        "辰": "东南",
        "巳": "东南",
        "午": "南",
        "未": "西南",
        "申": "西南",
        "酉": "西",
        "戌": "西北",
        "亥": "西北",
    }

    # 生肖表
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

    def __init__(self, natal_plate: Dict, bingdian_list: List[Dict] = None):
        """
        初始化逢凶化吉分析器

        Args:
            natal_plate: 本命盘
            bingdian_list: 病点列表（可选）
        """
        self.natal_plate = natal_plate
        self.bingdian_list = bingdian_list or []

    def get_lucky_directions(self) -> List[Dict]:
        """
        获取吉利方位

        优先选择命宫、身宫、紫微所在宫位的方位
        """
        lucky_directions = []

        # 命宫方位
        ming_gong = self.natal_plate.get("ming_gong_dizhi", "子")
        lucky_directions.append(
            {
                "palace": "命宫",
                "dizhi": ming_gong,
                "direction": self.DIRECTIONS.get(ming_gong, "北"),
                "priority": "最高",
            }
        )

        # 身宫方位
        shen_gong = self.natal_plate.get("shen_gong_dizhi", ming_gong)
        if shen_gong != ming_gong:
            lucky_directions.append(
                {
                    "palace": "身宫",
                    "dizhi": shen_gong,
                    "direction": self.DIRECTIONS.get(shen_gong, "北"),
                    "priority": "高",
                }
            )

        return lucky_directions

    def get_avoid_directions(self, unlucky_palaces: List[str]) -> List[Dict]:
        """
        获取需要规避的方位

        Args:
            unlucky_palaces: 不吉利宫位列表
        """
        avoid_directions = []

        for palace_dizhi in unlucky_palaces:
            avoid_directions.append(
                {
                    "dizhi": palace_dizhi,
                    "direction": self.DIRECTIONS.get(palace_dizhi, ""),
                    "reason": "病点或凶宫",
                }
            )

        return avoid_directions

    def yixing_huandou(self, unlucky_palace: str) -> Dict:
        """
        移星换斗术

        原著第7180行：贪合忘克
        利用六合宫位化解凶宫

        Args:
            unlucky_palace: 不利宫位

        Returns:
            化解方案
        """
        # 获取六合宫
        liuhe_palace = self.LIUHE.get(unlucky_palace)

        if not liuhe_palace:
            return {"error": "无法找到六合宫"}

        return {
            "unlucky_palace": unlucky_palace,
            "method": "移星换斗",
            "liuhe_palace": liuhe_palace,
            "liuhe_direction": self.DIRECTIONS.get(liuhe_palace, ""),
            "liuhe_zodiac": self.ZODIAC.get(liuhe_palace, ""),
            "solutions": [
                f"前往{self.DIRECTIONS.get(liuhe_palace, '')}方向避难",
                f"请{self.ZODIAC.get(liuhe_palace, '')}属相的人帮助",
                f"在居室{self.DIRECTIONS.get(liuhe_palace, '')}方位安床",
                f"佩戴{self.ZODIAC.get(liuhe_palace, '')}属相饰物",
            ],
        }

    def generate_jiming_advice(self, current_year: int) -> List[JimingAdvice]:
        """
        生成逢凶化吉建议

        原著第十六章：趋吉避凶11法 + 解灾12法

        Args:
            current_year: 当前年份

        Returns:
            建议列表
        """
        advice_list = []

        # 1. 方位选择建议
        lucky_dirs = self.get_lucky_directions()
        if lucky_dirs:
            advice_list.append(
                JimingAdvice(
                    advice_type="方位选择",
                    title="居住方位建议",
                    description=f"优先选择{lucky_dirs[0]['direction']}方向发展或居住，可增强运势",
                    priority="高",
                )
            )

        # 2. 针对病点的移星换斗
        for bingdian in self.bingdian_list:
            huandou = self.yixing_huandou(getattr(bingdian, "palace_dizhi", ""))
            if "solutions" in huandou:
                advice_list.append(
                    JimingAdvice(
                        advice_type="移星换斗",
                        title=f"化解{huandou['unlucky_palace']}宫不利影响",
                        description="；".join(huandou["solutions"]),
                        priority="高",
                    )
                )

        # 3. 遵纪守法建议（针对官非牢狱）
        advice_list.append(
            JimingAdvice(
                advice_type="行为指导",
                title="遵纪守法",
                description="命盘有煞者，应严格遵守法律，避免官非牢狱之灾",
                priority="中",
            )
        )

        # 4. 破财物建议（舍财解灾）
        advice_list.append(
            JimingAdvice(
                advice_type="解灾方法",
                title="破财解灾",
                description="有大灾之限，可做慈善捐赠、购置不动产，以舍财保命",
                priority="中",
            )
        )

        return advice_list

    def get_complete_jiming_plan(self, current_year: int) -> Dict:
        """
        获取完整改运方案

        Args:
            current_year: 当前年份

        Returns:
            完整方案
        """
        return {
            "lucky_directions": self.get_lucky_directions(),
            "avoid_directions": self.get_avoid_directions(
                [b.get("palace_dizhi", "") for b in self.bingdian_list]
            ),
            "advice_list": [
                {
                    "type": a.advice_type,
                    "title": a.title,
                    "description": a.description,
                    "priority": a.priority,
                }
                for a in self.generate_jiming_advice(current_year)
            ],
            "summary": self._generate_summary(),
        }

    def _generate_summary(self) -> str:
        """生成改运方案摘要"""
        parts = []

        if self.bingdian_list:
            parts.append(f"发现{len(self.bingdian_list)}个病点，建议采用移星换斗化解")

        parts.append("选择吉利方位发展，规避不利方向")
        parts.append("遵纪守法，行善积德")

        return "；".join(parts)


if __name__ == "__main__":
    sample_plate = {"ming_gong_dizhi": "子", "shen_gong_dizhi": "午"}
    bingdian = [{"palace_dizhi": "午"}]

    analyzer = FengxiongJimingAnalyzer(sample_plate, bingdian)
    plan = analyzer.get_complete_jiming_plan(2026)
    print(f"吉利方位: {[d['direction'] for d in plan['lucky_directions']]}")
    print(f"建议数量: {len(plan['advice_list'])}")
