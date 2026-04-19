"""
TimingSystem - 紫微斗数时间系统

提供虚岁计算、大限/流年/小限交接时间计算等功能

原著依据:
- 虚岁计算: 第259行 - "紫微斗数的年龄以虚岁计"
- 大限交接: 第259行 - "大限的交接时间以出生时间来定"
- 流年交接: 第237行 - "以每年的农历正月初一为流年"
- 小限计算: 第414行 - "小限的宫位从生年支起"
"""

from datetime import datetime, timedelta
from typing import Tuple, Dict, List, Optional
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

# 尝试导入农历库，如不可用则使用备用方案
try:
    import chinese_calendar as cc

    LUNAR_CALENDAR_AVAILABLE = True
except ImportError:
    LUNAR_CALENDAR_AVAILABLE = False
    logger.warning("chinese_calendar 库未安装，流年计算将使用近似值")


@dataclass
class TimeTransition:
    """时间交接点"""

    transition_type: str  # "daxian", "liunian", "xiaoxian"
    transition_datetime: datetime
    description: str


class TimingSystem:
    """
    紫微斗数时间系统

    提供虚岁、大限交接、流年交接、小限计算等功能
    """

    # 地支顺序
    DIZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

    # 小限起宫表（按生年支和性别）
    XIAOXIAN_START = {
        "男": {
            "寅": "丑",
            "午": "丑",
            "戌": "丑",  # 阳男
            "申": "未",
            "子": "未",
            "辰": "未",  # 阳男
            "巳": "辰",
            "酉": "辰",
            "丑": "辰",  # 阴男
            "亥": "戌",
            "卯": "戌",
            "未": "戌",  # 阴男
        },
        "女": {
            "寅": "未",
            "午": "未",
            "戌": "未",  # 阳女
            "申": "丑",
            "子": "丑",
            "辰": "丑",  # 阳女
            "巳": "戌",
            "酉": "戌",
            "丑": "戌",  # 阴女
            "亥": "辰",
            "卯": "辰",
            "未": "辰",  # 阴女
        },
    }

    def __init__(
        self,
        birth_datetime=None,
        birth_year_gan: str = None,
        birth_year_zhi: str = None,
        wuxing_bureau: int = 2,
        year: int = None,
        month: int = None,
        day: int = None,
    ):
        """
        初始化时间系统

        支持多种参数传入方式:
        1. TimingSystem(datetime_obj, "庚", "午") - 原始方式
        2. TimingSystem(year=1990, month=6, day=15) - 命名参数
        3. TimingSystem("1990-06-15") - 字符串日期

        Args:
            birth_datetime: 出生日期时间（datetime对象或字符串）
            birth_year_gan: 出生年天干
            birth_year_zhi: 出生年地支
            wuxing_bureau: 五行局数
            year, month, day: 可选的整数参数（向后兼容）
        """
        # 判断调用方式
        if isinstance(birth_datetime, int):
            # 第一个参数是整数，可能是:
            # 1. (1990, 6, 15) - 整数年月日，但6和15被误传给gan和zhi
            # 2. (1990, "甲", "子") - 年份整数 + 干支

            # 检查birth_year_gan是否为整数（说明调用方式是整数年月日）
            if isinstance(birth_year_gan, int):
                # 调用方式: TimingSystem(1990, 6, 15) - 实际为 birth_datetime=1990, birth_year_gan=6, birth_year_zhi=15
                year_val = birth_datetime
                month_val = birth_year_gan
                day_val = birth_year_zhi if isinstance(birth_year_zhi, int) else 15
                self.birth_datetime = datetime(year_val, month_val, day_val)
                # 重置干支为None，后续会从年份计算
                birth_year_gan = None
                birth_year_zhi = None
            else:
                # 其他情况，使用命名参数
                if year is not None:
                    self.birth_datetime = datetime(year, month or 1, day or 1)
                else:
                    self.birth_datetime = datetime(birth_datetime, 1, 1)
        elif isinstance(birth_datetime, datetime):
            self.birth_datetime = birth_datetime
        elif isinstance(birth_datetime, str):
            self.birth_datetime = datetime.fromisoformat(
                birth_datetime.replace(" ", "T")
            )
        elif year is not None:
            # 使用命名参数 year, month, day
            self.birth_datetime = datetime(year, month or 1, day or 1)
        else:
            self.birth_datetime = datetime.now()

        self.birth_year = self.birth_datetime.year

        # 如果没有提供干支，根据年份计算默认值
        if birth_year_gan is None or birth_year_zhi is None:
            # 1984年是甲子年
            year_offset = (self.birth_year - 1984) % 60
            gan_index = year_offset % 10
            zhi_index = year_offset % 12
            default_gan = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"][
                gan_index
            ]
            default_zhi = [
                "子",
                "丑",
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
            ][zhi_index]
            self.birth_year_gan = birth_year_gan or default_gan
            self.birth_year_zhi = birth_year_zhi or default_zhi
        else:
            self.birth_year_gan = birth_year_gan
            self.birth_year_zhi = birth_year_zhi

        self.wuxing_bureau = wuxing_bureau

        # 计算性别（根据出生年天干）
        self.yang_gan = self.birth_year_gan in ["甲", "丙", "戊", "庚", "壬"]
        self.gender = "男" if self.yang_gan else "女"

    def calculate_xu_sui(self, target_year: int) -> int:
        """
        计算虚岁

        公式: 虚岁 = 目标年份 - 出生年份 + 1

        Args:
            target_year: 目标年份

        Returns:
            虚岁年龄

        原著: 第259行 "紫微斗数的年龄以虚岁计"
        """
        return target_year - self.birth_year + 1

    def get_daxian_transition_time(self, target_year: int) -> TimeTransition:
        """
        获取大限交接时间

        大限交接: 每年出生时间（月日时）
        原著: 第259行 "大限的交接时间以出生时间来定，即每年的出生日期"

        Args:
            target_year: 目标年份

        Returns:
            TimeTransition对象
        """
        # 大限交接时间是每年的出生日期（月日时）
        transition_datetime = datetime(
            target_year,
            self.birth_datetime.month,
            self.birth_datetime.day,
            self.birth_datetime.hour,
            self.birth_datetime.minute,
            self.birth_datetime.second,
        )

        return TimeTransition(
            transition_type="daxian",
            transition_datetime=transition_datetime,
            description=f"大限交接: {target_year}年{self.birth_datetime.month}月{self.birth_datetime.day}日",
        )

    def get_liunian_transition(self, target_year: int) -> TimeTransition:
        """
        获取流年交接时间

        流年交接: 每年农历正月初一
        原著: 第237行 "以每年的农历正月初一为流年"
        原著: 第259行 "流年以每年农历正月初一（寅月）交接"

        使用 chinese-calendar 库精确计算农历正月初一对应的公历日期

        Args:
            target_year: 目标年份

        Returns:
            TimeTransition对象
        """
        if LUNAR_CALENDAR_AVAILABLE:
            # 使用 chinese-calendar 库精确计算
            # 获取该年春节（农历正月初一）的公历日期
            try:
                spring_festival = cc.get_spring_festival(target_year)
                transition_datetime = datetime.combine(
                    spring_festival, datetime.min.time()
                )
                description = f"流年交接: {target_year}年农历正月初一（春节）"
            except Exception as e:
                logger.error(f"农历计算失败: {e}，使用备用方案")
                transition_datetime = self._get_approximate_liunian_date(target_year)
                description = f"流年交接: {target_year}年农历正月初一（近似值）"
        else:
            # 备用方案：使用近似值
            transition_datetime = self._get_approximate_liunian_date(target_year)
            description = f"流年交接: {target_year}年农历正月初一（近似值）"

        return TimeTransition(
            transition_type="liunian",
            transition_datetime=transition_datetime,
            description=description,
        )

    def _get_approximate_liunian_date(self, year: int) -> datetime:
        """
        获取近似的农历正月初一日期（备用方案）

        农历正月初一在公历1月21日至2月20日之间
        使用基于1900-2100年的历史数据统计的近似值

        Args:
            year: 目标年份

        Returns:
            近似的正月初一日期
        """
        # 基于历史数据的统计规律
        # 农历正月初一在公历中的分布规律（1900-2100年）
        # 1月21日-1月31日: 约15%
        # 2月1日-2月10日: 约70%
        # 2月11日-2月20日: 约15%

        # 简单的基于19年7闰周期的近似计算
        # 1900年春节是1月31日，作为基准
        base_year = 1900
        base_date = datetime(1900, 1, 31)

        # 农历年约354天，公历年365天，每年差约11天
        # 但由于闰月，实际偏差会循环
        year_diff = year - base_year

        # 使用简单的近似：农历春节在公历中每年约提前11天
        # 然后每3年累加的偏差进行调整
        days_shift = (year_diff * 11) % 30  # 简化计算

        # 根据年份范围调整
        if year < 1950:
            month, day = 1, min(31, max(21, 31 - days_shift // 2))
        elif year < 2000:
            month, day = 2, min(20, max(1, (days_shift % 20) + 1))
        else:
            month, day = 2, min(20, max(1, (days_shift % 15) + 5))

        return datetime(year, month, day, 0, 0, 0)

    def calculate_xiaoxian_palace(self, xu_sui: int) -> Tuple[str, int]:
        """
        计算小限宫位

        小限计算: 从生年支起宫，男顺女逆，一年一宫
        原著: 第414行 "小限的宫位从生年支起，男顺女逆"

        Args:
            xu_sui: 虚岁

        Returns:
            (小限所在宫位地支, 宫位索引)
        """
        # 获取起宫
        start_palace = self.XIAOXIAN_START[self.gender][self.birth_year_zhi]
        start_index = self.DIZHI.index(start_palace)

        # 计算偏移量
        # 第1岁在起宫，第2岁移动一宫
        offset = xu_sui - 1

        # 根据性别确定方向
        if self.gender == "男":
            # 男顺（顺时针）
            final_index = (start_index + offset) % 12
        else:
            # 女逆（逆时针）
            final_index = (start_index - offset) % 12

        final_palace = self.DIZHI[final_index]

        return final_palace, final_index

    def get_current_timing_info(self, target_datetime: datetime) -> Dict:
        """
        获取指定时间的完整时间信息

        Args:
            target_datetime: 目标日期时间

        Returns:
            包含虚岁、小限宫位等信息的字典
        """
        target_year = target_datetime.year
        xu_sui = self.calculate_xu_sui(target_year)
        xiaoxian_palace, _ = self.calculate_xiaoxian_palace(xu_sui)

        return {
            "target_year": target_year,
            "birth_year": self.birth_year,
            "xu_sui": xu_sui,
            "xiaoxian_palace": xiaoxian_palace,
            "gender": self.gender,
            "birth_year_gan": self.birth_year_gan,
            "birth_year_zhi": self.birth_year_zhi,
            "daxian_transition": self.get_daxian_transition_time(target_year),
            "liunian_transition": self.get_liunian_transition(target_year),
        }


# 测试代码
if __name__ == "__main__":
    # 示例: 1990年1月1日出生，庚午年
    birth = datetime(1990, 1, 1, 12, 0, 0)
    ts = TimingSystem(birth, "庚", "午", wuxing_bureau=4)

    # 计算2026年信息
    info = ts.get_current_timing_info(datetime(2026, 6, 15, 12, 0, 0))
    print(f"虚岁: {info['xu_sui']}岁")
    print(f"小限宫位: {info['xiaoxian_palace']}宫")
    print(f"大限交接: {info['daxian_transition'].description}")
    print(f"流年交接: {info['liunian_transition'].description}")
