"""
流年分析单元测试
测试凶格识别、流月分析等
"""

import unittest
from ziwei.analysis.specialized.xiongege_checker import XionggeChecker
from ziwei.analysis.specialized.liuyue_analyzer import LiuyueAnalyzer


class TestXionggeChecker(unittest.TestCase):
    """测试凶格识别器"""
    
    def setUp(self):
        self.natal_plate = {
            "palaces": {
                "子": {"main_stars": [{"name": "七杀"}], "sha_stars": [{"name": "擎羊"}]}
            }
        }
        self.checker = XionggeChecker(self.natal_plate)
    
    def test_qisha_chongfeng(self):
        """测试七杀重逢检测"""
        liunian = {"main_stars": [{"name": "七杀"}]}
        daxian = {"main_stars": [{"name": "七杀"}]}
        
        result = self.checker.check_qisha_chongfeng(liunian, daxian)
        self.assertIsNotNone(result)
        self.assertEqual(result.xiongge_type, "七杀重逢")
    
    def test_yangtuo_diebing(self):
        """测试羊陀迭并检测"""
        natal_sha = ["擎羊", "陀罗"]
        liunian_sha = ["擎羊"]
        
        result = self.checker.check_yangtuo_diebing(natal_sha, liunian_sha)
        self.assertIsNotNone(result)
        self.assertEqual(result.xiongge_type, "羊陀迭并")


class TestLiuyueAnalyzer(unittest.TestCase):
    """测试流月分析器"""
    
    def setUp(self):
        self.natal_plate = {"palaces": {"子": {"main_stars": [{"name": "紫微"}]}}}
        self.analyzer = LiuyueAnalyzer(self.natal_plate, "子")
    
    def test_calculate_liuyue_palace(self):
        """测试流月宫位计算"""
        palace = self.analyzer.calculate_liuyue_palace(1)
        self.assertEqual(palace, "子")  # 正月在斗君宫
        
        palace2 = self.analyzer.calculate_liuyue_palace(2)
        self.assertEqual(palace2, "丑")  # 二月顺行
    
    def test_analyze_liuyue(self):
        """测试流月分析"""
        result = self.analyzer.analyze_liuyue(1)
        self.assertEqual(result.month, 1)
        self.assertEqual(result.month_name, "正月")
        self.assertEqual(result.palace_dizhi, "子")


if __name__ == "__main__":
    unittest.main()
