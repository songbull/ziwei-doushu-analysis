"""
改运建议器实现

基于命盘病点分析，提供改运建议
"""

from typing import Dict, Any, List

from ziwei.new_workflow.interfaces import IJimingAdvisor
from ziwei.new_workflow.models.dto import (
    JimingResult,
    AdviceItem,
    PalaceInfo,
    RiskLevel,
)


class JimingAdvisor(IJimingAdvisor):
    """改运建议器（冯兄改运法）"""

    def analyze(self) -> JimingResult:
        """分析接口（与generate_advice相同）"""
        return self.generate_advice()

    def generate_advice(self) -> JimingResult:
        """
        改运建议分析

        Returns:
            JimingResult: 改运建议结果
        """
        # 识别病点
        bingdian_list = self.find_bingdian()

        if not bingdian_list:
            return JimingResult(
                summary="命盘格局良好，无明显病点",
                risk_level=RiskLevel.LOW,
                details={"status": "healthy"},
                recommendations=["命盘格局良好，保持现状即可"],
                advice_list=[],
                bingdian_list=[],
            )

        # 生成建议列表
        advice_list = self._generate_advice(bingdian_list)

        # 评估整体风险
        risk = self._assess_overall_risk(bingdian_list)

        # 生成摘要
        summary = self._generate_summary(bingdian_list)

        # 提取建议文本
        recommendations = [
            advice.title + "：" + advice.description for advice in advice_list
        ]

        return JimingResult(
            summary=summary,
            risk_level=risk,
            details={
                "bingdian_count": len(bingdian_list),
                "bingdian_types": list(set(b.get("type") for b in bingdian_list)),
            },
            recommendations=recommendations,
            advice_list=advice_list,
            bingdian_list=bingdian_list,
        )

    def get_priority(self) -> str:
        """获取建议优先级"""
        bingdian_list = self.find_bingdian()
        high_count = sum(1 for b in bingdian_list if b.get("severity") == "high")
        if high_count >= 2:
            return "high"
        elif high_count >= 1:
            return "medium"
        return "low"

    def find_bingdian(self) -> List[Dict[str, Any]]:
        """
        识别命盘病点

        Returns:
            病点列表
        """
        bingdian_list = []

        # 检查命宫
        ming = self.plate_data.palaces.get("命宫")
        if ming:
            bingdian_list.extend(self._analyze_palace_bingdian(ming, "命宫"))

        # 检查夫妻宫
        fuqi = self.plate_data.palaces.get("夫妻宫")
        if fuqi:
            bingdian_list.extend(self._analyze_palace_bingdian(fuqi, "夫妻宫"))

        # 检查财帛宫
        caibo = self.plate_data.palaces.get("财帛宫")
        if caibo:
            bingdian_list.extend(self._analyze_palace_bingdian(caibo, "财帛宫"))

        # 检查官禄宫
        guanlu = self.plate_data.palaces.get("官禄宫")
        if guanlu:
            bingdian_list.extend(self._analyze_palace_bingdian(guanlu, "官禄宫"))

        # 检查煞星分布
        bingdian_list.extend(self._analyze_sha_distribution())

        # 检查四化
        bingdian_list.extend(self._analyze_sihua())

        return bingdian_list

    def _analyze_palace_bingdian(
        self, palace: PalaceInfo, palace_name: str
    ) -> List[Dict]:
        """分析单个宫位的病点"""
        bingdian = []

        # 煞星过多
        if palace.sha_stars and len(palace.sha_stars) >= 2:
            bingdian.append(
                {
                    "type": "煞星集中",
                    "palace": palace_name,
                    "description": f"{palace_name}有{len(palace.sha_stars)}颗煞星",
                    "stars": palace.sha_stars,
                    "severity": "high" if len(palace.sha_stars) >= 3 else "medium",
                }
            )

        # 主星落陷
        if palace.brightness in ["陷", "落陷", "不"]:
            bingdian.append(
                {
                    "type": "主星落陷",
                    "palace": palace_name,
                    "description": f"{palace_name}主星{palace.brightness}",
                    "brightness": palace.brightness,
                    "severity": "medium",
                }
            )

        # 无主星
        if not palace.main_stars:
            bingdian.append(
                {
                    "type": "无主星",
                    "palace": palace_name,
                    "description": f"{palace_name}无主星",
                    "severity": "low",
                }
            )

        return bingdian

    def _analyze_sha_distribution(self) -> List[Dict]:
        """分析煞星整体分布"""
        bingdian = []

        # 统计各宫位煞星
        sha_count = 0
        for palace in self.plate_data.palaces.values():
            if palace.sha_stars:
                sha_count += len(palace.sha_stars)

        # 煞星过多
        if sha_count >= 6:
            bingdian.append(
                {
                    "type": "煞星过多",
                    "palace": "全局",
                    "description": f"命盘共有{sha_count}颗煞星",
                    "count": sha_count,
                    "severity": "high",
                }
            )

        return bingdian

    def _analyze_sihua(self) -> List[Dict]:
        """分析四化病点"""
        bingdian = []

        # 根据年干计算四化
        tiangan = self.plate_data.ganzhi_year[0] if self.plate_data.ganzhi_year else ""

        sihua_map = {
            "甲": {"禄": "廉贞", "权": "破军", "科": "武曲", "忌": "太阳"},
            "乙": {"禄": "天机", "权": "天梁", "科": "紫微", "忌": "太阴"},
            "丙": {"禄": "天同", "权": "天机", "科": "文昌", "忌": "廉贞"},
            "丁": {"禄": "太阴", "权": "天同", "科": "天机", "忌": "巨门"},
            "戊": {"禄": "贪狼", "权": "太阴", "科": "右弼", "忌": "天机"},
            "己": {"禄": "武曲", "权": "贪狼", "科": "天梁", "忌": "文曲"},
            "庚": {"禄": "太阳", "权": "武曲", "科": "太阴", "忌": "天同"},
            "辛": {"禄": "巨门", "权": "太阳", "科": "文曲", "忌": "文昌"},
            "壬": {"禄": "天梁", "权": "紫微", "科": "左辅", "忌": "武曲"},
            "癸": {"禄": "破军", "权": "巨门", "科": "太阴", "忌": "贪狼"},
        }

        sihua = sihua_map.get(tiangan, {})

        # 检查化忌所在宫位
        if "忌" in sihua:
            hua_ji_star = sihua["忌"]
            # 查找化忌星所在宫位
            for palace_name, palace in self.plate_data.palaces.items():
                if hua_ji_star in palace.all_stars:
                    bingdian.append(
                        {
                            "type": "化忌入",
                            "palace": palace_name,
                            "description": f"{hua_ji_star}化忌入{palace_name}",
                            "star": hua_ji_star,
                            "severity": "high",
                        }
                    )
                    break

        return bingdian

    def _generate_advice(self, bingdian_list: List[Dict]) -> List[AdviceItem]:
        """根据病点生成建议"""
        advice_list = []

        for bingdian in bingdian_list:
            advice = self._create_advice_for_bingdian(bingdian)
            if advice:
                advice_list.append(advice)

        return advice_list

    def _create_advice_for_bingdian(self, bingdian: Dict) -> AdviceItem:
        """为单个病点创建建议"""
        bingdian_type = bingdian.get("type", "")
        palace = bingdian.get("palace", "")
        severity = bingdian.get("severity", "medium")

        advice_map = {
            "煞星集中": {
                "category": "化解",
                "title": f"化解{palace}煞气",
                "description": f"{palace}煞星集中，建议佩戴对应化解物，避免冲动决策",
            },
            "主星落陷": {
                "category": "补强",
                "title": f"补强{palace}能量",
                "description": f"{palace}主星落陷，宜保守稳健，避免激进",
            },
            "无主星": {
                "category": "借星",
                "title": f"借对宫星曜看{palace}",
                "description": f"{palace}无主星，需借对宫星曜来分析",
            },
            "煞星过多": {
                "category": "综合化解",
                "title": "整体煞气化解",
                "description": "命盘煞星较多，建议整体调理，多行善积德",
            },
            "化忌入": {
                "category": "流年注意",
                "title": f"注意{palace}事务",
                "description": f"化忌入{palace}，该领域易有波折，需谨慎",
            },
        }

        advice_data = advice_map.get(
            bingdian_type,
            {
                "category": "一般",
                "title": f"{palace}注意",
                "description": f"{palace}存在{bingdian_type}，需留意",
            },
        )

        return AdviceItem(
            priority=severity,
            category=advice_data["category"],
            title=advice_data["title"],
            description=advice_data["description"],
            action_items=["定期检查该领域状况", "必要时寻求专业帮助"],
        )

    def _assess_overall_risk(self, bingdian_list: List[Dict]) -> RiskLevel:
        """评估整体风险"""
        high_count = sum(1 for b in bingdian_list if b.get("severity") == "high")
        medium_count = sum(1 for b in bingdian_list if b.get("severity") == "medium")

        if high_count >= 2 or high_count + medium_count >= 4:
            return RiskLevel.HIGH
        elif high_count >= 1 or medium_count >= 2:
            return RiskLevel.MEDIUM
        return RiskLevel.LOW

    def _generate_summary(self, bingdian_list: List[Dict]) -> str:
        """生成分析摘要"""
        count = len(bingdian_list)
        high_count = sum(1 for b in bingdian_list if b.get("severity") == "high")

        if high_count > 0:
            return f"发现{count}个病点，其中{high_count}个高风险"
        elif count > 0:
            return f"发现{count}个中低风险病点"
        else:
            return "命盘格局良好"
