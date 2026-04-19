#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
紫微斗数宫位分析器
专注于命盘数据的分析功能，与命盘生成功能分离
"""

from typing import Dict, List, Any


class ZiweiPalaceAnalyzer:
    """
    紫微斗数宫位分析器
    基于已生成的命盘数据进行深度分析
    """

    def __init__(self, calculator=None):
        """
        初始化分析器

        Args:
            calculator: 可选的 ZiweiCalculator 实例，用于获取星曜亮度等信息
        """
        self.calculator = calculator
        self.star_brightness = {}
        if calculator:
            self.star_brightness = calculator.star_brightness

        # 星曜分类常量
        from ziwei.constants import (
            FOURTEEN_MAIN_STARS,
            SIX_LUCKY_STARS,
            SIX_SHA_STARS,
        )

        self.FOURTEEN_MAIN = list(FOURTEEN_MAIN_STARS)
        self.LUCKY_STARS = list(SIX_LUCKY_STARS) + ["禄存"]
        self.SHA_STARS = list(SIX_SHA_STARS)

    def analyze_palace_stars(
        self, palace_name: str, palace_info: Dict
    ) -> Dict[str, Any]:
        """
        分析指定宫位的星曜配置

        包括：
        1. 主星分析（亮度、力量评分）
        2. 辅星分析（吉凶影响）
        3. 组合分析（主星+辅星效应）
        4. 宫位综合评分

        Args:
            palace_name: 宫位名称
            palace_info: 宫位信息字典

        Returns:
            详细的星曜分析报告
        """
        result = {
            "宫位": palace_name,
            "地支": palace_info.get("地支", ""),
            "天干": palace_info.get("天干", ""),
            "主星分析": [],
            "辅星分析": [],
            "组合效应": [],
            "综合评分": 50,  # 基础分
            "吉凶判断": "平",
        }

        stars = palace_info.get("星曜", [])
        if not stars:
            result["吉凶判断"] = "空宫"
            return result

        # 分类星曜
        main_stars = [s for s in stars if s in self.FOURTEEN_MAIN]
        lucky_stars = [s for s in stars if s in self.LUCKY_STARS]
        sha_stars = [s for s in stars if s in self.SHA_STARS]
        hua_stars = [s for s in stars if "化" in s]

        palace_dizhi = palace_info.get("地支", "")

        # 分析主星
        total_main_score = 0
        for star in main_stars:
            brightness = self.get_star_brightness(star, palace_dizhi)
            score = self.get_star_brightness_score(brightness)
            total_main_score += score

            result["主星分析"].append(
                {
                    "星曜": star,
                    "亮度": brightness,
                    "评分": score,
                    "描述": self._get_brightness_description(star, brightness),
                }
            )

        # 分析辅星
        for star in lucky_stars:
            effect = self._get_lucky_star_effect(star, main_stars)
            result["辅星分析"].append(
                {
                    "星曜": star,
                    "类型": "吉星",
                    "效应": effect,
                    "影响": "正面",
                }
            )

        for star in sha_stars:
            effect = self._get_sha_star_effect(star, main_stars)
            result["辅星分析"].append(
                {
                    "星曜": star,
                    "类型": "煞星",
                    "效应": effect,
                    "影响": "负面",
                }
            )

        # 分析星曜组合
        if len(main_stars) >= 2:
            combo_desc = self._get_main_star_combination_desc(
                main_stars[0], main_stars[1]
            )
            result["组合效应"].append(
                {
                    "组合": f"{main_stars[0]}+{main_stars[1]}",
                    "描述": combo_desc,
                }
            )

        # 计算综合评分
        result["综合评分"] = min(
            100, max(0, 50 + total_main_score - len(sha_stars) * 5)
        )

        # 判断吉凶
        if result["综合评分"] >= 70:
            result["吉凶判断"] = "吉"
        elif result["综合评分"] >= 50:
            result["吉凶判断"] = "平"
        else:
            result["吉凶判断"] = "凶"

        return result

    def analyze_all_palaces(self, palace_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        分析所有宫位

        Args:
            palace_data: 宫位数据字典

        Returns:
            所有宫位的分析结果
        """
        analysis_result = {}

        for palace_name, palace_info in palace_data.items():
            analysis_result[palace_name] = self.analyze_palace_stars(
                palace_name, palace_info
            )

        # 生成总体评估
        overall_evaluation = self._generate_overall_evaluation(analysis_result)

        return {
            "宫位分析": analysis_result,
            "总体评估": overall_evaluation,
        }

    def comprehensive_assessment(self, plate_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        基于核心计算器的综合评估方法

        这是所有深度分析的核心接口，确保所有分析都基于 ziwei_calculator.py 的输出

        Args:
            plate_data: 命盘数据字典

        Returns:
            综合评估结果，包括综合评分、运势评级、运势趋势、总体策略等
        """
        assessment: Dict[str, Any] = {}

        # 获取命宫分析
        palaces = plate_data.get("palaces", {})
        ming_palace = palaces.get("命宫", {})

        # 使用核心计算器的分析方法
        palace_analysis = self.analyze_palace_stars("命宫", ming_palace)
        overall_score = palace_analysis.get("综合评分", 50)

        # 根据评分计算评级
        if overall_score >= 80:
            rating = "大吉"
            trend = "上升趋势"
        elif overall_score >= 60:
            rating = "吉"
            trend = "平稳向好"
        elif overall_score >= 40:
            rating = "平"
            trend = "平稳"
        else:
            rating = "凶"
            trend = "需要努力"

        # 生成总体策略
        overall_advice = self._generate_overall_evaluation(
            {"命宫分析": palace_analysis}
        )

        # 识别核心优势
        core_strengths = []
        main_stars = palace_analysis.get("主星分析", [])
        for star_info in main_stars:
            star_name = star_info.get("星曜", "")
            brightness = star_info.get("亮度", "")
            if brightness in ["庙", "旺"]:
                core_strengths.append(f"{star_name}入{brightness}，力量强劲")

        # 识别主要挑战
        main_challenges = []
        aux_analysis = palace_analysis.get("辅星分析", [])
        for aux_info in aux_analysis:
            if aux_info.get("类型") == "煞星":
                star_name = aux_info.get("星曜", "")
                main_challenges.append(f"{star_name}影响，需谨慎应对")

        # 识别关键宫位
        key_palaces = {}
        for palace_name, palace_info in palaces.items():
            palace_score = self.analyze_palace_stars(palace_name, palace_info).get(
                "综合评分", 50
            )
            if palace_score >= 70:
                key_palaces[palace_name] = f"优势宫位（评分{palace_score}）"

        # 组装综合评估结果
        assessment = {
            "综合评分": overall_score,
            "运势评级": rating,
            "运势趋势": trend,
            "总体策略": overall_advice,
            "核心优势": core_strengths if core_strengths else ["命格平和，需努力耕耘"],
            "主要挑战": main_challenges if main_challenges else ["无明显挑战"],
            "关键宫位": key_palaces if key_palaces else {"命宫": "核心宫位"},
            "评分细项": {
                "先天格局": overall_score,
                "核心优势数": len(core_strengths),
                "主要挑战数": len(main_challenges),
            },
        }

        return assessment

    def analyze_liunian_star_effects(
        self, liunian_plate_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        分析流年星曜效应

        Args:
            liunian_plate_data: 流年命盘数据

        Returns:
            流年星曜效应分析结果
        """
        result = {
            "流年四化效应": [],
            "禄存效应": {},
            "天马效应": {},
            "擎羊陀罗效应": {},
            "宫位效应": [],
        }

        # 分析流年四化
        hua_data = liunian_plate_data.get("hua", {})
        liunian_hua = hua_data.get("流年四化", {})

        for star, hua_type in liunian_hua.items():
            result["流年四化效应"].append(
                {
                    "星曜": star,
                    "四化": hua_type,
                    "效应": f"{star}{hua_type}，力量转化",
                }
            )

        # 分析禄存效应
        lucun_dizhi = liunian_plate_data.get("禄存位置", "")
        if lucun_dizhi:
            result["禄存效应"] = self._analyze_lucun_effect(lucun_dizhi)

        # 分析天马效应
        tianma_dizhi = liunian_plate_data.get("天马位置", "")
        if tianma_dizhi:
            result["天马效应"] = self._analyze_tianma_effect(tianma_dizhi)

        # 分析擎羊陀罗效应
        qingyang_dizhi = liunian_plate_data.get("擎羊位置", "")
        tuoluo_dizhi = liunian_plate_data.get("陀罗位置", "")
        if qingyang_dizhi or tuoluo_dizhi:
            result["擎羊陀罗效应"] = self._analyze_qingyang_tuoluo_effect(
                qingyang_dizhi, tuoluo_dizhi
            )

        # 分析宫位效应
        palaces = liunian_plate_data.get("palaces", {})
        for palace_name, palace_info in palaces.items():
            palace_effect = self._calculate_liunian_palace_effect(
                palace_name, palace_info
            )
            if palace_effect:
                result["宫位效应"].append(palace_effect)

        return result

    def get_star_brightness(self, star_name: str, dizhi: str) -> str:
        """
        获取星曜在指定地支的亮度

        Args:
            star_name: 星曜名称
            dizhi: 地支

        Returns:
            亮度等级（庙、旺、得、利、平、陷）
        """
        if self.calculator:
            return self.calculator.get_star_brightness(star_name, dizhi)
        return "平"

    def get_star_brightness_score(self, brightness_level: str) -> int:
        """
        获取亮度等级对应的分数

        Args:
            brightness_level: 亮度等级

        Returns:
            分数（0-10）
        """
        if self.calculator:
            return self.calculator.get_star_brightness_score(brightness_level)

        score_map = {
            "庙": 10,
            "旺": 8,
            "得": 6,
            "利": 5,
            "平": 3,
            "陷": 0,
        }
        return score_map.get(brightness_level, 3)

    def _get_brightness_description(self, star: str, brightness: str) -> str:
        """获取星曜亮度的描述"""
        descriptions = {
            "庙": f"{star}入庙，力量最强",
            "旺": f"{star}入旺，力量强劲",
            "得": f"{star}入得，力量尚可",
            "利": f"{star}入利，有利",
            "平": f"{star}入平，力量一般",
            "陷": f"{star}入陷，力量减弱",
        }
        return descriptions.get(brightness, f"{star}亮度{brightness}")

    def _get_lucky_star_effect(self, lucky_star: str, main_stars: List[str]) -> str:
        """获取吉星对主星的辅助效应"""
        effects = {
            "禄存": "禄存同宫，财运增强",
            "化禄": "化禄同宫，主星力量转化为财运",
            "化权": "化权同宫，主星力量转化为权威",
            "化科": "化科同宫，主星力量转化为名声",
            "文昌": "文昌同宫，才华智慧增强",
            "文曲": "文曲同宫，艺术才华增强",
            "天魁": "天魁同宫，贵人扶持",
            "天钺": "天钺同宫，贵人暗助",
            "左辅": "左辅同宫，助力增强",
            "右弼": "右弼同宫，辅助有力",
        }
        return effects.get(lucky_star, f"{lucky_star}同宫，力量得到辅助")

    def _get_sha_star_effect(self, sha_star: str, main_stars: List[str]) -> str:
        """获取煞星对主星的影响效应"""
        effects = {
            "擎羊": "擎羊同宫，刑伤争斗",
            "陀罗": "陀罗同宫，阻碍拖延",
            "火星": "火星同宫，暴躁冲动",
            "铃星": "铃星同宫，惊恐不安",
            "地空": "地空同宫，空亡减力",
            "地劫": "地劫同宫，劫夺损失",
        }
        return effects.get(sha_star, f"{sha_star}同宫，需谨慎应对")

    def _get_main_star_combination_desc(self, star1: str, star2: str) -> str:
        """获取主星组合的描述"""
        combinations = {
            ("紫微", "天机"): "紫微天机同宫，帝相得辅，权谋双全",
            ("紫微", "太阳"): "紫微太阳同宫，日照帝座，声名显赫",
            ("紫微", "武曲"): "紫微武曲同宫，权财双得",
            ("天机", "天梁"): "天机天梁同宫，善谋善断",
            ("天机", "太阴"): "天机太阴同宫，智谋深沉",
            ("太阳", "太阴"): "太阳太阴同宫，日月同辉，阴阳调和",
            ("天同", "天梁"): "天同天梁同宫，福寿双全",
            ("天同", "太阴"): "天同太阴同宫，清高享乐",
        }
        return combinations.get((star1, star2), f"{star1}与{star2}同宫")

    def _generate_overall_evaluation(self, analysis_result: Dict) -> str:
        """生成总体评估"""
        evaluations = []

        # 基于命宫分析生成评估
        if "命宫分析" in analysis_result:
            ming_analysis = analysis_result["命宫分析"]
            main_stars = [s.get("星曜", "") for s in ming_analysis.get("主星分析", [])]
            aux_stars = ming_analysis.get("辅星分析", [])
            score = ming_analysis.get("综合评分", 50)

            if score >= 70:
                evaluations.append("命格上佳，主星得力，运势亨通")
            elif score >= 50:
                evaluations.append("命格中等，需努力耕耘")
            else:
                evaluations.append("命格偏弱，需谨慎行事")

            if main_stars:
                if "紫微" in main_stars:
                    evaluations.append("紫微坐命，主有领导才能，权威显赫")
                elif "天机" in main_stars:
                    evaluations.append("天机坐命，主聪明机智，善谋略")
                elif "太阳" in main_stars:
                    evaluations.append("太阳坐命，主光明磊落，声名远播")
                elif "武曲" in main_stars:
                    evaluations.append("武曲坐命，主财运亨通，善于理财")

        return "\n".join(evaluations) if evaluations else "命格平平，需努力耕耘"

    def _analyze_lucun_effect(self, lucun_dizhi: str) -> Dict[str, str]:
        """分析禄存效应"""
        return {
            "位置": lucun_dizhi,
            "效应": f"禄存落{lucun_dizhi}，财运亨通",
            "建议": "把握财运机会，稳健理财",
        }

    def _analyze_tianma_effect(self, tianma_dizhi: str) -> Dict[str, str]:
        """分析天马效应"""
        return {
            "位置": tianma_dizhi,
            "效应": f"天马落{tianma_dizhi}，奔波求财",
            "建议": "积极行动，把握机会",
        }

    def _analyze_qingyang_tuoluo_effect(
        self, qingyang_dizhi: str, tuoluo_dizhi: str
    ) -> Dict[str, str]:
        """分析擎羊陀罗效应"""
        effect = {}
        if qingyang_dizhi:
            effect["擎羊位置"] = qingyang_dizhi
            effect["擎羊效应"] = f"擎羊落{qingyang_dizhi}，刑伤争斗"
        if tuoluo_dizhi:
            effect["陀罗位置"] = tuoluo_dizhi
            effect["陀罗效应"] = f"陀罗落{tuoluo_dizhi}，阻碍拖延"
        if effect:
            effect["建议"] = "谨慎行事，避免冲突"
        return effect

    def _calculate_liunian_palace_effect(
        self, palace_name: str, palace_info: Dict
    ) -> Dict[str, str]:
        """计算流年宫位效应

        分析维度：
        1. 主星配置（亮度、庙旺/落陷）
        2. 六吉星辅助作用
        3. 六煞星负面影响
        4. 四化星影响（化禄、化权、化科、化忌）
        5. 宫位综合评分
        """
        stars = palace_info.get("星曜", [])
        if not stars:
            return {
                "宫位": palace_name,
                "状态": "空宫",
                "效应": f"{palace_name}为空宫，力量较弱",
            }

        # 分类星曜
        from ziwei.constants import FOURTEEN_MAIN_STARS, SIX_LUCKY_STARS, SIX_SHA_STARS

        main_stars = [s for s in stars if s in FOURTEEN_MAIN_STARS]
        lucky_stars = [s for s in stars if s in SIX_LUCKY_STARS]
        sha_stars = [s for s in stars if s in SIX_SHA_STARS]
        hua_stars = [s for s in stars if "化" in s]

        # 分析主星质量
        palace_dizhi = palace_info.get("地支", "")
        main_star_analysis = []
        total_brightness_score = 0

        for star in main_stars:
            brightness = self.get_star_brightness(star, palace_dizhi)
            score = self.get_star_brightness_score(brightness)
            total_brightness_score += score
            main_star_analysis.append(
                {
                    "星曜": star,
                    "亮度": brightness,
                    "评分": score,
                }
            )

        # 计算综合评分
        lucky_score = len(lucky_stars) * 5
        sha_score = len(sha_stars) * (-3)
        total_score = 50 + total_brightness_score + lucky_score + sha_score
        total_score = max(0, min(100, total_score))

        # 判断宫位吉凶状态
        if total_score >= 70:
            status = "大吉"
        elif total_score >= 50:
            status = "中平"
        else:
            status = "不利"

        # 生成效应描述
        effect_parts = []
        if main_stars:
            effect_parts.append(f"主星：{', '.join(main_stars)}")
        if lucky_stars:
            effect_parts.append(f"吉星：{', '.join(lucky_stars)}")
        if sha_stars:
            effect_parts.append(f"煞星：{', '.join(sha_stars)}")
        if hua_stars:
            effect_parts.append(f"四化：{', '.join(hua_stars)}")

        return {
            "宫位": palace_name,
            "状态": status,
            "主星分析": main_star_analysis,
            "综合评分": total_score,
            "效应": f"{palace_name}为{status}"
            + (f"，{'；'.join(effect_parts)}" if effect_parts else ""),
        }
