"""
TimingStrategy - 限运进退策略

根据运势好坏提供进退策略建议
原著依据：《紫微斗数精成》第十六章方法10（第7160行）

核心原则：
- 好运时把握机遇，创造更好成效
- 坏运时以退为守，不要妄动
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum


class TimingPhase(Enum):
    """时机阶段"""
    DAXIAN = "大限"
    LIUNIAN = "流年"
    LIUYUE = "流月"


class ActionStance(Enum):
    """行动姿态"""
    ADVANCE = "进"      # 积极进取
    DEFEND = "守"       # 保守稳健
    RETREAT = "退"      # 收缩退让
    WAIT = "待"         # 静待时机


@dataclass
class TimingStrategyResult:
    """时机策略结果"""
    phase: TimingPhase                # 阶段
    fortune_level: str                # 运势等级
    recommended_stance: ActionStance  # 推荐姿态
    career_strategy: str              # 事业策略
    wealth_strategy: str              # 财运策略
    relationship_strategy: str         # 人际策略
    health_strategy: str               # 健康策略
    investment_advice: str            # 投资建议
    specific_actions: List[str]       # 具体行动
    avoid_actions: List[str]          # 避免行动
    timing_notes: str                 # 时机提示


class TimingStrategy:
    """
    限运进退策略器
    
    根据运势提供进退攻守策略
    """
    
    def __init__(self):
        pass
    
    def analyze_timing(
        self,
        natal_plate: Dict[str, Any],
        current_daxian: Dict[str, Any],
        liunian_info: Optional[Dict] = None,
        phase: TimingPhase = TimingPhase.LIUNIAN
    ) -> TimingStrategyResult:
        """
        分析时机策略
        
        Args:
            natal_plate: 本命盘
            current_daxian: 当前大限
            liunian_info: 流年信息（可选）
            phase: 分析阶段
            
        Returns:
            TimingStrategyResult 策略结果
        """
        # 评估运势
        fortune = self._assess_fortune(
            natal_plate, current_daxian, liunian_info, phase
        )
        
        # 确定姿态
        stance = self._determine_stance(fortune["level"], phase)
        
        # 各领域策略
        career = self._career_strategy(fortune["level"], stance)
        wealth = self._wealth_strategy(fortune["level"], stance)
        relationship = self._relationship_strategy(fortune["level"])
        health = self._health_strategy(fortune["level"])
        investment = self._investment_advice(fortune["level"], stance)
        
        # 具体行动
        actions = self._specific_actions(stance, fortune)
        avoid = self._avoid_actions(stance)
        
        # 时机提示
        notes = self._timing_notes(fortune, phase)
        
        return TimingStrategyResult(
            phase=phase,
            fortune_level=fortune["level"],
            recommended_stance=stance,
            career_strategy=career,
            wealth_strategy=wealth,
            relationship_strategy=relationship,
            health_strategy=health,
            investment_advice=investment,
            specific_actions=actions,
            avoid_actions=avoid,
            timing_notes=notes
        )
    
    def _assess_fortune(
        self,
        natal_plate: Dict,
        daxian: Dict,
        liunian: Optional[Dict],
        phase: TimingPhase
    ) -> Dict:
        """评估运势"""
        lucky_count = 0
        unlucky_count = 0
        
        # 评估对象
        target_plate = liunian if (phase == TimingPhase.LIUNIAN and liunian) else daxian
        
        # 检查主要宫位
        key_palaces = ["命宫", "官禄宫", "财帛宫"]
        
        for palace in key_palaces:
            palace_info = target_plate.get(palace, {})
            stars = palace_info.get("星曜", [])
            sha = palace_info.get("煞星", [])
            
            # 吉星列表
            lucky_stars = ["紫微", "天府", "天相", "天梁", "太阳", "太阴",
                          "天同", "禄存", "化禄", "化科", "天魁", "天钺",
                          "文昌", "文曲", "左辅", "右弼"]
            
            # 凶星列表
            unlucky_stars = ["擎羊", "陀罗", "火星", "铃星", "地空", "地劫",
                            "七杀", "破军", "廉贞", "巨门"]
            
            for star in stars:
                if star in lucky_stars:
                    lucky_count += 1
                if star in unlucky_stars:
                    unlucky_count += 1
            
            unlucky_count += len(sha)
        
        # 计算运势等级
        if lucky_count >= unlucky_count * 2:
            level = "大吉"
        elif lucky_count > unlucky_count:
            level = "吉"
        elif lucky_count == unlucky_count:
            level = "平"
        elif unlucky_count > lucky_count * 2:
            level = "凶"
        else:
            level = "小凶"
        
        return {
            "level": level,
            "lucky_count": lucky_count,
            "unlucky_count": unlucky_count
        }
    
    def _determine_stance(self, fortune_level: str, phase: TimingPhase) -> ActionStance:
        """确定行动姿态"""
        if fortune_level in ["大吉", "吉"]:
            return ActionStance.ADVANCE
        elif fortune_level == "平":
            return ActionStance.DEFEND
        elif fortune_level == "小凶":
            return ActionStance.WAIT
        else:  # 凶
            return ActionStance.RETREAT
    
    def _career_strategy(self, fortune: str, stance: ActionStance) -> str:
        """事业策略"""
        strategies = {
            ActionStance.ADVANCE: "积极进取，把握晋升机会，可考虑跳槽或创业",
            ActionStance.DEFEND: "稳健经营，巩固现有成果，不宜大幅变动",
            ActionStance.WAIT: "静观其变，等待合适时机，做好准备",
            ActionStance.RETREAT: "收缩战线，避免重大决策，减少损失"
        }
        
        return strategies.get(stance, "保持现状")
    
    def _wealth_strategy(self, fortune: str, stance: ActionStance) -> str:
        """财运策略"""
        strategies = {
            ActionStance.ADVANCE: "积极理财，把握投资机会，可适度冒险",
            ActionStance.DEFEND: "稳健理财，保本为主，控制支出",
            ActionStance.WAIT: "观望市场，暂缓大额投资，积累资本",
            ActionStance.RETREAT: "紧缩开支，避免借贷，保存实力"
        }
        
        return strategies.get(stance, "正常理财")
    
    def _relationship_strategy(self, fortune: str) -> str:
        """人际策略"""
        if fortune in ["大吉", "吉"]:
            return "多结善缘，拓展人脉，把握贵人运"
        elif fortune == "平":
            return "维持现状，珍惜老朋友"
        else:
            return "低调行事，避免是非，少管闲事"
    
    def _health_strategy(self, fortune: str) -> str:
        """健康策略"""
        if fortune in ["大吉", "吉"]:
            return "精力充沛，可适当锻炼增强体质"
        elif fortune == "平":
            return "正常作息，预防为主"
        else:
            return "注意休息，避免过度劳累，定期体检"
    
    def _investment_advice(self, fortune: str, stance: ActionStance) -> str:
        """投资建议"""
        if stance == ActionStance.ADVANCE:
            return "可进取型投资，股票、基金等，但要分散风险"
        elif stance == ActionStance.DEFEND:
            return "稳健型投资，债券、定期存款等保本产品"
        elif stance == ActionStance.WAIT:
            return "观望为主，少量试水，不重仓"
        else:
            return "不投资或撤资，现金为王"
    
    def _specific_actions(self, stance: ActionStance, fortune: Dict) -> List[str]:
        """具体行动建议"""
        actions = {
            ActionStance.ADVANCE: [
                "主动争取机会，展现才能",
                "拓展新业务或新领域",
                "加强学习提升竞争力",
                "积极社交建立人脉"
            ],
            ActionStance.DEFEND: [
                "巩固现有成果",
                "维护好客户关系",
                "提升专业能力",
                "控制成本支出"
            ],
            ActionStance.WAIT: [
                "观察形势变化",
                "储备资源和能力",
                "不做重大决定",
                "保持低调"
            ],
            ActionStance.RETREAT: [
                "减少不必要的开支",
                "避免风险性投资",
                "处理遗留问题",
                "保存实力等待时机"
            ]
        }
        
        return actions.get(stance, ["保持稳定"])
    
    def _avoid_actions(self, stance: ActionStance) -> List[str]:
        """避免行动"""
        avoids = {
            ActionStance.ADVANCE: [
                "不要过于冒进",
                "不要忽视风险",
                "不要得罪贵人"
            ],
            ActionStance.DEFEND: [
                "不要急于求成",
                "不要轻信他人",
                "不要大手大脚"
            ],
            ActionStance.WAIT: [
                "不要冲动决策",
                "不要错失准备的时机",
                "不要消极懈怠"
            ],
            ActionStance.RETREAT: [
                "不要硬撑",
                "不要冒险",
                "不要扩张",
                "不要借贷"
            ]
        }
        
        return avoids.get(stance, ["谨慎行事"])
    
    def _timing_notes(self, fortune: Dict, phase: TimingPhase) -> str:
        """时机提示"""
        level = fortune["level"]
        
        if phase == TimingPhase.DAXIAN:
            period = "十年大限"
        elif phase == TimingPhase.LIUNIAN:
            period = "当年流年"
        else:
            period = "当月流月"
        
        if level in ["大吉", "吉"]:
            return f"{period}运势良好，把握时机积极进取"
        elif level == "平":
            return f"{period}运势平稳，稳扎稳打"
        else:
            return f"{period}运势不佳，保守为上，等待转机"


# 便捷函数
def get_timing_strategy(
    natal_plate: Dict[str, Any],
    current_daxian: Dict[str, Any],
    liunian_info: Optional[Dict] = None,
    phase: TimingPhase = TimingPhase.LIUNIAN
) -> TimingStrategyResult:
    """
    便捷函数：获取时机策略
    
    Args:
        natal_plate: 本命盘
        current_daxian: 当前大限
        liunian_info: 流年信息
        phase: 阶段
        
    Returns:
        时机策略结果
    """
    advisor = TimingStrategy()
    return advisor.analyze_timing(natal_plate, current_daxian, liunian_info, phase)


__all__ = [
    'TimingStrategy',
    'TimingStrategyResult',
    'TimingPhase',
    'ActionStance',
    'get_timing_strategy'
]
