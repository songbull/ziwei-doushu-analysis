"""
ShapolangStrategy - 杀破狼应对策略

提供杀破狼限运的应对方法和建议
原著依据：《紫微斗数精成》第十六章方法9（第7159行）

核心原则：
- 杀破狼限运主变动、开创
- 宜开创、读书、学技艺
- 不宜守成、安坐
- 变动中求发展
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum


class ShapolangPhase(Enum):
    """杀破狼限运阶段"""

    DAXIAN = "大限"
    LIUNIAN = "流年"
    LIUYUE = "流月"


class ActionType(Enum):
    """行动类型"""

    CREATE = "开创"  # 创业、创新
    STUDY = "学习"  # 读书、学技艺
    MOVE = "变动"  # 搬家、换工作
    AVOID = "避免"  # 避免某些行为
    PREPARE = "准备"  # 储备、积累


@dataclass
class StrategyAction:
    """策略行动"""

    action_type: ActionType
    description: str
    reason: str
    priority: str  # 高/中/低


@dataclass
class ShapolangStrategyResult:
    """杀破狼策略结果"""

    is_shapolang_period: bool  # 是否杀破狼限运
    phase: ShapolangPhase  # 阶段
    affected_palace: str  # 影响宫位
    main_star: str  # 主星
    risk_level: str  # 风险等级
    suitable_actions: List[StrategyAction]  # 适合的行动
    unsuitable_actions: List[StrategyAction]  # 不适合的行动
    career_strategy: str  # 事业策略
    wealth_strategy: str  # 财运策略
    relationship_strategy: str  # 人际策略
    health_strategy: str  # 健康策略
    timeline: str  # 时间线建议


class ShapolangStrategy:
    """
    杀破狼应对策略器

    为杀破狼限运提供应对建议和策略指导
    """

    # 杀破狼三星
    SHAPOLANG_STARS = ["七杀", "破军", "贪狼"]

    # 各星特性
    STAR_CHARACTERISTICS = {
        "七杀": {
            "性质": "开创、冲锋、决断",
            "正面": ["有魄力", "执行力强", "敢于冒险"],
            "负面": ["冲动", "孤克", "易有官非"],
            "适合": ["武职", "管理", "创业", "技术"],
            "避免": ["文职", "守成", "安逸工作"],
        },
        "破军": {
            "性质": "破旧立新、变动、先破后立",
            "正面": ["创新力强", "不畏变革", "开创精神"],
            "负面": ["破坏性强", "不稳定", "易有损失"],
            "适合": ["创新", "研发", "改革", "艺术"],
            "避免": ["保守", "稳定工作", "守业"],
        },
        "贪狼": {
            "性质": "欲望、才艺、交际、桃花",
            "正面": ["多才多艺", "善于交际", "适应力强"],
            "负面": ["欲望过多", "易陷桃花", "不专注"],
            "适合": ["演艺", "销售", "公关", "艺术"],
            "避免": ["单调工作", "闭门造车", "过于保守"],
        },
    }

    def __init__(self):
        pass

    def analyze_strategy(
        self,
        natal_plate: Dict[str, Any],
        current_palaces: Dict[str, Any],
        phase: ShapolangPhase,
        age: int = 0,
    ) -> ShapolangStrategyResult:
        """
        分析杀破狼限运并提供应对策略

        Args:
            natal_plate: 本命盘
            current_palaces: 当前限运宫位
            phase: 限运阶段
            age: 当前年龄

        Returns:
            ShapolangStrategyResult 策略结果
        """
        # 检查是否有杀破狼
        is_shapolang, main_star, affected_palace = self._detect_shapolang(
            natal_plate, current_palaces
        )

        if not is_shapolang:
            return ShapolangStrategyResult(
                is_shapolang_period=False,
                phase=phase,
                affected_palace="",
                main_star="",
                risk_level="低",
                suitable_actions=[],
                unsuitable_actions=[],
                career_strategy="非杀破狼限运，按正常规划",
                wealth_strategy="正常理财",
                relationship_strategy="正常交往",
                health_strategy="保持健康",
                timeline="无特殊时间要求",
            )

        # 获取该星特性
        char = self.STAR_CHARACTERISTICS.get(main_star, {})

        # 评估风险
        risk = self._assess_risk(main_star, current_palaces, phase)

        # 生成适合的行动
        suitable = self._generate_suitable_actions(main_star, char, phase)

        # 生成不适合的行动
        unsuitable = self._generate_unsuitable_actions(main_star, char)

        # 各领域策略
        career = self._career_strategy(main_star, char, phase)
        wealth = self._wealth_strategy(main_star, phase)
        relationship = self._relationship_strategy(main_star)
        health = self._health_strategy(main_star)

        # 时间线建议
        timeline = self._timeline_suggestion(phase, age)

        return ShapolangStrategyResult(
            is_shapolang_period=True,
            phase=phase,
            affected_palace=affected_palace,
            main_star=main_star,
            risk_level=risk,
            suitable_actions=suitable,
            unsuitable_actions=unsuitable,
            career_strategy=career,
            wealth_strategy=wealth,
            relationship_strategy=relationship,
            health_strategy=health,
            timeline=timeline,
        )

    def _detect_shapolang(self, natal_plate: Dict, current_palaces: Dict) -> tuple:
        """
        检测杀破狼

        Returns:
            (是否检测到, 主星, 宫位)
        """
        # 检查命宫
        ming_palace = current_palaces.get("命宫", {})
        ming_stars = ming_palace.get("星曜", [])

        for star in self.SHAPOLANG_STARS:
            if star in ming_stars:
                return True, star, "命宫"

        # 检查事业宫
        guanlu = current_palaces.get("官禄宫", {})
        guanlu_stars = guanlu.get("星曜", [])

        for star in self.SHAPOLANG_STARS:
            if star in guanlu_stars:
                return True, star, "官禄宫"

        # 检查财帛宫
        caibo = current_palaces.get("财帛宫", {})
        caibo_stars = caibo.get("星曜", [])

        for star in self.SHAPOLANG_STARS:
            if star in caibo_stars:
                return True, star, "财帛宫"

        return False, "", ""

    def _assess_risk(
        self, main_star: str, current_palaces: Dict, phase: ShapolangPhase
    ) -> str:
        """评估风险等级"""
        # 获取亮度
        ming_palace = current_palaces.get("命宫", {})
        brightness = ming_palace.get("亮度", "")

        # 检查煞星
        sha_count = len(ming_palace.get("煞星", []))

        if phase == ShapolangPhase.DAXIAN:
            base_risk = "高" if main_star == "破军" else "中"
        elif phase == ShapolangPhase.LIUNIAN:
            base_risk = "中"
        else:
            base_risk = "低"

        # 亮度调整
        if brightness in ["庙", "旺"]:
            if base_risk == "高":
                return "中"
            elif base_risk == "中":
                return "低"

        if brightness == "陷" or sha_count >= 2:
            if base_risk == "中":
                return "高"

        return base_risk

    def _generate_suitable_actions(
        self, main_star: str, char: Dict, phase: ShapolangPhase
    ) -> List[StrategyAction]:
        """生成适合的行动"""
        actions = []

        # 开创
        if main_star in ["七杀", "破军"]:
            actions.append(
                StrategyAction(
                    action_type=ActionType.CREATE,
                    description="勇于创新，尝试新领域",
                    reason=f"{main_star}限运利于开创",
                    priority="高",
                )
            )

        # 学习
        actions.append(
            StrategyAction(
                action_type=ActionType.STUDY,
                description="学习新技能，提升专业能力",
                reason="杀破狼限运宜充实自我",
                priority="高",
            )
        )

        # 变动
        if main_star == "破军":
            actions.append(
                StrategyAction(
                    action_type=ActionType.MOVE,
                    description="考虑换工作、搬家或转型",
                    reason="破军主破旧立新",
                    priority="中",
                )
            )

        # 准备
        if phase == ShapolangPhase.DAXIAN:
            actions.append(
                StrategyAction(
                    action_type=ActionType.PREPARE,
                    description="储备资源，为变动做准备",
                    reason="大限周期长，需有准备",
                    priority="中",
                )
            )

        return actions

    def _generate_unsuitable_actions(
        self, main_star: str, char: Dict
    ) -> List[StrategyAction]:
        """生成不适合的行动"""
        actions = []

        # 守成
        actions.append(
            StrategyAction(
                action_type=ActionType.AVOID,
                description="避免安于现状，不思进取",
                reason="杀破狼限运不宜守成",
                priority="高",
            )
        )

        # 过于保守的投资
        if main_star == "贪狼":
            actions.append(
                StrategyAction(
                    action_type=ActionType.AVOID,
                    description="避免感情用事，桃花纠纷",
                    reason="贪狼易陷桃花",
                    priority="高",
                )
            )

        return actions

    def _career_strategy(
        self, main_star: str, char: Dict, phase: ShapolangPhase
    ) -> str:
        """事业策略"""
        strategies = {
            "七杀": "宜管理、武职、创业，把握决断时机",
            "破军": "宜创新、研发、改革，破旧立新",
            "贪狼": "宜演艺、销售、公关，发挥才艺",
        }

        base = strategies.get(main_star, "宜变动中求发展")

        if phase == ShapolangPhase.DAXIAN:
            return f"{base}。此为十年大限，可考虑事业转型"
        elif phase == ShapolangPhase.LIUNIAN:
            return f"{base}。流年变动，把握当年机遇"
        else:
            return base

    def _wealth_strategy(self, main_star: str, phase: ShapolangPhase) -> str:
        """财运策略"""
        if main_star == "破军":
            return "财运起伏大，宜保守理财，避免大额投资"
        elif main_star == "七杀":
            return "宜风险投资，但要控制风险，见好就收"
        elif main_star == "贪狼":
            return "财源多路，但易因欲望破财，注意节制"
        return "正常理财"

    def _relationship_strategy(self, main_star: str) -> str:
        """人际策略"""
        if main_star == "七杀":
            return "人际关系宜直接坦率，注意控制脾气"
        elif main_star == "破军":
            return "人际易有变动，珍惜稳定关系"
        elif main_star == "贪狼":
            return "社交活跃，但需防桃花纠纷"
        return "正常交往"

    def _health_strategy(self, main_star: str) -> str:
        """健康策略"""
        if main_star == "七杀":
            return "注意外伤、意外，避免危险活动"
        elif main_star == "破军":
            return "注意消耗性疾病，多休息"
        elif main_star == "贪狼":
            return "注意肾水、泌尿系统，节制欲望"
        return "保持健康"

    def _timeline_suggestion(self, phase: ShapolangPhase, age: int) -> str:
        """时间线建议"""
        if phase == ShapolangPhase.DAXIAN:
            return "十年大限，前三年筹备，中间四年执行，后三年收尾"
        elif phase == ShapolangPhase.LIUNIAN:
            return "当年把握春季和秋季的机会"
        else:
            return "当月宜动不宜静"

    def get_specific_advice(
        self, main_star: str, palace: str, question_type: str
    ) -> str:
        """
        获取特定建议

        Args:
            main_star: 杀破狼主星
            palace: 宫位
            question_type: 问题类型(事业/财运/感情/健康)

        Returns:
            具体建议
        """
        advice_map = {
            "事业": {
                "七杀": "宜管理层、决策层工作，把握机会",
                "破军": "宜创新、转型、新领域开拓",
                "贪狼": "宜销售、公关、艺术相关工作",
            },
            "财运": {
                "七杀": "宜进取型投资，注意风险",
                "破军": "财运波动，保守为宜",
                "贪狼": "财源广进，注意节制",
            },
            "感情": {
                "七杀": "感情直接，注意沟通方式",
                "破军": "感情多变，珍惜稳定关系",
                "贪狼": "桃花旺盛，注意选择",
            },
            "健康": {
                "七杀": "防外伤，注意安全",
                "破军": "防消耗，注意休息",
                "贪狼": "防肾水，节制欲望",
            },
        }

        return advice_map.get(question_type, {}).get(main_star, "宜变动中求发展")


# 便捷函数
def get_shapolang_strategy(
    natal_plate: Dict[str, Any],
    current_palaces: Dict[str, Any],
    phase: ShapolangPhase,
    age: int = 0,
) -> ShapolangStrategyResult:
    """
    便捷函数：获取杀破狼策略

    Args:
        natal_plate: 本命盘
        current_palaces: 当前宫位
        phase: 限运阶段
        age: 年龄

    Returns:
        策略结果
    """
    advisor = ShapolangStrategy()
    return advisor.analyze_strategy(natal_plate, current_palaces, phase, age)


def is_shapolang_period(palaces: Dict[str, Any]) -> bool:
    """
    便捷函数：检查是否杀破狼限运

    Args:
        palaces: 宫位信息

    Returns:
        是否杀破狼限运
    """
    shapolang_stars = ["七杀", "破军", "贪狼"]

    for palace_info in palaces.values():
        stars = palace_info.get("星曜", [])
        if any(s in stars for s in shapolang_stars):
            return True

    return False


__all__ = [
    "ShapolangStrategy",
    "ShapolangStrategyResult",
    "StrategyAction",
    "ShapolangPhase",
    "ActionType",
    "get_shapolang_strategy",
    "is_shapolang_period",
]
