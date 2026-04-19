"""
SihuaTracker - 四化跟踪器

跟踪本命、大限、流年的四化飞星关系
原著依据：紫微斗数精成四化章节
"""

from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from enum import Enum


class SihuaType(Enum):
    """四化类型"""

    HUA_LU = "化禄"
    HUA_QUAN = "化权"
    HUA_KE = "化科"
    HUA_JI = "化忌"


@dataclass
class SihuaRecord:
    """四化记录"""

    sihua_type: SihuaType
    star: str
    source_gan: str
    source_palace: str
    target_palace: Optional[str] = None


class SihuaTracker:
    """
    四化跟踪器

    跟踪四化飞星，检测叠用、冲原局病点等
    """

    # 四化表（天干→四化）
    SIHUA_TABLE = {
        "甲": {"禄": "廉贞", "权": "破军", "科": "武曲", "忌": "太阳"},
        "乙": {"禄": "天机", "权": "天梁", "科": "紫微", "忌": "太阴"},
        "丙": {"禄": "天同", "权": "天机", "科": "文昌", "忌": "廉贞"},
        "丁": {"禄": "太阴", "权": "天同", "科": "天机", "忌": "巨门"},
        "戊": {"禄": "贪狼", "权": "太阴", "科": "右弼", "忌": "天机"},
        "己": {"禄": "武曲", "权": "贪狼", "科": "天梁", "忌": "文曲"},
        "庚": {"禄": "太阳", "权": "武曲", "科": "太阴", "忌": "天同"},
        "辛": {"禄": "巨门", "权": "太阳", "科": "文曲", "忌": "文昌"},
        "壬": {"禄": "天梁", "权": "紫微", "科": "左辅", "忌": "武曲"},
        "癸": {"禄": "破军", "权": "巨门", "科": "太阴", "忌": "贪狼"},
    }

    def __init__(self, natal_plate: Dict):
        """
        初始化四化跟踪器

        Args:
            natal_plate: 本命盘
        """
        self.natal_plate = natal_plate
        self.natal_sihua = self._calculate_sihua(natal_plate.get("year_gan", "甲"))

    def _calculate_sihua(self, tiangan: str) -> Dict[str, str]:
        """计算某天干四化"""
        return self.SIHUA_TABLE.get(tiangan, {})

    def track_sihua_overlap(self, daxian_gan: str, liunian_gan: str) -> List[Dict]:
        """
        跟踪四化叠用

        检测本命、大限、流年四化的重叠

        Args:
            daxian_gan: 大限天干
            liunian_gan: 流年天干

        Returns:
            叠用记录列表
        """
        daxian_sihua = self._calculate_sihua(daxian_gan)
        liunian_sihua = self._calculate_sihua(liunian_gan)

        overlaps = []

        # 检查叠禄（化禄重叠）
        if self.natal_sihua.get("禄") == daxian_sihua.get("禄"):
            overlaps.append(
                {
                    "type": "叠禄",
                    "star": self.natal_sihua["禄"],
                    "layers": ["本命", "大限"],
                    "effect": "禄重，财运加倍",
                }
            )

        # 检查叠忌（化忌重叠）
        if self.natal_sihua.get("忌") == daxian_sihua.get("忌"):
            overlaps.append(
                {
                    "type": "叠忌",
                    "star": self.natal_sihua["忌"],
                    "layers": ["本命", "大限"],
                    "effect": "忌重，阻碍加倍",
                }
            )

        # 检查叠忌（本命+流年）
        if self.natal_sihua.get("忌") == liunian_sihua.get("忌"):
            overlaps.append(
                {
                    "type": "叠忌",
                    "star": self.natal_sihua["忌"],
                    "layers": ["本命", "流年"],
                    "effect": "年度大忌",
                }
            )

        return overlaps

    def check_hua_clash_bingdian(
        self, daxian_gan: str, bingdian_dizhis: List[str]
    ) -> List[Dict]:
        """
        检查化忌是否冲原局病点

        Args:
            daxian_gan: 大限天干
            bingdian_dizhis: 病点宫位列表

        Returns:
            冲克记录
        """
        daxian_sihua = self._calculate_sihua(daxian_gan)
        hua_ji_star = daxian_sihua.get("忌", "")

        clashes = []

        # 查找化忌星所在宫位
        for palace_dizhi, palace_data in self.natal_plate.get("palaces", {}).items():
            main_stars = [s.get("name", "") for s in palace_data.get("main_stars", [])]

            if hua_ji_star in main_stars:
                # 检查是否冲克原局病点
                if palace_dizhi in bingdian_dizhis:
                    clashes.append(
                        {
                            "type": "化忌入病点",
                            "star": hua_ji_star,
                            "palace": palace_dizhi,
                            "effect": "该限需特别注意健康",
                        }
                    )

        return clashes

    def predict_critical_years(
        self, daxian_gan: str, daxian_start_age: int
    ) -> List[int]:
        """
        预测大限内的关键年份

        原著依据：《紫微斗数精成》第26章
        关键年份判定标准：
        1. 大限化忌所冲的宫位对应的流年
        2. 本命化忌与大限化忌形成叠忌的流年
        3. 流年天干使四化冲照本命重要宫位的年份

        传统经验：大限的第三年、第六年、第九年往往是四化影响力最强的年份

        Args:
            daxian_gan: 大限天干
            daxian_start_age: 大限起始虚岁

        Returns:
            关键年份列表（按风险等级排序）
        """
        # 获取大限四化
        daxian_sihua = self._calculate_sihua(daxian_gan)
        daxian_hua_ji = daxian_sihua.get("忌", "")

        # 获取本命四化
        natal_hua_ji = self.natal_sihua.get("忌", "")

        critical_years = []

        # 标准：大限化忌与本命化忌是否相同（叠忌）
        if daxian_hua_ji == natal_hua_ji:
            # 叠忌年份：大限第1年影响最强
            critical_years.append(
                {
                    "year": daxian_start_age,
                    "risk_level": "高",
                    "reason": f"大限{daxian_gan}叠忌：{daxian_hua_ji}化忌",
                }
            )

        # 标准：根据大限天干计算四化影响力强的年份
        # 传统经验：大限的第3、6、9年往往是转折点
        turning_points = [2, 5, 8]  # 相对于大限起始年的偏移量

        # 根据天干五行属性调整
        # 甲乙木年：第3年木旺，影响力强
        # 丙丁火年：第6年火旺，影响力强
        # 戊己土年：第5年土旺，影响力居中
        # 庚辛金年：第8年金旺，影响力强
        # 壬癸水年：第1、6年水旺，影响力强

        wuxing_adjustments = {
            "甲": [2, 3, 6],  # 木
            "乙": [2, 3, 6],  # 木
            "丙": [2, 5, 6],  # 火
            "丁": [2, 5, 6],  # 火
            "戊": [1, 5, 9],  # 土
            "己": [1, 5, 9],  # 土
            "庚": [2, 6, 8],  # 金
            "辛": [2, 6, 8],  # 金
            "壬": [0, 5, 6],  # 水
            "癸": [0, 5, 6],  # 水
        }

        # 根据大限天干获取调整后的关键年份偏移量
        adjusted_offsets = wuxing_adjustments.get(daxian_gan, turning_points)

        for offset in adjusted_offsets:
            year = daxian_start_age + offset
            # 避免重复
            if not any(cy["year"] == year for cy in critical_years):
                critical_years.append(
                    {
                        "year": year,
                        "risk_level": "中",
                        "reason": f"大限{daxian_gan}第{offset + 1}年，四化影响力强",
                    }
                )

        # 提取年份列表（按风险等级排序）
        sorted_years = sorted(
            critical_years,
            key=lambda x: (0 if x["risk_level"] == "高" else 1, x["year"]),
        )

        return [cy["year"] for cy in sorted_years]


if __name__ == "__main__":
    sample_plate = {"year_gan": "甲", "palaces": {}}
    tracker = SihuaTracker(sample_plate)

    overlaps = tracker.track_sihua_overlap("丙", "庚")
    print(f"发现{len(overlaps)}个四化叠用")
