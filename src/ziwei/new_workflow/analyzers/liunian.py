"""
流年分析器实现
"""

from typing import Dict, Any, List

from ziwei.new_workflow.interfaces import ILiunianAnalyzer
from ziwei.new_workflow.models.dto import LiunianResult, PalaceInfo, RiskLevel


class LiunianAnalyzer(ILiunianAnalyzer):
    """流年分析器"""

    def analyze(self) -> LiunianResult:
        """
        流年分析

        Returns:
            LiunianResult: 流年分析结果
        """
        # 计算流年信息
        liunian_info = self._calculate_liunian()

        if not liunian_info:
            return LiunianResult(
                summary="流年信息计算失败",
                risk_level=RiskLevel.HIGH,
                details={"error": "无法计算流年信息"},
                recommendations=["请检查命盘数据完整性"],
            )

        # 获取流年命宫
        liunian_palace = liunian_info.get("palace", PalaceInfo(name="", dizhi=""))

        # 生成摘要
        summary = self._generate_summary(liunian_info, liunian_palace)

        # 评估风险
        risk = self._assess_risk(liunian_palace)

        # 生成建议
        recommendations = self._generate_recommendations(liunian_palace, liunian_info)

        return LiunianResult(
            summary=summary,
            risk_level=risk,
            details={
                "liunian_info": liunian_info,
                "palace": liunian_palace,
            },
            recommendations=recommendations,
            year=self.year,
            ganzhi=liunian_info.get("ganzhi", ""),
            liunian_palace=liunian_palace,
            xu_sui=liunian_info.get("xu_sui", 0),
        )

    def validate(self) -> bool:
        """验证数据完整性"""
        return self.plate_data.ganzhi_year != ""

    def _calculate_liunian(self) -> Dict[str, Any]:
        """
        计算流年信息

        Returns:
            流年信息字典
        """
        # 计算流年干支
        ganzhi = self._get_liunian_ganzhi(self.year)

        # 计算虚岁
        birth_year = self._get_birth_year()
        xu_sui = self.year - birth_year + 1

        # 计算流年命宫位置
        # 流年命宫地支 = 流年地支按特定规则落在某一宫
        liunian_ming_dizhi = self._calculate_liunian_ming_position(ganzhi)

        # 查找对应的宫位信息
        liunian_palace = None
        for palace_name, palace in self.plate_data.palaces.items():
            if palace.dizhi == liunian_ming_dizhi:
                liunian_palace = palace
                break

        if liunian_palace is None:
            liunian_palace = PalaceInfo(name="流年命宫", dizhi=liunian_ming_dizhi)

        return {
            "year": self.year,
            "ganzhi": ganzhi,
            "xu_sui": xu_sui,
            "dizhi": ganzhi[1] if len(ganzhi) > 1 else "",
            "ming_dizhi": liunian_ming_dizhi,
            "palace": liunian_palace,
        }

    def _get_liunian_ganzhi(self, year: int) -> str:
        """
        根据年份计算干支

        Args:
            year: 年份

        Returns:
            干支字符串
        """
        tiangan = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
        dizhi = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

        # 1984年是甲子年
        base_year = 1984
        offset = year - base_year

        tg_idx = offset % 10
        dz_idx = offset % 12

        return tiangan[tg_idx] + dizhi[dz_idx]

    def _calculate_liunian_ming_position(self, ganzhi: str) -> str:
        """
        计算流年命宫位置

        规则：流年地支落在特定宫位作为流年命宫
        简化处理：以流年地支所在原盘宫位为流年命宫
        """
        if len(ganzhi) < 2:
            return "寅"

        liunian_dizhi = ganzhi[1]

        # 在原盘中查找该地支所在的宫位
        for palace_name, palace in self.plate_data.palaces.items():
            if palace.dizhi == liunian_dizhi:
                return liunian_dizhi

        # 默认返回
        return liunian_dizhi

    def _get_birth_year(self) -> int:
        """获取出生年份"""
        birth_info = self.plate_data.birth_info
        if birth_info and "year" in birth_info:
            return birth_info["year"]

        # 从年柱提取
        ganzhi = self.plate_data.ganzhi_year
        if ganzhi:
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
                    tg_num = tiangan_map[tg]
                    dz_num = dizhi_map[dz]
                    for y in range(1900, 2050):
                        if y % 10 == tg_num and y % 12 == dz_num:
                            return y

        return 2000

    def _generate_summary(self, liunian_info: Dict, palace: PalaceInfo) -> str:
        """生成分析摘要"""
        year = liunian_info.get("year", self.year)
        ganzhi = liunian_info.get("ganzhi", "")
        xu_sui = liunian_info.get("xu_sui", 0)

        summary = f"流年{year}年（{ganzhi}），虚岁{xu_sui}"

        if palace.dizhi:
            summary += f"，流年命宫在{palace.dizhi}"

        if palace.main_stars:
            stars_text = "、".join(palace.main_stars)
            summary += f"，主星：{stars_text}"

        return summary

    def _assess_risk(self, palace: PalaceInfo) -> RiskLevel:
        """评估风险等级"""
        if palace.sha_stars and len(palace.sha_stars) > 1:
            return RiskLevel.HIGH
        elif palace.sha_stars or palace.brightness in ["陷", "落陷"]:
            return RiskLevel.MEDIUM
        return RiskLevel.LOW

    def _generate_recommendations(
        self, palace: PalaceInfo, liunian_info: Dict
    ) -> List[str]:
        """生成建议"""
        recommendations = []

        if palace.sha_stars:
            recommendations.append(f"流年命宫有{palace.sha_stars}，需注意化解")

        if palace.brightness in ["陷", "落陷"]:
            recommendations.append("流年命宫星曜落陷，宜保守行事")

        if not recommendations:
            recommendations.append("流年运势平稳，可正常发展")

        return recommendations
