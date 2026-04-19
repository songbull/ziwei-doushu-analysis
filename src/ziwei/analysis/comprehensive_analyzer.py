"""
ComprehensiveAnalyzer - 综合分析器

整合本命、大限、流年分析的入口类
"""

from typing import Dict, List, Optional
from datetime import datetime

from ..core.timing_system import TimingSystem
from ..core.doujun_calculator import DoujunCalculator
from .specialized.focal_analyzer import FocalAnalyzer
from .specialized.sanfang_sizheng import SanfangSizhengAnalyzer
from .specialized.sihua_tracker import SihuaTracker
from .specialized.xiongege_checker import XionggeChecker


class ComprehensiveAnalyzer:
    """
    综合分析器

    整合所有分析模块，提供统一的分析接口
    """

    def __init__(self, calculator):
        """
        初始化综合分析器

        Args:
            calculator: ZiweiCalculator实例
        """
        self.calculator = calculator
        self.natal_plate = None
        self.timing_system = None
        self.doujun_calc = DoujunCalculator()

    def load_natal_plate(self, birth_data: Dict) -> Dict:
        """
        加载本命盘

        Args:
            birth_data: 出生数据

        Returns:
            本命盘数据
        """
        # 使用calculator生成命盘
        plate_data = self.calculator.generate_plate(**birth_data)

        # 将 ChartData 转换为字典格式
        raw_data = (
            plate_data.raw_plate_data if hasattr(plate_data, "raw_plate_data") else {}
        )
        self.natal_plate = {
            "year_gan": plate_data.ganzhi_year[0] if plate_data.ganzhi_year else "甲",
            "year_zhi": plate_data.ganzhi_year[1]
            if len(plate_data.ganzhi_year) > 1
            else "子",
            "ming_gong_dizhi": plate_data.ming_gong,
            "shen_gong_dizhi": plate_data.shen_gong,
            "birth_month": plate_data.month,
            "birth_shichen": plate_data.birth_time_branch,
            "gender": birth_data.get("gender", "男"),  # 保存性别
            "wuxing_ju": raw_data.get("wuxing_ju", "水二局"),  # 五行局
            "ming_tiangan": raw_data.get("命宫天干", ""),  # 命宫天干
            "ming_dizhi": raw_data.get("命宫地支", ""),  # 命宫地支
            "raw_data": plate_data,
        }

        # 初始化时间系统
        self.timing_system = TimingSystem(
            birth_datetime=birth_data.get("birth_datetime"),
            birth_year_gan=self.natal_plate["year_gan"],
            birth_year_zhi=self.natal_plate["year_zhi"],
            wuxing_bureau=4,
        )

        return self.natal_plate

    def analyze_natal(self) -> Dict:
        """
        本命分析

        Returns:
            本命分析结果
        """
        if not self.natal_plate:
            raise ValueError("请先加载本命盘")

        # 焦点分析
        focal_analyzer = FocalAnalyzer(self.natal_plate)
        focal_result = focal_analyzer.analyze_all()

        # 三方四正分析（命宫）
        sanfang_analyzer = SanfangSizhengAnalyzer(self.natal_plate)
        minggong_relations = sanfang_analyzer.analyze_palace_relations(
            self.natal_plate.get("ming_gong_dizhi", "子")
        )

        return {
            "focal_analysis": focal_result,
            "minggong_relations": minggong_relations,
            "natal_plate": self.natal_plate,
            "summary": focal_result.get("summary", "整体运势平稳"),
        }

    def analyze_daxian(self, target_year: int) -> Dict:
        """
        大限分析

        Args:
            target_year: 目标年份

        Returns:
            大限分析结果
        """
        if not self.natal_plate:
            raise ValueError("请先加载本命盘")

        # 计算当前大限
        # 获取必要参数
        nian_gan = self.natal_plate.get("year_gan", "甲")
        gender = self.natal_plate.get("gender", "男")
        wuxing_ju = self.natal_plate.get("wuxing_ju", "水二局")
        ming_tiangan = self.natal_plate.get("ming_tiangan", nian_gan)
        ming_dizhi = self.natal_plate.get("ming_dizhi", "子")

        # 计算命宫索引
        dizhi_list = [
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
        ]
        ming_index = dizhi_list.index(ming_dizhi) if ming_dizhi in dizhi_list else 0

        # 调用 calculate_daxian（使用正确的参数）
        daxian_info = self.calculator.calculate_daxian(
            ming_index=ming_index,
            wuxing_ju=wuxing_ju,
            nian_gan=nian_gan,
            gender=gender,
            ming_tiangan=ming_tiangan,
        )

        # 四化跟踪
        sihua_tracker = SihuaTracker(self.natal_plate)

        # 提取病点
        focal_analyzer = FocalAnalyzer(self.natal_plate)
        focal_analyzer.find_bingdian()
        bingdian_dizhis = [b.palace_dizhi for b in focal_analyzer.bingdian_list]

        # 检查四化叠用
        overlaps = sihua_tracker.track_sihua_overlap(
            daxian_info.get("year_gan", ""),
            "",  # 流年天干待计算
        )

        # 检查冲病点
        clashes = sihua_tracker.check_hua_clash_bingdian(
            daxian_info.get("year_gan", ""), bingdian_dizhis
        )

        return {
            "daxian_info": daxian_info,
            "current_daxian": daxian_info,  # 兼容测试期望
            "sihua_overlaps": overlaps,
            "hua_clashes": clashes,
            "critical_years": sihua_tracker.predict_critical_years(
                daxian_info.get("year_gan", ""), daxian_info.get("start_age", 0)
            ),
            "xu_sui": self.timing_system.calculate_xu_sui(target_year)
            if self.timing_system
            else 0,
        }

    def analyze_liunian(self, target_year: int) -> Dict:
        """
        流年分析

        Args:
            target_year: 目标年份

        Returns:
            流年分析结果
        """
        if not self.natal_plate:
            raise ValueError("请先加载本命盘")

        # 计算流年信息
        xu_sui = self.timing_system.calculate_xu_sui(target_year)

        # 计算流年命盘
        liunian_plate = self.calculator.generate_liunian_palace_map(
            self.natal_plate, target_year
        )

        # 凶格检查
        xiongge_checker = XionggeChecker(self.natal_plate)

        # 需要大限宫位信息
        # 获取必要参数
        nian_gan = self.natal_plate.get("year_gan", "甲")
        gender = self.natal_plate.get("gender", "男")
        wuxing_ju = self.natal_plate.get("wuxing_ju", "水二局")
        ming_tiangan = self.natal_plate.get("ming_tiangan", nian_gan)
        ming_dizhi = self.natal_plate.get("ming_dizhi", "子")

        # 计算命宫索引
        dizhi_list = [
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
        ]
        ming_index = dizhi_list.index(ming_dizhi) if ming_dizhi in dizhi_list else 0

        # 调用 calculate_daxian
        daxian_info = self.calculator.calculate_daxian(
            ming_index=ming_index,
            wuxing_ju=wuxing_ju,
            nian_gan=nian_gan,
            gender=gender,
            ming_tiangan=ming_tiangan,
        )

        # 凶格识别
        xiongge_records = xiongge_checker.analyze_liunian(
            liunian_plate.get("ming_gong", {}),
            daxian_info.get("ming_gong", {}),
            [],  # 流年煞星
        )

        # 斗君流月
        liunian_dizhi = self.natal_plate.get("liunian_dizhi", "子")
        birth_month = self.natal_plate.get("birth_month", 1)
        birth_shichen = self.natal_plate.get("birth_shichen", "子")

        doujun_liuyue = self.doujun_calc.calculate_liunian_doujun_liuyue(
            liunian_dizhi, birth_month, birth_shichen
        )

        # 计算流年干支
        liunian_ganzhi = ""
        if self.natal_plate:
            liunian_year_gan = self._get_liunian_tiangan(target_year)
            liunian_year_zhi = self._get_liunian_dizhi(target_year)
            liunian_ganzhi = liunian_year_gan + liunian_year_zhi

        return {
            "xu_sui": xu_sui,
            "liunian_ganzhi": liunian_ganzhi,  # 兼容测试期望
            "xiao_xian_palace": self.timing_system.calculate_xiaoxian_palace(xu_sui)
            if self.timing_system
            else "",
            "xiongge_records": [
                {
                    "type": r.xiongge_type,
                    "severity": r.severity,
                    "description": r.description,
                }
                for r in xiongge_records
            ],
            "doujun_liuyue": doujun_liuyue,
        }

    def full_analysis(self, birth_data: Dict, target_year: int) -> Dict:
        """
        完整分析（本命+大限+流年）

        Args:
            birth_data: 出生数据
            target_year: 目标年份

        Returns:
            完整分析结果
        """
        # 加载本命盘
        self.load_natal_plate(birth_data)

        # 执行各层分析
        natal_result = self.analyze_natal()
        daxian_result = self.analyze_daxian(target_year)
        liunian_result = self.analyze_liunian(target_year)

        return {
            "natal": natal_result,
            "daxian": daxian_result,
            "liunian": liunian_result,
            "summary": self._generate_summary(
                natal_result, daxian_result, liunian_result
            ),
        }

    def _get_liunian_tiangan(self, year: int) -> str:
        """根据年份计算流年天干（1984甲子年基准）"""
        tiangan = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
        # 1984年为甲子年
        index = (year - 1984) % 10
        return tiangan[index]

    def _get_liunian_dizhi(self, year: int) -> str:
        """根据年份计算流年地支（1984甲子年基准）"""
        dizhi = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
        # 1984年为甲子年
        index = (year - 1984) % 12
        return dizhi[index]

    def _generate_summary(self, natal: Dict, daxian: Dict, liunian: Dict) -> str:
        """生成分析摘要"""
        parts = []

        # 本命摘要
        focal = natal.get("focal_analysis", {})
        if focal.get("bingdian"):
            parts.append(f"本命有{len(focal['bingdian'])}个病点需注意")
        if focal.get("yaodian"):
            parts.append(f"有{len(focal['yaodian'])}个药点可发展")

        # 大限摘要
        if daxian.get("hua_clashes"):
            parts.append("大限有化忌冲克，需谨慎")

        # 流年摘要
        xiongge = liunian.get("xiongge_records", [])
        if xiongge:
            parts.append(f"流年有{len(xiongge)}个凶格，特别注意")

        return "；".join(parts) if parts else "整体运势平稳"


if __name__ == "__main__":
    print("综合分析器模块已创建")
