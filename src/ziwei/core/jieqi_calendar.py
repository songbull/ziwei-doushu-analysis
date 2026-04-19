#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
节气四柱计算模块
基于精确的节气数据库计算节气版本四柱
"""

import json
import os
from typing import Dict, Tuple, Optional
from datetime import datetime

# 加载节气数据库
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "..", "data")
JIEQI_DB_FILE = os.path.join(DATA_DIR, "jieqi_database_1900_2050.json")


def load_jieqi_database() -> Dict:
    """加载节气数据库"""
    with open(JIEQI_DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# 全局加载
try:
    JIEQI_DB = load_jieqi_database()
except FileNotFoundError:
    JIEQI_DB = {}

# 天干地支序列
TIANGAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
DIZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

# 五虎遁起月诀：甲己之年丙作首，乙庚之岁戊为头，丙辛之年寻庚起，丁壬壬位顺行流，戊癸之年何方发，甲寅之上好追求
WUHU_MAP = {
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


def find_jieqi_for_date(year: int, month: int, day: int) -> Tuple[str, int]:
    """
    查找某日期所在的节气区间

    Returns:
        (节气名称, 节气月序号1-12)
    """
    if not JIEQI_DB:
        return None, 0

    year_str = str(year)
    if year_str not in JIEQI_DB.get("years", {}):
        return None, 0

    year_data = JIEQI_DB["years"][year_str]
    target_date = f"{year:04d}{month:02d}{day:02d}"

    # 节气月份映射
    month_map = JIEQI_DB.get("jieqi_month_map", {})

    # 按日期排序节气
    sorted_jieqi = sorted(year_data.items(), key=lambda x: x[1]["date"])

    # 找到当前日期所在的节气区间
    prev_jieqi_name = None
    prev_jieqi_month = 0

    for jieqi_name, jieqi_data in sorted_jieqi:
        jieqi_date = jieqi_data["date"]

        if jieqi_date <= target_date:
            prev_jieqi_name = jieqi_name
            prev_jieqi_month = month_map.get(jieqi_name, 0)
        else:
            break

    return prev_jieqi_name, prev_jieqi_month


def get_jieqi_month_ganzhi(year_tiangan: str, jieqi_month: int) -> str:
    """
    计算节气版本的月柱干支

    Args:
        year_tiangan: 年干
        jieqi_month: 节气月序号（1-12，立春开始为1月）

    Returns:
        月柱干支
    """
    if jieqi_month == 0:
        return "未知"

    # 五虎遁起月诀
    month_stem_start = WUHU_MAP[year_tiangan]
    month_stem_idx = (month_stem_start + jieqi_month - 1) % 10

    # 月支：正月寅(2)，二月卯(3)...十二月丑(1)
    # 节气月：1月(立春)=寅，2月(惊蛰)=卯...
    month_branch_idx = (jieqi_month + 1) % 12  # 1→寅(2), 2→卯(3)...

    return TIANGAN[month_stem_idx] + DIZHI[month_branch_idx]


def get_jieqi_year_ganzhi(
    solar_year: int, solar_month: int, solar_day: int
) -> Tuple[str, bool]:
    """
    计算节气版本的年柱干支（以立春为界）

    Returns:
        (年柱干支, 是否已过立春)
    """
    # 按公历年初始化，后续根据立春日期调整
    lunar_year = solar_year

    # 检查是否已过立春
    year_str = str(solar_year)
    if year_str in JIEQI_DB.get("years", {}):
        lichun_data = JIEQI_DB["years"][year_str].get("立春", {})
        if lichun_data:
            lichun_date = lichun_data["date"]  # YYYYMMDD
            target_date = f"{solar_year:04d}{solar_month:02d}{solar_day:02d}"

            if target_date >= lichun_date:
                # 已过立春，年柱为当前农历年
                year_index = (lunar_year - 4) % 60
                tiangan_idx = year_index % 10
                dizhi_idx = year_index % 12
                return TIANGAN[tiangan_idx] + DIZHI[dizhi_idx], True
            else:
                # 未过立春，年柱为上一年
                year_index = (lunar_year - 1 - 4) % 60
                tiangan_idx = year_index % 10
                dizhi_idx = year_index % 12
                return TIANGAN[tiangan_idx] + DIZHI[dizhi_idx], False

    # 默认按农历年计算
    year_index = (lunar_year - 4) % 60
    return TIANGAN[year_index % 10] + DIZHI[year_index % 12], True


def get_jieqi_sizhu(
    solar_year: int,
    solar_month: int,
    solar_day: int,
    hour_branch: str,
    lunar_day_ganzhi: str,
) -> Dict[str, str]:
    """
    计算节气版本四柱

    Args:
        solar_year/month/day: 公历日期
        hour_branch: 时支
        lunar_day_ganzhi: 日柱干支（与非节气版本相同）

    Returns:
        节气版本四柱
    """
    # 节气年柱
    year_ganzhi, after_lichun = get_jieqi_year_ganzhi(
        solar_year, solar_month, solar_day
    )

    # 节气月柱
    jieqi_name, jieqi_month = find_jieqi_for_date(solar_year, solar_month, solar_day)
    month_ganzhi = (
        get_jieqi_month_ganzhi(year_ganzhi[0], jieqi_month)
        if jieqi_month > 0
        else "未知"
    )

    # 日柱（与非节气版本相同）
    day_ganzhi = lunar_day_ganzhi

    # 时柱（与非节气版本相同，基于日柱日干）
    from ziwei.core.lunar_calendar import LunarCalendar

    hour_ganzhi = LunarCalendar.get_hour_ganzhi(day_ganzhi[0], hour_branch)

    return {
        "年柱": year_ganzhi,
        "月柱": month_ganzhi,
        "日柱": day_ganzhi,
        "时柱": hour_ganzhi,
        "节气信息": {
            "当前节气": jieqi_name,
            "节气月": jieqi_month,
            "已过立春": after_lichun,
        },
    }


if __name__ == "__main__":
    # 测试1987年12月20日
    result = get_jieqi_sizhu(1987, 12, 20, "辰", "癸酉")
    print("1987年12月20日节气版本四柱：")
    for key, value in result.items():
        print(f"  {key}: {value}")
