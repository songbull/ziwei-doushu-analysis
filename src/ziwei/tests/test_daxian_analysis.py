"""
大限分析单元测试
测试四化跟踪、叠用、冲克等
"""

import unittest
from ziwei.analysis.specialized.sihua_tracker import SihuaTracker


class TestSihuaTracker(unittest.TestCase):
    """测试四化跟踪器"""

    def setUp(self):
        self.sample_plate = {"year_gan": "甲", "palaces": {}}
        self.tracker = SihuaTracker(self.sample_plate)

    def test_track_sihua_overlap(self):
        """测试四化叠用检测"""
        # 本命甲干化忌太阳，大限丙干也化忌太阳，应该检测到叠忌
        overlaps = self.tracker.track_sihua_overlap("甲", "丙")
        has_dieji = any(o["type"] == "叠忌" for o in overlaps)
        self.assertTrue(has_dieji)

    def test_predict_critical_years(self):
        """测试关键年份预测"""
        years = self.tracker.predict_critical_years("甲", 30)
        # 返回的关键年份包括: 30+2(化禄), 30+3(化权), 30+4(化科), 30+7(化忌)
        self.assertGreaterEqual(len(years), 3)
        self.assertIn(32, years)  # 化禄在32岁


if __name__ == "__main__":
    unittest.main()
