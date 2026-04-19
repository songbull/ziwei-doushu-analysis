"""
LocationAdvisor - 方位建议器

提供吉利方位和规避方位建议
原著第十六章：趋吉避凶之法
"""

from typing import List, Dict, Tuple, Optional


class LocationAdvisor:
    """
    方位建议器

    根据命盘分析最佳方位和需要规避的方位
    """

    # 地支对应方位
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

    # 方位对应五行
    DIRECTION_WUXING = {
        "北": "水",
        "东北": "土",
        "东": "木",
        "东南": "木",
        "南": "火",
        "西南": "土",
        "西": "金",
        "西北": "金",
    }

    def __init__(self, natal_plate: Dict):
        """
        初始化方位建议器

        Args:
            natal_plate: 本命盘
        """
        self.natal_plate = natal_plate

    def get_ming_gong_direction(self) -> Dict:
        """获取命宫方位（最吉利）"""
        ming_gong = self.natal_plate.get("ming_gong_dizhi", "子")
        return {
            "palace": "命宫",
            "dizhi": ming_gong,
            "direction": self.DIRECTIONS.get(ming_gong, "北"),
            "wuxing": self.DIRECTION_WUXING.get(self.DIRECTIONS.get(ming_gong, ""), ""),
            "priority": "最高",
        }

    def get_shen_gong_direction(self) -> Dict:
        """获取身宫方位"""
        shen_gong = self.natal_plate.get("shen_gong_dizhi", "子")
        return {
            "palace": "身宫",
            "dizhi": shen_gong,
            "direction": self.DIRECTIONS.get(shen_gong, "北"),
            "wuxing": self.DIRECTION_WUXING.get(self.DIRECTIONS.get(shen_gong, ""), ""),
            "priority": "高",
        }

    def get_ziwei_direction(self) -> Optional[Dict]:
        """获取紫微所在宫位方位"""
        # 查找紫微所在宫位
        for palace_dizhi, palace_data in self.natal_plate.get("palaces", {}).items():
            main_stars = [s.get("name", "") for s in palace_data.get("main_stars", [])]
            if "紫微" in main_stars:
                return {
                    "palace": palace_data.get("name", ""),
                    "dizhi": palace_dizhi,
                    "direction": self.DIRECTIONS.get(palace_dizhi, "北"),
                    "wuxing": self.DIRECTION_WUXING.get(
                        self.DIRECTIONS.get(palace_dizhi, ""), ""
                    ),
                    "priority": "高",
                }
        return None

    def get_all_lucky_directions(self) -> List[Dict]:
        """获取所有吉利方位（按优先级排序）"""
        directions = []

        # 命宫（最高优先级）
        directions.append(self.get_ming_gong_direction())

        # 身宫
        shen_gong = self.get_shen_gong_direction()
        if shen_gong["dizhi"] != directions[0]["dizhi"]:
            directions.append(shen_gong)

        # 紫微所在宫
        ziwei_dir = self.get_ziwei_direction()
        if ziwei_dir and ziwei_dir["dizhi"] not in [d["dizhi"] for d in directions]:
            directions.append(ziwei_dir)

        return directions

    def get_unlucky_directions(self, bingdian_list: List[Dict]) -> List[Dict]:
        """
        获取需要规避的方位

        Args:
            bingdian_list: 病点列表
        """
        unlucky = []

        for bingdian in bingdian_list:
            palace_dizhi = bingdian.get("palace_dizhi", "")
            if palace_dizhi:
                unlucky.append(
                    {
                        "dizhi": palace_dizhi,
                        "direction": self.DIRECTIONS.get(palace_dizhi, ""),
                        "reason": "病点宫位",
                        "severity": bingdian.get("severity", "中"),
                    }
                )

        return unlucky

    def get_direction_advice(self, bingdian_list: List[Dict] = None) -> Dict:
        """
        获取完整方位建议

        Args:
            bingdian_list: 病点列表（可选）
        """
        bingdian_list = bingdian_list or []

        lucky = self.get_all_lucky_directions()
        unlucky = self.get_unlucky_directions(bingdian_list)

        # 生成建议
        advice = []

        if lucky:
            best = lucky[0]
            advice.append(f"最佳发展方向：{best['direction']}（{best['palace']}）")

        if unlucky:
            avoid_dirs = [u["direction"] for u in unlucky if u["direction"]]
            if avoid_dirs:
                advice.append(f"需要规避的方向：{', '.join(avoid_dirs)}")

        return {
            "lucky_directions": lucky,
            "unlucky_directions": unlucky,
            "advice": advice,
            "summary": "；".join(advice) if advice else "方位选择需结合具体情况",
        }


if __name__ == "__main__":
    sample_plate = {
        "ming_gong_dizhi": "子",
        "shen_gong_dizhi": "午",
        "palaces": {"子": {"name": "命宫", "main_stars": [{"name": "紫微"}]}},
    }

    advisor = LocationAdvisor(sample_plate)
    result = advisor.get_direction_advice()
    print(f"吉利方位: {[d['direction'] for d in result['lucky_directions']]}")
