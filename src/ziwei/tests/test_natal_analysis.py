"""
本命分析单元测试
测试焦点分析、三方四正、夹宫等
"""

import unittest
from ziwei.analysis.specialized.focal_analyzer import FocalAnalyzer
from ziwei.analysis.specialized.sanfang_sizheng import SanfangSizhengAnalyzer
from ziwei.analysis.specialized.jiagong_analyzer import JiagongAnalyzer
from ziwei.utils.wuxing_shengke import WuxingShengke


class TestFocalAnalyzer(unittest.TestCase):
    """测试焦点分析器"""

    def setUp(self):
        self.sample_plate = {
            "year_gan": "甲",
            "palaces": {
                "子": {
                    "name": "命宫",
                    "main_stars": [
                        {"name": "太阳", "brightness": "陷"}
                    ],  # 甲干化忌太阳
                    "sha_stars": [{"name": "擎羊"}, {"name": "陀罗"}],
                    "ji_stars": [],
                    "year_gan": "甲",  # 甲干使太阳化忌，子宫太阳失陷+煞星 = 病点
                },
                "午": {
                    "name": "迁移宫",
                    "main_stars": [{"name": "紫微", "brightness": "庙"}],
                    "sha_stars": [],
                    "ji_stars": [{"name": "左辅"}, {"name": "右弼"}, {"name": "天魁"}],
                    "year_gan": "庚",
                },
            },
        }
        self.analyzer = FocalAnalyzer(self.sample_plate)

    def test_find_bingdian(self):
        """测试病点识别"""
        bingdian = self.analyzer.find_bingdian()
        self.assertGreater(len(bingdian), 0)
        # 子宫七杀失陷且有煞，应为病点
        has_zi_bingdian = any(b.palace_dizhi == "子" for b in bingdian)
        self.assertTrue(has_zi_bingdian)

    def test_find_yaodian(self):
        """测试药点识别"""
        yaodian = self.analyzer.find_yaodian()
        # 午宫紫微庙旺且有吉星，应为药点
        has_wu_yaodian = any(y.palace_dizhi == "午" for y in yaodian)
        self.assertTrue(has_wu_yaodian)

    def test_find_zhibingdian(self):
        """测试致病点识别"""
        self.analyzer.find_bingdian()  # 先找到病点
        zhibingdian = self.analyzer.find_zhibingdian()
        # 甲干化忌太阳，检查是否识别
        has_jia = any(z.tiangan == "甲" for z in zhibingdian)
        self.assertTrue(has_jia)

    def test_analyze_all(self):
        """测试完整分析"""
        result = self.analyzer.analyze_all()
        self.assertIn("bingdian", result)
        self.assertIn("yaodian", result)
        self.assertIn("summary", result)


class TestSanfangSizheng(unittest.TestCase):
    """测试三方四正分析器"""

    def setUp(self):
        self.sample_plate = {
            "palaces": {
                "子": {"name": "命宫", "main_stars": [{"name": "紫微"}]},
                "辰": {"name": "财帛宫", "main_stars": [{"name": "天府"}]},
                "申": {"name": "官禄宫", "main_stars": [{"name": "七杀"}]},
                "午": {"name": "迁移宫", "main_stars": [{"name": "太阳"}]},
            }
        }
        self.analyzer = SanfangSizhengAnalyzer(self.sample_plate)

    def test_get_sanfang(self):
        """测试三方宫位"""
        sanfang = self.analyzer.get_sanfang("子")
        self.assertIn("辰", sanfang)
        self.assertIn("申", sanfang)

    def test_get_sizheng(self):
        """测试四正宫位"""
        sizheng = self.analyzer.get_sizheng("子")
        self.assertEqual(sizheng, "午")

    def test_analyze_palace_relations(self):
        """测试宫位关系分析"""
        result = self.analyzer.analyze_palace_relations("子")
        self.assertEqual(len(result["sanfang"]), 2)
        self.assertEqual(result["sizheng"]["palace"], "午")


class TestJiagongAnalyzer(unittest.TestCase):
    """测试夹宫分析器"""

    def setUp(self):
        self.sample_plate = {
            "palaces": {
                "亥": {"name": "父母宫", "main_stars": [{"name": "太阳"}]},
                "子": {"name": "命宫", "main_stars": [{"name": "紫微"}]},
                "丑": {"name": "兄弟宫", "main_stars": [{"name": "太阴"}]},
            }
        }
        self.analyzer = JiagongAnalyzer(self.sample_plate)

    def test_get_adjacent_palaces(self):
        """测试相邻宫位"""
        left, right = self.analyzer.get_adjacent_palaces("子")
        self.assertEqual(left, "亥")
        self.assertEqual(right, "丑")

    def test_analyze_palace_jiagong(self):
        """测试夹宫分析"""
        result = self.analyzer.analyze_palace_jiagong("子")
        self.assertIsNotNone(result)
        self.assertEqual(result.jiagong_type, "日月夹")

    def test_analyze_all_jiagong(self):
        """测试全部分析"""
        results = self.analyzer.analyze_all_jiagong()
        # 至少发现子宫的日月夹
        has_rijyue = any(r.jiagong_type == "日月夹" for r in results)
        self.assertTrue(has_rijyue)


class TestWuxingShengke(unittest.TestCase):
    """测试五行生克"""

    def test_sheng_relation(self):
        """测试相生关系"""
        self.assertEqual(WuxingShengke.get_sheng("木"), "火")
        self.assertEqual(WuxingShengke.get_sheng("火"), "土")

    def test_ke_relation(self):
        """测试相克关系"""
        self.assertEqual(WuxingShengke.get_ke("木"), "土")
        self.assertEqual(WuxingShengke.get_ke("土"), "水")

    def test_analyze_relation(self):
        """测试关系分析"""
        self.assertEqual(WuxingShengke.analyze_relation("木", "火"), "生")
        self.assertEqual(WuxingShengke.analyze_relation("木", "土"), "克")
        self.assertEqual(WuxingShengke.analyze_relation("木", "木"), "同")

    def test_star_wuxing(self):
        """测试星曜五行"""
        self.assertEqual(WuxingShengke.get_star_wuxing("紫微"), "土")
        self.assertEqual(WuxingShengke.get_star_wuxing("太阳"), "火")


if __name__ == "__main__":
    unittest.main()
