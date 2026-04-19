"""
命盘分析工作流管理器

编排从输入到报告的完整分析流程
"""

import json
from typing import Dict, Any, Optional, List
from datetime import datetime

from ziwei_calculator import ZiweiCalculator
from ziwei.core.context import PlateContextManager, PlateContext
from ziwei.analysis.comprehensive_analyzer import ComprehensiveAnalyzer
from ziwei.advisor.fengxiong_jiming import FengxiongJimingAnalyzer
from ziwei.advisor.marriage_advisor import MarriageAdvisor
from ziwei.batch_analysis.database import PlateDatabase
from ziwei.batch_analysis.models import PlateRecord, AnalysisRecord


class PlateWorkflowManager:
    """
    命盘分析工作流管理器

    编排从输入到报告的完整流程：
    输入 → 排盘 → 保存 → 分析 → 报告

    使用示例:
        >>> workflow = PlateWorkflowManager()
        >>> plate_id = workflow.create_and_save_plate({
        ...     "year": 1985, "month": 8, "day": 12, "hour": 20, "gender": "男"
        ... }, name="张三")
        >>> results = workflow.run_analysis(["natal", "jiming"], target_year=2026)
        >>> report = workflow.generate_report()
    """

    def __init__(self, db_path: str = "plates.db"):
        """
        初始化工作流管理器

        Args:
            db_path: 数据库文件路径，默认为 plates.db
        """
        self.calculator = ZiweiCalculator()
        self.db = PlateDatabase(db_path)
        self._context: Optional[PlateContext] = None
        self._current_plate_id: Optional[str] = None

    def create_and_save_plate(self, birth_data: Dict[str, Any], name: str = "") -> str:
        """
        创建命盘并保存到数据库

        Args:
            birth_data: {
                "year": 1990,      # 出生年
                "month": 6,        # 出生月
                "day": 15,         # 出生日
                "hour": 12,        # 出生时辰(0-23)
                "is_lunar": False, # 是否农历(可选)
                "gender": "男"      # 性别(可选)
            }
            name: 姓名标识（可选）

        Returns:
            plate_id: 命盘唯一标识符(UUID)

        Raises:
            ValueError: 如果 birth_data 缺少必要字段
        """
        # 验证必要字段
        required_fields = ["year", "month", "day", "hour"]
        for field in required_fields:
            if field not in birth_data:
                raise ValueError(f"birth_data 缺少必要字段: {field}")

        # 1. 生成命盘
        plate = self.calculator.generate_plate(
            year=birth_data["year"],
            month=birth_data["month"],
            day=birth_data["day"],
            hour=birth_data["hour"],
            is_lunar=birth_data.get("is_lunar", False),
        )

        # 2. 创建记录
        birth_date = (
            f"{birth_data['year']}-{birth_data['month']:02d}-{birth_data['day']:02d}"
        )
        record = PlateRecord.create(
            name=name,
            birth_date=birth_date,
            birth_hour=birth_data["hour"],
            is_lunar=birth_data.get("is_lunar", False),
            gender=birth_data.get("gender", ""),
            ming_gong=plate.ming_gong if hasattr(plate, "ming_gong") else "",
            shen_gong=plate.shen_gong if hasattr(plate, "shen_gong") else "",
            ganzhi_year=plate.ganzhi_year if hasattr(plate, "ganzhi_year") else "",
            wuxing_ju=self._extract_wuxing_ju(plate),
            plate_json=json.dumps(
                plate.raw_plate_data if hasattr(plate, "raw_plate_data") else {}
            ),
        )

        # 3. 保存到数据库
        plate_id = self.db.save_plate(record)
        self._current_plate_id = plate_id

        # 4. 初始化上下文（供后续分析使用）
        self._context = PlateContextManager.initialize(self.calculator, birth_data)

        return plate_id

    def load_plate(self, plate_id: str) -> bool:
        """
        从数据库加载命盘并初始化上下文

        Args:
            plate_id: 命盘ID

        Returns:
            bool: 是否成功加载
        """
        record = self.db.get_plate(plate_id)
        if not record:
            return False

        self._current_plate_id = plate_id

        # 重建 birth_data
        birth_data = {
            "year": int(record.birth_date.split("-")[0]),
            "month": int(record.birth_date.split("-")[1]),
            "day": int(record.birth_date.split("-")[2]),
            "hour": record.birth_hour,
            "is_lunar": record.is_lunar,
            "gender": record.gender,
        }

        # 初始化上下文
        self._context = PlateContextManager.initialize(self.calculator, birth_data)

        return True

    def run_analysis(
        self,
        analysis_types: List[str],
        target_year: Optional[int] = None,
        save_results: bool = True,
    ) -> Dict[str, Any]:
        """
        执行分析流程

        Args:
            analysis_types: 分析类型列表
                - "natal": 本命分析
                - "daxian": 大限分析
                - "liunian": 流年分析
                - "jiming": 改运建议
            target_year: 目标年份（用于流年/大限分析，默认为当前年）
            save_results: 是否保存分析结果到数据库

        Returns:
            分析结果字典，格式: {分析类型: 结果数据}

        Raises:
            ValueError: 如果未先创建或加载命盘
        """
        if not self._context:
            raise ValueError(
                "请先调用 create_and_save_plate() 或 load_plate() 初始化命盘"
            )

        results = {}
        year = target_year or datetime.now().year

        # 初始化综合分析器
        analyzer = ComprehensiveAnalyzer(self.calculator)
        analyzer.load_natal_plate(self._context.birth_data)

        for analysis_type in analysis_types:
            result = None

            try:
                if analysis_type == "natal":
                    result = analyzer.analyze_natal()
                    results["natal"] = result

                elif analysis_type == "daxian":
                    result = analyzer.analyze_daxian(year)
                    results["daxian"] = result

                elif analysis_type == "liunian":
                    result = analyzer.analyze_liunian(year)
                    results["liunian"] = result

                elif analysis_type == "jiming":
                    jiming = FengxiongJimingAnalyzer()
                    plate_data = json.loads(
                        self.db.get_plate(self._current_plate_id).plate_json
                    )
                    advice_list = jiming.generate_advice(plate_data, [], year)
                    result = [self._advice_to_dict(a) for a in advice_list]
                    results["jiming"] = result

                else:
                    print(f"未知的分析类型: {analysis_type}")
                    continue

                # 保存分析结果
                if save_results and self._current_plate_id and result:
                    self._save_analysis_result(analysis_type, target_year, result)

            except Exception as e:
                print(f"{analysis_type} 分析失败: {e}")
                results[analysis_type] = {"error": str(e)}

        return results

    def get_advisor(self, advisor_type: str) -> Any:
        """
        获取特定类型的 Advisor（自动绑定当前上下文）

        Args:
            advisor_type: Advisor 类型
                - "marriage": 婚姻建议
                - "jiming": 改运建议

        Returns:
            初始化的 Advisor 实例

        Raises:
            ValueError: 如果未初始化命盘或类型未知
        """
        if not self._context:
            raise ValueError("请先创建或加载命盘")

        if advisor_type == "marriage":
            return MarriageAdvisor()
        elif advisor_type == "jiming":
            return FengxiongJimingAnalyzer()
        else:
            raise ValueError(f"未知的 advisor 类型: {advisor_type}")

    def generate_report(
        self, report_type: str = "full", output_format: str = "markdown"
    ) -> str:
        """
        生成分析报告

        Args:
            report_type: 报告类型
                - "full": 完整报告
                - "summary": 摘要
            output_format: 输出格式
                - "markdown": Markdown 格式
                - "json": JSON 格式

        Returns:
            报告内容字符串

        Raises:
            ValueError: 如果未初始化命盘或格式不支持
        """
        if not self._current_plate_id:
            raise ValueError("请先创建或加载命盘")

        plate = self.db.get_plate(self._current_plate_id)
        analyses = self.db.get_analysis_history(self._current_plate_id)

        if output_format == "markdown":
            return self._generate_markdown_report(plate, analyses, report_type)
        elif output_format == "json":
            return self._generate_json_report(plate, analyses)
        else:
            raise ValueError(f"不支持的输出格式: {output_format}")

    def get_plate_info(self) -> Optional[Dict[str, Any]]:
        """获取当前命盘的基本信息"""
        if not self._current_plate_id:
            return None

        plate = self.db.get_plate(self._current_plate_id)
        if not plate:
            return None

        return {
            "id": plate.id,
            "name": plate.name,
            "birth_date": plate.birth_date,
            "birth_hour": plate.birth_hour,
            "ming_gong": plate.ming_gong,
            "shen_gong": plate.shen_gong,
            "ganzhi_year": plate.ganzhi_year,
            "wuxing_ju": plate.wuxing_ju,
        }

    def _extract_wuxing_ju(self, plate: Any) -> str:
        """从命盘提取五行局"""
        if hasattr(plate, "raw_plate_data"):
            return plate.raw_plate_data.get("五行局", "")
        return ""

    def _advice_to_dict(self, advice: Any) -> Dict[str, Any]:
        """将 Advice 对象转换为字典"""
        if hasattr(advice, "__dict__"):
            return advice.__dict__
        return {}

    def _save_analysis_result(
        self, analysis_type: str, target_year: Optional[int], result: Any
    ):
        """保存分析结果到数据库"""
        try:
            # 提取摘要
            summary = ""
            risk_level = None

            if isinstance(result, dict):
                summary = result.get("summary", "")[:100]
                risk_level = result.get("risk_level")
            elif isinstance(result, list) and len(result) > 0:
                summary = f"生成 {len(result)} 条建议"

            record = AnalysisRecord.create(
                plate_id=self._current_plate_id,
                analysis_type=analysis_type,
                target_year=target_year,
                result_json=json.dumps(result, ensure_ascii=False, default=str),
                summary=summary,
                risk_level=risk_level,
            )

            self.db.save_analysis(record)
        except Exception as e:
            print(f"保存分析结果失败: {e}")

    def _generate_markdown_report(
        self, plate: PlateRecord, analyses: List[AnalysisRecord], report_type: str
    ) -> str:
        """生成 Markdown 格式报告"""
        report = f"""# 紫微斗数命盘分析报告

## 基本信息

- **姓名**: {plate.name or "未命名"}
- **出生日期**: {plate.birth_date} {plate.birth_hour}:00
- **农历**: {plate.ganzhi_year}年
- **命宫**: {plate.ming_gong}
- **身宫**: {plate.shen_gong}
- **五行局**: {plate.wuxing_ju}

## 命盘信息

命宫位于 **{plate.ming_gong}**，五行局为 **{plate.wuxing_ju}**。

## 分析记录

"""

        for analysis in analyses:
            report += f"""### {analysis.analysis_type} ({analysis.created_at[:10]})

{analysis.summary}

"""

        report += f"""
---
*报告生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}*
"""

        return report

    def _generate_json_report(
        self, plate: PlateRecord, analyses: List[AnalysisRecord]
    ) -> str:
        """生成 JSON 格式报告"""
        data = {
            "plate": {
                "id": plate.id,
                "name": plate.name,
                "birth_date": plate.birth_date,
                "ming_gong": plate.ming_gong,
                "ganzhi_year": plate.ganzhi_year,
            },
            "analyses": [
                {
                    "type": a.analysis_type,
                    "year": a.target_year,
                    "summary": a.summary,
                    "created_at": a.created_at,
                }
                for a in analyses
            ],
        }

        return json.dumps(data, ensure_ascii=False, indent=2)
