"""
DoujunCalculator - 斗君与流月计算器

计算斗君宫位和流月分布

原著依据:
- 斗君计算: 第428行 - "斗君是流月的正月"
- 斗君公式: 寅年正月斗君在子，顺数到生月，逆数到生时
- 流月分布: 从斗君宫起正月，顺行十二宫
"""

from typing import List, Tuple, Dict
from dataclasses import dataclass


@dataclass
class LiuyueInfo:
    """流月信息"""

    month: int  # 农历月份（1-12）
    month_name: str  # 月份名称（正月、二月...）
    palace_dizhi: str  # 宫位地支
    palace_index: int  # 宫位索引（0-11）


class DoujunCalculator:
    """
    斗君与流月计算器

    计算流年斗君和流月宫位分布
    """

    # 地支
    DIZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

    # 月份名称
    MONTH_NAMES = [
        "正月",
        "二月",
        "三月",
        "四月",
        "五月",
        "六月",
        "七月",
        "八月",
        "九月",
        "十月",
        "十一月",
        "腊月",
    ]

    # 流年起斗君表（原著第428行）
    # 根据流年地支和生月，确定斗君宫位
    def calculate_doujun(
        self, liunian_dizhi: str, birth_month: int, birth_shichen: str
    ) -> Tuple[str, int]:
        """
        计算斗君宫位

        算法（原著第428行）:
        1. 寅年正月斗君在子宫
        2. 顺数到生月（从子开始，数到出生月份）
        3. 逆数到生时（从生月宫位，逆数到出生时辰）

        Args:
            liunian_dizhi: 流年地支
            birth_month: 出生月份（1-12）
            birth_shichen: 出生时辰地支

        Returns:
            (斗君宫位地支, 宫位索引)
        """
        # 步骤1: 寅年正月斗君在子宫（索引0）
        # 根据流年地支调整起点
        liunian_index = self.DIZHI.index(liunian_dizhi)

        # 寅的索引是2，所以要调整到寅年起点的偏移
        # 寅年(2)正月斗君在子(0)
        yin_index = 2  # 寅的地支索引
        base_offset = (yin_index - liunian_index) % 12

        # 正月斗君位置
        zheng_yue_doujun_index = (0 + base_offset) % 12

        # 步骤2: 顺数到生月（从正月开始，顺数birth_month-1宫）
        # 顺数 = 顺时针 = 索引增加
        birth_month_offset = birth_month - 1
        after_month_index = (zheng_yue_doujun_index + birth_month_offset) % 12

        # 步骤3: 逆数到生时（从生月宫位逆数到时辰）
        # 逆数 = 逆时针 = 索引减少
        shichen_index = self.DIZHI.index(birth_shichen)
        # 计算从after_month_index逆数到shichen_index的步数
        # 逆数步数 = (after_month_index - shichen_index) % 12 的正数形式
        # 从生月宫位逆数n步后到达时辰地支
        steps_to_shichen = (after_month_index - shichen_index) % 12
        # 斗君位置 = 从子宫(0)逆数相同的步数
        doujun_index = (0 + steps_to_shichen) % 12

        doujun_dizhi = self.DIZHI[doujun_index]

        return doujun_dizhi, doujun_index

    def calculate_liuyue_distribution(self, doujun_dizhi: str) -> List[LiuyueInfo]:
        """
        计算流月分布

        从斗君宫起正月，顺行十二宫

        Args:
            doujun_dizhi: 斗君宫位地支

        Returns:
            12个月的流月信息列表
        """
        doujun_index = self.DIZHI.index(doujun_dizhi)

        liuyue_list = []
        for i in range(12):
            # 从斗君宫顺行（索引增加）
            palace_index = (doujun_index + i) % 12
            palace_dizhi = self.DIZHI[palace_index]

            liuyue_info = LiuyueInfo(
                month=i + 1,
                month_name=self.MONTH_NAMES[i],
                palace_dizhi=palace_dizhi,
                palace_index=palace_index,
            )
            liuyue_list.append(liuyue_info)

        return liuyue_list

    def calculate_liunian_doujun_liuyue(
        self, liunian_dizhi: str, birth_month: int, birth_shichen: str
    ) -> Dict:
        """
        计算完整流年斗君和流月信息

        Args:
            liunian_dizhi: 流年地支
            birth_month: 出生月份
            birth_shichen: 出生时辰

        Returns:
            包含斗君和流月分布的字典
        """
        # 计算斗君
        doujun_dizhi, doujun_index = self.calculate_doujun(
            liunian_dizhi, birth_month, birth_shichen
        )

        # 计算流月分布
        liuyue_list = self.calculate_liuyue_distribution(doujun_dizhi)

        return {
            "liunian_dizhi": liunian_dizhi,
            "birth_month": birth_month,
            "birth_shichen": birth_shichen,
            "doujun_dizhi": doujun_dizhi,
            "doujun_index": doujun_index,
            "doujun_description": f"{liunian_dizhi}年斗君在{doujun_dizhi}宫",
            "liuyue_distribution": [
                {
                    "month": ly.month,
                    "month_name": ly.month_name,
                    "palace_dizhi": ly.palace_dizhi,
                    "palace_index": ly.palace_index,
                }
                for ly in liuyue_list
            ],
        }

    def get_liuyue_palace_for_month(self, doujun_dizhi: str, target_month: int) -> str:
        """
        获取指定月份的流月宫位

        Args:
            doujun_dizhi: 斗君宫位
            target_month: 目标月份（1-12）

        Returns:
            宫位地支
        """
        liuyue_list = self.calculate_liuyue_distribution(doujun_dizhi)

        for ly in liuyue_list:
            if ly.month == target_month:
                return ly.palace_dizhi

        # 默认返回斗君宫
        return doujun_dizhi


# 测试代码
if __name__ == "__main__":
    calc = DoujunCalculator()

    # 示例: 寅年6月戌时生
    result = calc.calculate_liunian_doujun_liuyue("寅", 6, "戌")
    print(f"流年: {result['liunian_dizhi']}年")
    print(f"出生月: {result['birth_month']}月")
    print(f"出生时辰: {result['birth_shichen']}时")
    print(f"斗君: {result['doujun_dizhi']}宫")
    print(f"\n流月分布:")
    for ly in result["liuyue_distribution"]:
        print(f"  {ly['month_name']}: {ly['palace_dizhi']}宫")

    # 验证: 寅年正月斗君在子（根据原著第428行）
    print("\n验证原著第428行:")
    for year in [
        "寅",
        "卯",
        "辰",
        "巳",
        "午",
        "未",
        "申",
        "酉",
        "戌",
        "亥",
        "子",
        "丑",
    ]:
        doujun, _ = calc.calculate_doujun(year, 1, "子")
        print(f"  {year}年正月斗君在: {doujun}宫")
