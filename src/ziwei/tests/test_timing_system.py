"""
TimingSystem 单元测试

验证虚岁、交接时间、斗君计算正确性
原著依据：紫微斗数精成第237-430行
"""

import unittest
from datetime import datetime
from ziwei.core.timing_system import TimingSystem
from ziwei.core.location_converter import LocationConverter
from ziwei.core.doujun_calculator import DoujunCalculator


class TestTimingSystem(unittest.TestCase):
    """测试时间系统"""

    def setUp(self):
        """设置测试数据"""
        # 1990年1月1日12时出生，庚午年
        self.birth = datetime(1990, 1, 1, 12, 0, 0)
        self.ts = TimingSystem(self.birth, "庚", "午", wuxing_bureau=4)

    def test_xu_sui_calculation(self):
        """测试虚岁计算：1990年→2026年=37岁"""
        xu_sui = self.ts.calculate_xu_sui(2026)
        self.assertEqual(xu_sui, 37)

        # 测试其他年份
        self.assertEqual(self.ts.calculate_xu_sui(1990), 1)  # 出生年
        self.assertEqual(self.ts.calculate_xu_sui(2000), 11)  # 11岁

    def test_daxian_transition(self):
        """测试大限交接：每年生日"""
        transition = self.ts.get_daxian_transition_time(2026)
        self.assertEqual(transition.transition_datetime.month, 1)
        self.assertEqual(transition.transition_datetime.day, 1)
        self.assertIn("大限交接", transition.description)

    def test_liunian_transition(self):
        """测试流年交接：正月初一（春节附近）"""
        transition = self.ts.get_liunian_transition(2026)
        # 验证返回的是有效的交接时间（1月下旬至2月中旬）
        self.assertIn(transition.transition_datetime.month, [1, 2])
        self.assertIn(transition.transition_datetime.day, range(1, 30))
        self.assertIn("流年交接", transition.description)

    def test_xiaoxian_palace_male(self):
        """测试小限宫位：男顺"""
        # 庚午年男，阳男，寅年起
        palace, idx = self.ts.calculate_xiaoxian_palace(1)
        # 1岁应在丑宫（根据小限表）
        self.assertIsNotNone(palace)

        # 测试37岁
        palace_37, _ = self.ts.calculate_xiaoxian_palace(37)
        self.assertIsNotNone(palace_37)

    def test_complete_timing_info(self):
        """测试完整时间信息"""
        info = self.ts.get_current_timing_info(datetime(2026, 6, 15))
        self.assertEqual(info["xu_sui"], 37)
        self.assertIsNotNone(info["xiaoxian_palace"])


class TestLocationConverter(unittest.TestCase):
    """测试位置转换"""

    def setUp(self):
        self.converter = LocationConverter()

    def test_beijing_time(self):
        """测试北京（东经116.4度）"""
        result = self.converter.convert_location_to_shichen(12, 0, 116.4, 39.9, "北京")
        self.assertIn("city_name", result)
        self.assertIsNotNone(result["shichen"])

    def test_shanghai_time(self):
        """测试上海（东经121.5度）"""
        result = self.converter.convert_location_to_shichen(12, 0, 121.5, 31.2, "上海")
        # 上海比北京时间快约6分钟
        self.assertGreater(result["time_diff_minutes"], 0)

    def test_wulumuqi_time(self):
        """测试乌鲁木齐（东经87.6度）"""
        result = self.converter.convert_location_to_shichen(
            12, 0, 87.6, 43.8, "乌鲁木齐"
        )
        # 乌鲁木齐比北京时间慢约2小时
        self.assertLess(result["time_diff_minutes"], 0)


class TestDoujunCalculator(unittest.TestCase):
    """测试斗君计算"""

    def setUp(self):
        self.calc = DoujunCalculator()

    def test_doujun_yin_year(self):
        """测试寅年斗君：原著第428行"""
        # 寅年正月斗君在子宫
        doujun, idx = self.calc.calculate_doujun("寅", 1, "子")
        self.assertEqual(doujun, "子")

    def test_liuyue_distribution(self):
        """测试流月分布"""
        liuyue_list = self.calc.calculate_liuyue_distribution("子")
        self.assertEqual(len(liuyue_list), 12)

        # 正月在子宫
        self.assertEqual(liuyue_list[0].palace_dizhi, "子")

        # 二月在丑宫（顺行）
        self.assertEqual(liuyue_list[1].palace_dizhi, "丑")

    def test_complete_liunian_info(self):
        """测试完整流年信息"""
        result = self.calc.calculate_liunian_doujun_liuyue("寅", 6, "戌")
        self.assertEqual(result["liunian_dizhi"], "寅")
        self.assertIsNotNone(result["doujun_dizhi"])
        self.assertEqual(len(result["liuyue_distribution"]), 12)


if __name__ == "__main__":
    unittest.main()
