"""
婚姻建议器实现

根据夫妻宫和年龄提供婚姻策略建议
"""

from typing import Dict, Any, List

from ziwei.new_workflow.interfaces import IMarriageAdvisor
from ziwei.new_workflow.models.dto import (
    MarriageResult,
    PalaceInfo,
    RiskLevel,
)


class MarriageAdvisor(IMarriageAdvisor):
    """婚姻建议器"""

    def analyze_marriage(self) -> MarriageResult:
        """
        婚姻建议分析

        Returns:
            MarriageResult: 婚姻建议结果
        """
        # 获取夫妻宫
        fuqi_palace = self.plate_data.palaces.get(
            "夫妻宫", PalaceInfo(name="夫妻宫", dizhi="")
        )

        # 评估夫妻宫
        palace_assessment = self._assess_fuqi_palace(fuqi_palace)

        # 根据年龄和性别生成策略
        recommended_strategy = self._generate_strategy(fuqi_palace)

        # 配偶建议
        spouse_suggestion = self.get_spouse_suggestion()

        # 时机建议
        timing_suggestion = self.get_timing_suggestion()

        # 生成摘要
        summary = self._generate_summary(fuqi_palace, palace_assessment)

        # 评估风险
        risk = self._assess_marriage_risk(fuqi_palace)

        # 生成建议列表
        recommendations = self._generate_recommendations(fuqi_palace)

        return MarriageResult(
            summary=summary,
            risk_level=risk,
            details={
                "fuqi_palace": fuqi_palace,
                "age": self.current_age,
                "gender": self.gender,
            },
            recommendations=recommendations,
            palace_assessment=palace_assessment,
            recommended_strategy=recommended_strategy,
            spouse_suggestion=spouse_suggestion,
            timing_suggestion=timing_suggestion,
        )

    def analyze(self) -> MarriageResult:
        """分析接口（统一调用）"""
        return self.generate_advice()

    def generate_advice(self) -> MarriageResult:
        """生成建议（实现接口要求）"""
        return self.analyze_marriage()

    def get_priority(self) -> str:
        """获取建议优先级"""
        fuqi = self.plate_data.palaces.get("夫妻宫")
        if fuqi and fuqi.sha_stars and len(fuqi.sha_stars) >= 2:
            return "high"
        elif fuqi and (fuqi.sha_stars or fuqi.brightness in ["陷", "落陷"]):
            return "medium"
        return "low"

    def get_timing_suggestion(self) -> str:
        """
        获取时机建议

        Returns:
            时机建议文本
        """
        # 根据年龄和当前大限判断
        if self.current_age < 22:
            return "年龄尚小，建议先专注学业事业"
        elif self.current_age < 28:
            return "适婚年龄段，可开始认真考虑婚姻"
        elif self.current_age < 35:
            return "婚姻黄金期，把握机会"
        elif self.current_age < 45:
            return "仍可成婚，但需降低部分期望"
        else:
            return "晚婚格局，重在精神契合"

    def _assess_fuqi_palace(self, palace: PalaceInfo) -> str:
        """评估夫妻宫"""
        if not palace.main_stars:
            return "夫妻宫无主星，需借对宫分析"

        # 统计星曜情况
        main_count = len(palace.main_stars)
        sha_count = len(palace.sha_stars) if palace.sha_stars else 0

        if sha_count >= 2:
            return f"夫妻宫煞星较多（{sha_count}颗），婚姻易有波折"
        elif palace.brightness in ["陷", "落陷"]:
            return "夫妻宫主星落陷，婚姻需要更多经营"
        elif main_count >= 2:
            return f"夫妻宫主星较多（{main_count}颗），感情较复杂"
        else:
            return "夫妻宫格局尚可"

    def _generate_strategy(self, palace: PalaceInfo) -> str:
        """生成婚姻策略"""
        # 根据性别和年龄
        if self.gender == "男":
            return self._male_strategy(palace)
        else:
            return self._female_strategy(palace)

    def _male_strategy(self, palace: PalaceInfo) -> str:
        """男性婚姻策略"""
        if palace.sha_stars and len(palace.sha_stars) >= 2:
            return "夫妻宫煞重，宜晚婚，选择性格温和的配偶"
        elif not palace.main_stars:
            return "夫妻宫无主星，婚姻宜务实，重人品轻外表"
        elif self.current_age < 30:
            return "年轻有为时可主动出击，但勿操之过急"
        else:
            return "以稳为主，注重双方家庭背景和价值观契合"

    def _female_strategy(self, palace: PalaceInfo) -> str:
        """女性婚姻策略"""
        if palace.sha_stars and len(palace.sha_stars) >= 2:
            return "夫妻宫煞重，择偶需格外谨慎，重视对方人品"
        elif not palace.main_stars:
            return "夫妻宫无主星，婚姻宜务实，勿过分追求浪漫"
        elif self.current_age < 28:
            return "黄金年龄，可积极寻找，但勿盲目"
        else:
            return "成熟择偶，注重精神层面沟通和价值观契合"

    def get_spouse_suggestion(self) -> Dict[str, Any]:
        """获取配偶建议"""
        palace = self.plate_data.palaces.get(
            "夫妻宫", PalaceInfo(name="夫妻宫", dizhi="")
        )
        suggestion: Dict[str, Any] = {
            "性格特质": [],
            "职业方向": [],
            "相处建议": [],
        }

        # 根据主星判断
        if palace.main_stars:
            for star in palace.main_stars:
                if star in ["紫微", "天府"]:
                    suggestion["性格特质"].append("稳重有领导力")
                    suggestion["职业方向"].append("管理、公务员")
                elif star in ["天机", "天梁"]:
                    suggestion["性格特质"].append("聪明善谋略")
                    suggestion["职业方向"].append("技术、策划")
                elif star in ["太阳", "太阴"]:
                    suggestion["性格特质"].append("温和有爱心")
                    suggestion["职业方向"].append("教育、医疗")
                elif star in ["武曲", "贪狼"]:
                    suggestion["性格特质"].append("务实有野心")
                    suggestion["职业方向"].append("金融、商业")

        # 根据煞星判断
        if palace.sha_stars:
            if "擎羊" in palace.sha_stars:
                suggestion["相处建议"].append("避免争执，多点包容")
            if "陀罗" in palace.sha_stars:
                suggestion["相处建议"].append("减少拖延，及时沟通")
            if "火星" in palace.sha_stars:
                suggestion["相处建议"].append("控制脾气，避免冲动")
            if "铃星" in palace.sha_stars:
                suggestion["相处建议"].append("减少猜忌，增加信任")

        if not suggestion["相处建议"]:
            suggestion["相处建议"].append("相互尊重，共同成长")

        return suggestion

    def _generate_summary(self, palace: PalaceInfo, assessment: str) -> str:
        """生成分析摘要"""
        summary = f"夫妻宫在{palace.dizhi}"

        if palace.main_stars:
            stars_text = "、".join(palace.main_stars)
            summary += f"，主星：{stars_text}"

        summary += f"。{assessment}"

        return summary

    def _assess_marriage_risk(self, palace: PalaceInfo) -> RiskLevel:
        """评估婚姻风险"""
        # 煞星过多
        if palace.sha_stars and len(palace.sha_stars) >= 3:
            return RiskLevel.HIGH

        # 有煞星或主星落陷
        if (palace.sha_stars and len(palace.sha_stars) >= 1) or palace.brightness in [
            "陷",
            "落陷",
        ]:
            return RiskLevel.MEDIUM

        return RiskLevel.LOW

    def _generate_recommendations(self, palace: PalaceInfo) -> List[str]:
        """生成建议列表"""
        recommendations = []

        # 根据煞星给出建议
        if palace.sha_stars:
            sha_names = "、".join(palace.sha_stars)
            recommendations.append(f"夫妻宫有{sha_names}，婚姻需更多包容和经营")

        # 根据主星亮度
        if palace.brightness in ["陷", "落陷"]:
            recommendations.append("夫妻宫主星落陷，择偶宜务实")

        # 根据年龄
        if self.current_age < 25:
            recommendations.append("年龄尚轻，建议先建立事业基础")
        elif self.current_age > 40:
            recommendations.append("晚婚格局，重在精神契合")

        if not recommendations:
            recommendations.append("夫妻宫格局良好，正常发展即可")

        return recommendations
