"""
LocationConverter - 位置与时辰转换器

根据出生地经度自动换算时辰

原著依据:
- 时辰计算: 根据出生地经度换算真太阳时
- 紫微斗数以真太阳时为准
"""

from typing import Tuple, Optional
from dataclasses import dataclass
import math


@dataclass
class LocationInfo:
    """位置信息"""

    longitude: float  # 经度
    latitude: float  # 纬度
    city_name: str  # 城市名
    timezone_offset: float  # 时区偏移（小时）


class LocationConverter:
    """
    位置与时辰转换器

    根据出生地经度自动换算时辰
    """

    # 北京时间基准经度（东经120度）
    BEIJING_LONGITUDE = 120.0

    # 每个时辰对应的经度范围（15度=1小时）
    DEGREES_PER_HOUR = 15.0

    # 时辰表（地支）
    SHICHEN = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

    # 时辰对应的时间段（小时）
    SHICHEN_HOURS = {
        "子": (23, 1),  # 23:00-01:00
        "丑": (1, 3),  # 01:00-03:00
        "寅": (3, 5),  # 03:00-05:00
        "卯": (5, 7),  # 05:00-07:00
        "辰": (7, 9),  # 07:00-09:00
        "巳": (9, 11),  # 09:00-11:00
        "午": (11, 13),  # 11:00-13:00
        "未": (13, 15),  # 13:00-15:00
        "申": (15, 17),  # 15:00-17:00
        "酉": (17, 19),  # 17:00-19:00
        "戌": (19, 21),  # 19:00-21:00
        "亥": (21, 23),  # 21:00-23:00
    }

    def calculate_true_solar_time(self, local_time: float, longitude: float) -> float:
        """
        计算真太阳时

        公式: 真太阳时 = 平太阳时 + (经度 - 120) / 15

        Args:
            local_time: 平太阳时（小时，0-24）
            longitude: 出生地经度

        Returns:
            真太阳时（小时）
        """
        # 经度差导致的时间差（每15度=1小时）
        longitude_diff = longitude - self.BEIJING_LONGITUDE
        time_diff = longitude_diff / self.DEGREES_PER_HOUR

        # 计算真太阳时
        true_solar_time = local_time + time_diff

        # 调整到0-24范围
        if true_solar_time < 0:
            true_solar_time += 24
        elif true_solar_time >= 24:
            true_solar_time -= 24

        return true_solar_time

    def hour_to_shichen(self, hour: int) -> str:
        """
        将小时转换为时辰（地支）

        Args:
            hour: 小时（0-23）

        Returns:
            时辰地支
        """
        for shichen, (start, end) in self.SHICHEN_HOURS.items():
            # 处理跨天的情况（子时23-1）
            if start > end:  # 跨天
                if hour >= start or hour < end:
                    return shichen
            else:
                if start <= hour < end:
                    return shichen

        # 默认返回子时（不应到达这里）
        return "子"

    def get_shichen_from_time(
        self, hour: int, minute: int, longitude: float
    ) -> Tuple[str, str]:
        """
        根据出生时间和经度获取时辰

        Args:
            hour: 小时
            minute: 分钟
            longitude: 经度

        Returns:
            (时辰地支, 时辰描述)
        """
        # 计算真太阳时
        local_time = hour + minute / 60.0
        true_solar_time = self.calculate_true_solar_time(local_time, longitude)

        # 转换为时辰
        true_hour = int(true_solar_time)
        shichen = self.hour_to_shichen(true_hour)

        # 生成描述
        description = (
            f"地方时{true_hour}:{int((true_solar_time % 1) * 60):02d} → {shichen}时"
        )

        return shichen, description

    def convert_location_to_shichen(
        self,
        hour: int,
        minute: int,
        longitude: float,
        latitude: float,
        city_name: str = "",
    ) -> dict:
        """
        完整的位置到时辰转换

        Args:
            hour: 出生小时
            minute: 出生分钟
            longitude: 经度
            latitude: 纬度
            city_name: 城市名（可选）

        Returns:
            包含转换结果的字典
        """
        shichen, description = self.get_shichen_from_time(hour, minute, longitude)

        local_time = hour + minute / 60.0
        true_solar_time = self.calculate_true_solar_time(local_time, longitude)

        return {
            "input_time": f"{hour:02d}:{minute:02d}",
            "longitude": longitude,
            "latitude": latitude,
            "city_name": city_name,
            "true_solar_hour": true_solar_time,
            "shichen": shichen,
            "shichen_index": self.SHICHEN.index(shichen),
            "description": description,
            "time_diff_minutes": (longitude - self.BEIJING_LONGITUDE) * 4,  # 每度4分钟
        }


# 测试代码
if __name__ == "__main__":
    converter = LocationConverter()

    # 测试北京（东经116.4度）
    result = converter.convert_location_to_shichen(12, 0, 116.4, 39.9, "北京")
    print(f"北京时间12:00 → {result['shichen']}时")
    print(f"时间差: {result['time_diff_minutes']:.1f}分钟")

    # 测试乌鲁木齐（东经87.6度）
    result = converter.convert_location_to_shichen(12, 0, 87.6, 43.8, "乌鲁木齐")
    print(f"\n乌鲁木齐时间12:00 → {result['shichen']}时")
    print(f"时间差: {result['time_diff_minutes']:.1f}分钟")

    # 测试上海（东经121.5度）
    result = converter.convert_location_to_shichen(12, 0, 121.5, 31.2, "上海")
    print(f"\n上海时间12:00 → {result['shichen']}时")
    print(f"时间差: {result['time_diff_minutes']:.1f}分钟")
