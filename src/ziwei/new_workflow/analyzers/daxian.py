"""
大限分析器实现
"""

from typing import Dict, Any, List

from ziwei.new_workflow.interfaces import IDaxianAnalyzer
from ziwei.new_workflow.models.dto import DaxianResult, PalaceInfo, RiskLevel


class DaxianAnalyzer(IDaxianAnalyzer):
    """大限分析器"""

    def analyze(self) -> DaxianResult:
        """
        大限分析

        Returns:
            DaxianResult: 大限分析结果
        """
        # 计算当前大限信息
        daxian_info = self.calculate_daxian()

        if not daxian_info:
            return DaxianResult(
                summary="大限信息计算失败",
                risk_level=RiskLevel.HIGH,
                details={"error": "无法计算大限信息"},
                recommendations=["请检查命盘数据完整性"],
            )

        # 获取大限宫位
        daxian_palace_name = daxian_info.get("宫位", "")
        daxian_palace = self.plate_data.palaces.get(
            daxian_palace_name, PalaceInfo(name=daxian_palace_name, dizhi="")
        )

        # 生成摘要
        summary = self._generate_summary(daxian_info, daxian_palace)

        # 评估风险
        risk = self._assess_risk(daxian_palace)

        # 生成建议
        recommendations = self._generate_recommendations(daxian_palace)

        return DaxianResult(
            summary=summary,
            risk_level=risk,
            details={
                "daxian_info": daxian_info,
                "palace": daxian_palace,
            },
            recommendations=recommendations,
            current_daxian=daxian_info,
            daxian_palace=daxian_palace,
            start_age=daxian_info.get("起始年龄", 0),
            end_age=daxian_info.get("结束年龄", 0),
            xu_sui=daxian_info.get("虚岁", 0),
        )

    def validate(self) -> bool:
        """验证数据完整性"""
        return (
            self.plate_data.daxian_start_age > 0
            and self.plate_data.daxian_direction in ["顺行", "逆行"]
        )

    def calculate_daxian(self) -> Dict[str, Any]:
        """
        计算大限信息

        Returns:
            大限信息字典
        """
        # 计算虚岁（简化计算，实际应该根据具体出生日期）
        current_year = self.year
        birth_year = self._get_birth_year()
        xu_sui = current_year - birth_year + 1

        # 计算当前大限
        start_age = self.plate_data.daxian_start_age
        direction = self.plate_data.daxian_direction

        # 十二宫位顺序
        palaces = [
            "命宫",
            "父母宫",
            "福德宫",
            "田宅宫",
            "官禄宫",
            "交友宫",
            "迁移宫",
            "疾厄宫",
            "财帛宫",
            "子女宫",
            "夫妻宫",
            "兄弟宫",
        ]

        # 找到命宫索引
        ming_idx = self._get_ming_gong_index()
        if ming_idx < 0:
            return {}

        # 根据方向计算大限宫位索引
        # 顺行：命宫(1-10) -> 父母宫(11-20) -> ...
        # 逆行：命宫(1-10) -> 兄弟宫(11-20) -> ...
        daxian_number = (xu_sui - start_age) // 10
        if (xu_sui - start_age) % 10 == 0 and xu_sui > start_age:
            daxian_number -= 1

        if daxian_number < 0:
            daxian_number = 0

        if direction == "顺行":
            daxian_idx = (ming_idx + daxian_number) % 12
        else:  # 逆行
            daxian_idx = (ming_idx - daxian_number) % 12

        daxian_palace_name = palaces[daxian_idx]

        # 计算当前大限的起止年龄
        current_daxian_start = start_age + daxian_number * 10
        current_daxian_end = current_daxian_start + 9

        return {
            "虚岁": xu_sui,
            "大限序号": daxian_number + 1,
            "宫位": daxian_palace_name,
            "起始年龄": current_daxian_start,
            "结束年龄": current_daxian_end,
            "运行方向": direction,
            "起限年龄": start_age,
        }

    def _get_birth_year(self) -> int:
        """获取出生年份"""
        birth_info = self.plate_data.birth_info
        if birth_info and "year" in birth_info:
            return birth_info["year"]

        # 从年柱提取
        ganzhi = self.plate_data.ganzhi_year
        if ganzhi:
            # 六十甲子循环，需要结合其他信息判断
            # 简化处理：假设在1900-2050范围内
            tiangan_map = {
                "甲": 4,
                "乙": 5,
                "丙": 6,
                "丁": 7,
                "戊": 8,
                "己": 9,
                "庚": 0,
                "辛": 1,
                "壬": 2,
                "癸": 3,
            }
            dizhi_map = {
                "子": 4,
                "丑": 5,
                "寅": 6,
                "卯": 7,
                "辰": 8,
                "巳": 9,
                "午": 10,
                "未": 11,
                "申": 0,
                "酉": 1,
                "戌": 2,
                "亥": 3,
            }

            if len(ganzhi) >= 2:
                tg = ganzhi[0]
                dz = ganzhi[1]
                if tg in tiangan_map and dz in dizhi_map:
                    # 寻找满足条件的最小年份 >= 1900
                    tg_num = tiangan_map[tg]
                    dz_num = dizhi_map[dz]
                    for y in range(1900, 2050):
                        if y % 10 == tg_num and y % 12 == dz_num:
                            return y

        return 2000  # 默认值

    def _get_ming_gong_index(self) -> int:
        """获取命宫在十二宫中的索引"""
        palaces = [
            "命宫",
            "父母宫",
            "福德宫",
            "田宅宫",
            "官禄宫",
            "交友宫",
            "迁移宫",
            "疾厄宫",
            "财帛宫",
            "子女宫",
            "夫妻宫",
            "兄弟宫",
        ]

        for i, name in enumerate(palaces):
            if name == "命宫":
                # 根据命宫地支反推索引
                dizhi = self.plate_data.ming_gong_dizhi
                if dizhi:
                    # 找到包含这个地支的宫位
                    for palace_name, palace in self.plate_data.palaces.items():
                        if palace.dizhi == dizhi and palace_name in palaces:
                            return palaces.index(palace_name)
                return i

        return 0

    def _generate_summary(self, daxian_info: Dict, palace: PalaceInfo) -> str:
        """生成分析摘要"""
        palace_name = daxian_info.get("宫位", "")
        age_range = (
            f"{daxian_info.get('起始年龄', 0)}-{daxian_info.get('结束年龄', 0)}岁"
        )

        summary = f"当前大限：{palace_name}（{age_range}）"

        if palace.main_stars:
            stars_text = "、".join(palace.main_stars)
            summary += f"，主星：{stars_text}"

        if palace.brightness:
            summary += f"，亮度{palace.brightness}"

        return summary

    def _assess_risk(self, palace: PalaceInfo) -> RiskLevel:
        """评估风险等级"""
        if palace.sha_stars and len(palace.sha_stars) > 2:
            return RiskLevel.HIGH
        elif palace.sha_stars or palace.brightness in ["陷", "落陷"]:
            return RiskLevel.MEDIUM
        return RiskLevel.LOW

    def _generate_recommendations(self, palace: PalaceInfo) -> List[str]:
        """生成建议"""
        recommendations = []

        if palace.sha_stars:
            recommendations.append(f"大限宫位有{palace.sha_stars}，需谨慎应对")

        if palace.brightness in ["陷", "落陷"]:
            recommendations.append("大限宫位星曜落陷，宜保守稳健")

        if not recommendations:
            recommendations.append("大限格局良好，可积极进取")

        return recommendations
