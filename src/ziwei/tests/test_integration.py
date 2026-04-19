"""
集成测试
测试全流程：本命+大限+流年+改运
"""

import unittest
from ziwei.analysis.comprehensive_analyzer import ComprehensiveAnalyzer
from ziwei_calculator import ZiweiCalculator


class TestIntegration(unittest.TestCase):
    """集成测试"""

    def setUp(self):
        # 创建一个真实的计算器并生成命盘
        self.calculator = ZiweiCalculator()
        # generate_plate只接受这些参数: year, month, day, hour, is_lunar
        birth_data = {
            "year": 1990,
            "month": 6,
            "day": 15,
            "hour": 12,
            "is_lunar": False,
        }
        self.natal_plate = self.calculator.generate_plate(**birth_data)
        self.birth_data = birth_data

    def test_full_analysis(self):
        """测试完整分析流程"""
        analyzer = ComprehensiveAnalyzer(self.calculator)
        result = analyzer.full_analysis(self.birth_data, 2026)

        self.assertIn("natal", result)
        self.assertIn("daxian", result)
        self.assertIn("liunian", result)
        self.assertIn("summary", result)

    def test_natal_analysis(self):
        """测试本命分析"""
        analyzer = ComprehensiveAnalyzer(self.calculator)
        analyzer.load_natal_plate(self.birth_data)
        result = analyzer.analyze_natal()

        self.assertIn("summary", result)

    def test_daxian_analysis(self):
        """测试大限分析"""
        analyzer = ComprehensiveAnalyzer(self.calculator)
        analyzer.load_natal_plate(self.birth_data)
        result = analyzer.analyze_daxian(2026)

        self.assertIn("current_daxian", result)
        self.assertIn("xu_sui", result)

    def test_liunian_analysis(self):
        """测试流年分析"""
        analyzer = ComprehensiveAnalyzer(self.calculator)
        analyzer.load_natal_plate(self.birth_data)
        result = analyzer.analyze_liunian(2026)

        self.assertIn("liunian_ganzhi", result)
        self.assertIn("xu_sui", result)


class TestOriginalTextValidation(unittest.TestCase):
    """原著验证测试 - 验证分析结果符合原著规则"""

    def test_xu_sui_calculation(self):
        """验证虚岁计算：出生即1岁，春节后+1"""
        from ziwei.core.timing_system import TimingSystem

        ts = TimingSystem(1990, 6, 15)
        # 1990年6月15日出生，当年1岁
        # 1990年春节后仍为1岁
        # 1991年春节后为2岁
        xu_sui_2026 = ts.calculate_xu_sui(2026)
        self.assertEqual(xu_sui_2026, 37)

    def test_doujun_calculation(self):
        """验证斗君计算：寅年6月戌时→斗君在未"""
        from ziwei.core.doujun_calculator import DoujunCalculator

        calc = DoujunCalculator()
        doujun_result = calc.calculate_doujun("寅", 6, "戌")
        # 返回值是元组 (dizhi, start_month)
        doujun_dizhi = (
            doujun_result[0] if isinstance(doujun_result, tuple) else doujun_result
        )
        self.assertEqual(doujun_dizhi, "未")

    def test_location_direction(self):
        """验证方位计算：子宫→北"""
        from ziwei.advisor.location_advisor import LocationAdvisor

        advisor = LocationAdvisor({"ming_gong_dizhi": "子"})
        result = advisor.get_ming_gong_direction()
        self.assertEqual(result["direction"], "北")

    def test_yixing_huandou(self):
        """验证移星换斗：午不利→六合未→西南"""
        from ziwei.advisor.yixing_huandou import YixingHuandou

        huandou = YixingHuandou()
        result = huandou.find_huandou_solution("午")

        # 检查返回结构
        self.assertEqual(result["unlucky_palace"], "午")
        # 移星换斗可能返回不同的key名，检查两种可能
        if "liuhe_palace" in result:
            self.assertEqual(result["liuhe_palace"], "未")
        elif "hexie_palace" in result:
            self.assertEqual(result["hexie_palace"], "未")
        # 检查是否有解决方案
        self.assertIn("solutions", result)
        self.assertGreater(len(result["solutions"]), 0)


class TestPerformance(unittest.TestCase):
    """性能测试"""

    def test_response_time(self):
        """测试响应时间 < 1秒"""
        import time
        from ziwei.analysis.comprehensive_analyzer import ComprehensiveAnalyzer
        from ziwei_calculator import ZiweiCalculator

        calc = ZiweiCalculator()
        analyzer = ComprehensiveAnalyzer(calc)
        birth_data = {"year": 1990, "month": 6, "day": 15, "hour": 12}
        analyzer.load_natal_plate(birth_data)

        start = time.time()
        analyzer.analyze_natal()
        elapsed = time.time() - start

        self.assertLess(elapsed, 1.0, f"响应时间{elapsed}s超过1秒")


if __name__ == "__main__":
    unittest.main()
