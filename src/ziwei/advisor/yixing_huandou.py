"""
YixingHuandou - 移星换斗术

原著第十六章：贪合忘克之法
利用六合、三合化解不利宫位
"""

from typing import Dict, List, Optional


class YixingHuandou:
    """
    移星换斗术

    核心原理：命盘或岁限某宫不利，利用与该宫相合之宫化解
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
        "未": ["亥", "卯"],
    }

    # 方位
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

    # 生肖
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

    def find_huandou_solution(
        self, unlucky_palace: str, natal_plate: Dict = None
    ) -> Dict:
        """
        查找化解方案

        Args:
            unlucky_palace: 不利宫位
            natal_plate: 命盘（用于验证六合宫吉凶）

        Returns:
            化解方案
        """
        solutions = []

        # 1. 六合化解
        liuhe_palace = self.LIUHE.get(unlucky_palace)
        if liuhe_palace:
            # 验证六合宫是否吉利（检查宫位星曜配置）
            liuhe_ok = self._check_palace_auspiciousness(liuhe_palace, natal_plate)

            if liuhe_ok:
                solutions.append(
                    {
                        "method": "六合化解",
                        "target_palace": liuhe_palace,
                        "direction": self.DIRECTIONS.get(liuhe_palace, ""),
                        "zodiac": self.ZODIAC.get(liuhe_palace, ""),
                        "actions": [
                            f"前往{self.DIRECTIONS.get(liuhe_palace, '')}方向",
                            f"请{self.ZODIAC.get(liuhe_palace, '')}属相人帮助",
                            f"在{self.DIRECTIONS.get(liuhe_palace, '')}方位安床",
                        ],
                    }
                )

        # 2. 三合化解（如果六合不可用）
        sanhe_palaces = self.SANHE.get(unlucky_palace, [])
        for sanhe_palace in sanhe_palaces:
            solutions.append(
                {
                    "method": "三合化解",
                    "target_palace": sanhe_palace,
                    "direction": self.DIRECTIONS.get(sanhe_palace, ""),
                    "zodiac": self.ZODIAC.get(sanhe_palace, ""),
                    "actions": [
                        f"前往{self.DIRECTIONS.get(sanhe_palace, '')}方向",
                        f"请{self.ZODIAC.get(sanhe_palace, '')}属相人帮助",
                    ],
                }
            )

        return {
            "unlucky_palace": unlucky_palace,
            "unlucky_direction": self.DIRECTIONS.get(unlucky_palace, ""),
            "solutions": solutions,
            "note": "选择吉利的六合或三合宫位化解",
        }

    def get_huandou_for_bingdian(self, bingdian_list: List[Dict]) -> List[Dict]:
        """
        为所有病点提供化解方案

        Args:
            bingdian_list: 病点列表

        Returns:
            化解方案列表
        """
        huandou_plans = []

        for bingdian in bingdian_list:
            palace = bingdian.get("palace_dizhi", "")
            if palace:
                plan = self.find_huandou_solution(palace)
                huandou_plans.append(plan)

        return huandou_plans

    def _check_palace_auspiciousness(
        self, palace_dizhi: str, natal_plate: Dict = None
    ) -> bool:
        """
        检查宫位是否吉利

        根据宫位星曜配置判断：
        - 有主星且亮度良好（庙旺）为吉
        - 有六吉星为吉
        - 无煞星或煞星少为吉
        - 空宫或有煞星为凶

        Args:
            palace_dizhi: 宫位地支
            natal_plate: 命盘信息

        Returns:
            True 表示宫位吉利，False 表示不吉
        """
        if not natal_plate or "palaces" not in natal_plate:
            # 无命盘信息时，默认六合宫可用（原著第十六章：贪合忘克）
            return True

        # 获取宫位信息
        palace_key = f"{palace_dizhi}_宫"
        if palace_key not in natal_plate["palaces"]:
            # 如果找不到该宫位，默认可用
            return True

        palace_info = natal_plate["palaces"][palace_key]
        stars = palace_info.get("stars", [])

        if not stars:
            # 空宫：六合宫不宜用于化解（需要吉星拱照）
            return False

        # 检查星曜质量
        main_stars = palace_info.get("main_stars", [])
        lucky_stars = palace_info.get("lucky_stars", [])
        sha_stars = palace_info.get("sha_stars", [])

        # 计算吉凶分数
        auspicious_score = 0

        # 主星加分（庙旺状态）
        for star in main_stars:
            if star.get("brightness") in ["庙", "旺", "得地"]:
                auspicious_score += 2
            elif star.get("brightness") in ["陷", "不得地"]:
                auspicious_score -= 2

        # 吉星加分
        auspicious_score += len(lucky_stars) * 1

        # 煞星减分
        auspicious_score -= len(sha_stars) * 1.5

        # 总分 >= 0 视为吉利
        return auspicious_score >= 0


if __name__ == "__main__":
    huandou = YixingHuandou()
    result = huandou.find_huandou_solution("午")
    print(f"化解午宫方案: {len(result['solutions'])}个")
