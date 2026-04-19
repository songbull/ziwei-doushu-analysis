"""
改运建议单元测试
测试逢凶化吉、方位建议、移星换斗等
"""

import unittest
from ziwei.advisor.fengxiong_jiming import FengxiongJimingAnalyzer
from ziwei.advisor.yixing_huandou import YixingHuandou
from ziwei.advisor.location_advisor import LocationAdvisor


class TestFengxiongJiming(unittest.TestCase):
    """测试逢凶化吉分析器"""
    
    def setUp(self):
        self.natal_plate = {
            "ming_gong_dizhi": "子",
            "shen_gong_dizhi": "午",
            "palaces": {
                "子": {"name": "命宫", "main_stars": [{"name": "紫微"}]}
            }
        }
        self.bingdian = [{"palace_dizhi": "午"}]
        self.analyzer = FengxiongJimingAnalyzer(self.natal_plate, self.bingdian)
    
    def test_get_lucky_directions(self):
        """测试吉利方位"""
        directions = self.analyzer.get_lucky_directions()
        self.assertGreater(len(directions), 0)
        self.assertEqual(directions[0]["dizhi"], "子")
        self.assertEqual(directions[0]["direction"], "北")
    
    def test_yixing_huandou(self):
        """测试移星换斗"""
        result = self.analyzer.yixing_huandou("午")
        self.assertEqual(result["method"], "移星换斗")
        self.assertEqual(result["liuhe_palace"], "未")
    
    def test_generate_jiming_advice(self):
        """测试改运建议生成"""
        advice = self.analyzer.generate_jiming_advice(2026)
        self.assertGreater(len(advice), 0)


class TestYixingHuandou(unittest.TestCase):
    """测试移星换斗术"""
    
    def setUp(self):
        self.huandou = YixingHuandou()
    
    def test_find_huandou_solution(self):
        """测试化解方案"""
        result = self.huandou.find_huandou_solution("午")
        self.assertEqual(result["unlucky_palace"], "午")
        self.assertEqual(result["unlucky_direction"], "南")
        self.assertGreater(len(result["solutions"]), 0)
    
    def test_liuhe_relation(self):
        """测试六合关系"""
        self.assertEqual(self.huandou.LIUHE["午"], "未")
        self.assertEqual(self.huandou.LIUHE["子"], "丑")


class TestLocationAdvisor(unittest.TestCase):
    """测试方位建议器"""
    
    def setUp(self):
        self.natal_plate = {
            "ming_gong_dizhi": "子",
            "shen_gong_dizhi": "午",
            "palaces": {
                "子": {"name": "命宫", "main_stars": [{"name": "紫微"}]}
            }
        }
        self.advisor = LocationAdvisor(self.natal_plate)
    
    def test_get_ming_gong_direction(self):
        """测试命宫方位"""
        result = self.advisor.get_ming_gong_direction()
        self.assertEqual(result["dizhi"], "子")
        self.assertEqual(result["direction"], "北")
    
    def test_get_all_lucky_directions(self):
        """测试所有吉利方位"""
        directions = self.advisor.get_all_lucky_directions()
        self.assertGreater(len(directions), 0)


if __name__ == "__main__":
    unittest.main()
