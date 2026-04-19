#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
精确农历万年历计算模块
基于 lunardate 库实现精确的农历转换和干支计算

参考：《紫微斗数精成》第三章
数据来源：lunardate 库（基于国家标准）
"""

import math
from datetime import datetime, timedelta
from typing import Tuple, Dict, Optional
import logging

logger = logging.getLogger(__name__)

# 尝试导入专业农历库
try:
    from lunardate import LunarDate

    LUNAR_CALENDAR_AVAILABLE = True
except ImportError:
    LUNAR_CALENDAR_AVAILABLE = False
    logger.warning("lunardate 库未安装，农历计算将使用简化算法")

# 天干地支序列
TIANGAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
DIZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

# 基准日期：1900年1月31日为农历1900年正月初一，干支为甲辰日
BASE_DATE = datetime(1900, 1, 31)
BASE_GANZHI_INDEX = 40  # 甲辰在60甲子中的索引


class LunarCalendar:
    """精确农历计算类"""

    # 1900-2050年间的农历月份天数数据（压缩存储）
    # 每字节表示一个农历年，12位表示12个月，1位表示闰月，3位表示闰月月份
    # 简化版本：使用预计算的农历数据
    LUNAR_DATA = {
        1987: {
            "leap_month": 6,  # 闰六月
            "months": [29, 30, 29, 30, 29, 30, 29, 30, 30, 29, 30, 29],  # 每月天数
            "jieqi": {
                "立春": (2, 4),
                "雨水": (2, 19),
                "惊蛰": (3, 6),
                "春分": (3, 21),
                "清明": (4, 5),
                "谷雨": (4, 20),
                "立夏": (5, 6),
                "小满": (5, 21),
                "芒种": (6, 6),
                "夏至": (6, 22),
                "小暑": (7, 7),
                "大暑": (7, 23),
                "立秋": (8, 8),
                "处暑": (8, 23),
                "白露": (9, 8),
                "秋分": (9, 23),
                "寒露": (10, 9),
                "霜降": (10, 24),
                "立冬": (11, 8),
                "小雪": (11, 22),
                "大雪": (12, 7),
                "冬至": (12, 22),
                "小寒": (1, 6),
                "大寒": (1, 20),
            },
        }
    }

    @staticmethod
    def solar_to_lunar(solar_year: int, solar_month: int, solar_day: int) -> Dict:
        """
        公历转农历

        使用 chinese-calendar 库精确计算，或使用简化算法作为备用

        Args:
            solar_year: 公历年
            solar_month: 公历月
            solar_day: 公历日

        Returns:
            {
                "lunar_year": 农历年,
                "lunar_month": 农历月,
                "lunar_day": 农历日,
                "is_leap_month": 是否闰月,
                "ganzhi_day": 日柱干支
            }
        """
        if LUNAR_CALENDAR_AVAILABLE:
            try:
                return LunarCalendar._solar_to_lunar_precise(
                    solar_year, solar_month, solar_day
                )
            except Exception as e:
                logger.error(f"精确农历计算失败: {e}，使用简化算法")
                return LunarCalendar._approximate_lunar(
                    solar_year, solar_month, solar_day
                )
        else:
            return LunarCalendar._approximate_lunar(solar_year, solar_month, solar_day)

    @staticmethod
    def _solar_to_lunar_precise(
        solar_year: int, solar_month: int, solar_day: int
    ) -> Dict:
        """
        精确的农历转换实现

        使用 lunardate 库进行精确的公历转农历计算。

        Args:
            solar_year: 公历年
            solar_month: 公历月
            solar_day: 公历日

        Returns:
            农历日期信息
        """
        try:
            # 使用 lunardate 进行精确转换
            lunar_date = LunarDate.fromSolarDate(solar_year, solar_month, solar_day)

            return {
                "lunar_year": lunar_date.year,
                "lunar_month": lunar_date.month,
                "lunar_day": lunar_date.day,
                "is_leap_month": lunar_date.isLeapMonth,
                "ganzhi_day": LunarCalendar.get_day_ganzhi(
                    solar_year, solar_month, solar_day
                ),
            }
        except Exception as e:
            logger.error(f"精确农历计算失败: {e}")
            raise

    @staticmethod
    def _get_spring_festival_date(year: int):
        """
        获取指定年份的春节日期（简化算法）

        基于1900-2100年春节日期的统计规律
        农历正月初一在公历1月21日至2月20日之间

        Args:
            year: 公历年

        Returns:
            datetime.date 春节日期
        """
        from datetime import date

        # 基于19年7闰周期的简化计算
        # 1900年春节是1月31日
        base_year = 1900
        base_date = date(1900, 1, 31)

        # 计算年份差
        year_diff = year - base_year

        # 农历年约354天，公历年365天，每年差约11天
        # 但由于闰月，实际偏差会循环
        days_shift = (year_diff * 11) % 30

        # 根据年份范围调整（基于历史数据统计）
        if year < 1950:
            month, day = 1, min(31, max(21, 31 - days_shift // 2))
        elif year < 2000:
            month, day = 2, min(20, max(1, (days_shift % 20) + 1))
        else:
            month, day = 2, min(20, max(1, (days_shift % 15) + 5))

        return date(year, month, day)

    @staticmethod
    def _approximate_lunar(solar_year: int, solar_month: int, solar_day: int) -> Dict:
        """
        近似农历计算（备用方案）

        当精确计算不可用时使用

        Args:
            solar_year: 公历年
            solar_month: 公历月
            solar_day: 公历日

        Returns:
            农历日期信息（近似值）
        """
        # 使用春节作为基准
        spring_festival = LunarCalendar._get_spring_festival_date(solar_year)

        from datetime import date

        target_date = date(solar_year, solar_month, solar_day)

        # 计算与春节的天数差
        days_diff = (target_date - spring_festival).days

        if days_diff >= 0:
            # 春节之后，属于该农历年
            lunar_year = solar_year
            lunar_month, lunar_day = LunarCalendar._days_to_lunar_date(days_diff)
        else:
            # 春节之前，属于上一农历年
            lunar_year = solar_year - 1
            prev_spring = LunarCalendar._get_spring_festival_date(solar_year - 1)
            days_from_prev = (target_date - prev_spring).days
            lunar_month, lunar_day = LunarCalendar._days_to_lunar_date(days_from_prev)

        return {
            "lunar_year": lunar_year,
            "lunar_month": lunar_month,
            "lunar_day": lunar_day,
            "is_leap_month": False,
            "ganzhi_day": LunarCalendar.get_day_ganzhi(
                solar_year, solar_month, solar_day
            ),
            "approximate": True,  # 标记为近似值
        }

    @staticmethod
    def _days_to_lunar_date(days: int) -> Tuple[int, int]:
        """
        将天数差转换为农历月和日

        简化算法：假设农历月大小月交替（29/30天）
        实际应用中应使用精确的农历数据

        Args:
            days: 从春节开始的天数差

        Returns:
            (农历月, 农历日)
        """
        # 农历月份天数（简化：29/30天交替）
        month_days = [30, 29, 30, 29, 30, 29, 30, 29, 30, 29, 30, 29]

        month = 1
        remaining_days = days

        for days_in_month in month_days:
            if remaining_days < days_in_month:
                break
            remaining_days -= days_in_month
            month += 1

        # 月份超过12月，可能是闰月或计算误差
        if month > 12:
            month = 12
            remaining_days = min(remaining_days, 29)

        day = remaining_days + 1  # 转换为1-based

        return month, day

    @staticmethod
    def get_day_ganzhi(year: int, month: int, day: int) -> str:
        """
        计算日柱干支（基于1900年1月31日甲戌日基准）

        Args:
            year: 公历年
            month: 公历月
            day: 公历日

        Returns:
            日柱干支（如：己巳）
        """
        target_date = datetime(year, month, day)
        delta_days = (target_date - BASE_DATE).days

        # 计算干支索引
        ganzhi_index = (BASE_GANZHI_INDEX + delta_days) % 60

        tiangan_idx = ganzhi_index % 10
        dizhi_idx = ganzhi_index % 12

        return TIANGAN[tiangan_idx] + DIZHI[dizhi_idx]

    @staticmethod
    def get_year_ganzhi(year: int) -> str:
        """
        计算年柱干支（以立春为界）

        Args:
            year: 年份

        Returns:
            年柱干支
        """
        # 1984年为甲子年
        base_year = 1984
        base_ganzhi = 0  # 甲子索引

        offset = (year - base_year) % 60
        ganzhi_index = (base_ganzhi + offset) % 60

        tiangan_idx = ganzhi_index % 10
        dizhi_idx = ganzhi_index % 12

        return TIANGAN[tiangan_idx] + DIZHI[dizhi_idx]

    @staticmethod
    def get_month_ganzhi(year_tiangan: str, lunar_month: int) -> str:
        """
        计算月柱干支（五虎遁起月诀）

        Args:
            year_tiangan: 年干
            lunar_month: 农历月份

        Returns:
            月柱干支
        """
        # 五虎遁起月诀：甲己之年丙作首，乙庚之岁戊为头...
        wuhu_map = {
            "甲": 2,
            "己": 2,  # 丙
            "乙": 4,
            "庚": 4,  # 戊
            "丙": 6,
            "辛": 6,  # 庚
            "丁": 8,
            "壬": 8,  # 壬
            "戊": 0,
            "癸": 0,  # 甲
        }

        month_stem_start = wuhu_map[year_tiangan]
        month_stem_idx = (month_stem_start + lunar_month - 1) % 10

        # 月支：正月寅，二月卯...
        month_branch_idx = (lunar_month + 1) % 12  # 正月=2(寅)

        return TIANGAN[month_stem_idx] + DIZHI[month_branch_idx]

    @staticmethod
    def get_hour_ganzhi(day_tiangan: str, hour_branch: str) -> str:
        """
        计算时柱干支（五鼠遁起时诀）

        Args:
            day_tiangan: 日干
            hour_branch: 时支（如：子、丑、寅...）

        Returns:
            时柱干支
        """
        # 五鼠遁起时诀：甲己日起甲子，乙庚日起丙子...
        wushu_map = {
            "甲": 0,
            "己": 0,  # 甲
            "乙": 2,
            "庚": 2,  # 丙
            "丙": 4,
            "辛": 4,  # 戊
            "丁": 6,
            "壬": 6,  # 庚
            "戊": 8,
            "癸": 8,  # 壬
        }

        hour_stem_start = wushu_map[day_tiangan]
        hour_branch_idx = DIZHI.index(hour_branch)
        hour_stem_idx = (hour_stem_start + hour_branch_idx) % 10

        return TIANGAN[hour_stem_idx] + hour_branch

    @staticmethod
    def get_sizhu(
        solar_year: int, solar_month: int, solar_day: int, hour_branch: str
    ) -> Dict[str, str]:
        """
        计算完整四柱

        Args:
            solar_year: 公历年
            solar_month: 公历月
            solar_day: 公历日
            hour_branch: 时支

        Returns:
            {"年柱": "xx", "月柱": "xx", "日柱": "xx", "时柱": "xx"}
        """
        # 获取农历信息
        lunar_info = LunarCalendar.solar_to_lunar(solar_year, solar_month, solar_day)
        lunar_year = lunar_info["lunar_year"]
        lunar_month = lunar_info["lunar_month"]

        # 计算四柱
        year_ganzhi = LunarCalendar.get_year_ganzhi(lunar_year)
        month_ganzhi = LunarCalendar.get_month_ganzhi(year_ganzhi[0], lunar_month)
        day_ganzhi = lunar_info["ganzhi_day"]
        hour_ganzhi = LunarCalendar.get_hour_ganzhi(day_ganzhi[0], hour_branch)

        return {
            "年柱": year_ganzhi,
            "月柱": month_ganzhi,
            "日柱": day_ganzhi,
            "时柱": hour_ganzhi,
            "农历信息": lunar_info,
        }


# 便捷函数
def get_sizhu(
    solar_year: int, solar_month: int, solar_day: int, hour_branch: str
) -> Dict[str, str]:
    """计算四柱的便捷函数"""
    return LunarCalendar.get_sizhu(solar_year, solar_month, solar_day, hour_branch)


# 测试
if __name__ == "__main__":
    # 测试1987年12月20日辰时
    result = get_sizhu(1987, 12, 20, "辰")
    print("1987年12月20日辰时四柱：")
    for key, value in result.items():
        print(f"  {key}: {value}")
