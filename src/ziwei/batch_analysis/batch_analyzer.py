"""
批量命盘分析器
"""

import json
from typing import List, Optional, Generator, Dict, Any
from datetime import datetime

from ziwei_calculator import ZiweiCalculator
from ziwei.analysis.comprehensive_analyzer import ComprehensiveAnalyzer
from ziwei.advisor.fengxiong_jiming import FengxiongJimingAnalyzer
from .database import PlateDatabase
from .models import PlateRecord, AnalysisRecord


class BatchPlateAnalyzer:
    """批量命盘分析器"""

    def __init__(self, db: Optional[PlateDatabase] = None):
        self.calculator = ZiweiCalculator()
        self.db = db or PlateDatabase()
        self._comprehensive_analyzer: Optional[ComprehensiveAnalyzer] = None

    def batch_generate(
        self, birth_data_list: List[Dict[str, Any]], save: bool = True
    ) -> Generator[PlateRecord, None, None]:
        """
        批量生成命盘

        Args:
            birth_data_list: 出生数据列表
                [{"name": "张三", "year": 1990, "month": 6, "day": 15, "hour": 12, ...}, ...]
            save: 是否自动保存到数据库

        Yields:
            PlateRecord 命盘记录
        """
        for birth_data in birth_data_list:
            try:
                # 提取基本信息
                name = birth_data.get("name", "")
                year = birth_data["year"]
                month = birth_data["month"]
                day = birth_data["day"]
                hour = birth_data["hour"]
                is_lunar = birth_data.get("is_lunar", False)
                gender = birth_data.get("gender", "")

                # 生成命盘
                plate = self.calculator.generate_plate(
                    year=year, month=month, day=day, hour=hour, is_lunar=is_lunar
                )

                # 创建记录
                birth_date = f"{year}-{month:02d}-{day:02d}"
                record = PlateRecord.create(
                    name=name,
                    birth_date=birth_date,
                    birth_hour=hour,
                    is_lunar=is_lunar,
                    gender=gender,
                    ming_gong=plate.ming_gong if hasattr(plate, "ming_gong") else "",
                    shen_gong=plate.shen_gong if hasattr(plate, "shen_gong") else "",
                    ganzhi_year=plate.ganzhi_year
                    if hasattr(plate, "ganzhi_year")
                    else "",
                    wuxing_ju=self._extract_wuxing_ju(plate),
                    plate_json=json.dumps(
                        plate.raw_plate_data if hasattr(plate, "raw_plate_data") else {}
                    ),
                )

                # 保存到数据库
                if save:
                    self.db.save_plate(record)

                yield record

            except Exception as e:
                print(f"生成命盘失败 {birth_data}: {e}")
                continue

    def batch_analyze(
        self,
        plate_ids: List[str],
        analysis_types: List[str],
        target_year: Optional[int] = None,
    ) -> Generator[AnalysisRecord, None, None]:
        """
        批量分析已有命盘

        Args:
            plate_ids: 命盘ID列表
            analysis_types: 分析类型列表 ["natal", "daxian", "liunian", "jiming"]
            target_year: 目标年份（用于流年分析）
        """
        for plate_id in plate_ids:
            plate_record = self.db.get_plate(plate_id)
            if not plate_record:
                print(f"命盘不存在: {plate_id}")
                continue

            # 初始化综合分析器
            birth_data = {
                "year": int(plate_record.birth_date.split("-")[0]),
                "month": int(plate_record.birth_date.split("-")[1]),
                "day": int(plate_record.birth_date.split("-")[2]),
                "hour": plate_record.birth_hour,
                "is_lunar": plate_record.is_lunar,
            }

            analyzer = ComprehensiveAnalyzer(self.calculator)
            analyzer.load_natal_plate(birth_data)

            for analysis_type in analysis_types:
                try:
                    record = self._perform_analysis(
                        plate_record, analyzer, analysis_type, target_year
                    )
                    if record:
                        self.db.save_analysis(record)
                        yield record
                except Exception as e:
                    print(f"分析失败 {plate_id} {analysis_type}: {e}")
                    continue

    def _perform_analysis(
        self,
        plate_record: PlateRecord,
        analyzer: ComprehensiveAnalyzer,
        analysis_type: str,
        target_year: Optional[int],
    ) -> Optional[AnalysisRecord]:
        """执行单次分析"""
        year = target_year or datetime.now().year

        if analysis_type == "natal":
            result = analyzer.analyze_natal()
            return AnalysisRecord.create(
                plate_id=plate_record.id,
                analysis_type="natal",
                result_json=json.dumps(result, ensure_ascii=False),
                summary=result.get("summary", "")[:100],
                risk_level=result.get("risk_level"),
            )

        elif analysis_type == "daxian":
            result = analyzer.analyze_daxian(year)
            return AnalysisRecord.create(
                plate_id=plate_record.id,
                analysis_type="daxian",
                target_year=year,
                result_json=json.dumps(result, ensure_ascii=False),
                summary=f"大限分析: {result.get('current_daxian', {})}",
                risk_level=None,
            )

        elif analysis_type == "liunian":
            result = analyzer.analyze_liunian(year)
            return AnalysisRecord.create(
                plate_id=plate_record.id,
                analysis_type="liunian",
                target_year=year,
                result_json=json.dumps(result, ensure_ascii=False),
                summary=f"流年分析: {result.get('liunian_ganzhi', '')}年",
                risk_level=None,
            )

        elif analysis_type == "jiming":
            jiming = FengxiongJimingAnalyzer()
            plate_data = json.loads(plate_record.plate_json)
            advice_list = jiming.generate_advice(plate_data, [], year)
            return AnalysisRecord.create(
                plate_id=plate_record.id,
                analysis_type="jiming",
                target_year=year,
                result_json=json.dumps(
                    [a.__dict__ for a in advice_list], ensure_ascii=False
                ),
                summary=f"改运建议: 生成{len(advice_list)}条建议",
                risk_level=None,
            )

        return None

    def compare_plates(
        self, plate_ids: List[str], dimension: str = "general"
    ) -> Dict[str, Any]:
        """
        对比多个命盘的某个维度

        Args:
            plate_ids: 命盘ID列表（2-5个最佳）
            dimension: 对比维度 "career", "wealth", "marriage", "general"
        """
        plates = []
        for pid in plate_ids:
            plate = self.db.get_plate(pid)
            if plate:
                plates.append(plate)

        if len(plates) < 2:
            return {"error": "至少需要2个命盘进行对比"}

        # 收集对比数据
        comparison_data = {"dimension": dimension, "plates": [], "analysis": {}}

        for plate in plates:
            plate_data = {
                "id": plate.id,
                "name": plate.name,
                "ming_gong": plate.ming_gong,
                "ganzhi_year": plate.ganzhi_year,
                "wuxing_ju": plate.wuxing_ju,
            }

            # 提取特定维度的数据
            raw_data = json.loads(plate.plate_json)
            if dimension == "career":
                plate_data["career_palace"] = raw_data.get("官禄宫", {})
            elif dimension == "wealth":
                plate_data["wealth_palace"] = raw_data.get("财帛宫", {})
            elif dimension == "marriage":
                plate_data["marriage_palace"] = raw_data.get("夫妻宫", {})

            comparison_data["plates"].append(plate_data)

        # 生成对比分析
        comparison_data["analysis"] = self._generate_comparison_analysis(
            comparison_data["plates"], dimension
        )

        return comparison_data

    def _generate_comparison_analysis(
        self, plates_data: List[Dict], dimension: str
    ) -> Dict[str, Any]:
        """生成对比分析文本"""
        analysis = {
            "summary": f"共对比{len(plates_data)}个命盘的{dimension}维度",
            "findings": [],
        }

        # 统计相同命宫的个数
        ming_gong_count = {}
        for p in plates_data:
            mg = p.get("ming_gong", "")
            ming_gong_count[mg] = ming_gong_count.get(mg, 0) + 1

        if len(set(ming_gong_count.keys())) == 1:
            analysis["findings"].append(
                f"所有命盘命宫相同，均为{list(ming_gong_count.keys())[0]}宫"
            )
        else:
            analysis["findings"].append(f"命宫分布: {ming_gong_count}")

        return analysis

    def generate_report(
        self, plate_ids: List[str], report_type: str = "summary"
    ) -> str:
        """生成批量分析报告 (Markdown格式)"""
        plates = []
        for pid in plate_ids:
            plate = self.db.get_plate(pid)
            if plate:
                plates.append(plate)

        stats = self.db.get_statistics()

        report = f"""# 批量命盘分析报告

生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## 统计概览

- 本次分析命盘数: {len(plates)}
- 数据库总命盘数: {stats.get("total_plates", 0)}

## 命宫分布

"""

        # 命宫分布
        ming_gong_dist: Dict[str, int] = {}
        for plate in plates:
            mg = plate.ming_gong
            ming_gong_dist[mg] = ming_gong_dist.get(mg, 0) + 1

        for mg, count in sorted(ming_gong_dist.items()):
            report += f"- {mg}宫: {count}人\n"

        report += "\n## 命盘详情\n\n"

        for i, plate in enumerate(plates, 1):
            report += f"""### {i}. {plate.name or "未命名"}

- **出生日期**: {plate.birth_date} {plate.birth_hour}时
- **命宫**: {plate.ming_gong}
- **身宫**: {plate.shen_gong}
- **年柱**: {plate.ganzhi_year}
- **五行局**: {plate.wuxing_ju}

"""

        return report

    def _extract_wuxing_ju(self, plate: Any) -> str:
        """从命盘提取五行局"""
        if hasattr(plate, "raw_plate_data"):
            return plate.raw_plate_data.get("五行局", "")
        return ""
