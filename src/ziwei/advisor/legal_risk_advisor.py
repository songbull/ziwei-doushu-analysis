"""
LegalRiskAdvisor - 遵纪守法建议

为有牢狱官灾风险的命盘提供法律风险防范建议
原著依据：《紫微斗数精成》第十六章方法5（第7155行）

核心原则：
- 命里有牢狱官灾者，应严格遵守法律
- 避免官非、诉讼、违法行为
- 谨慎处理合同、财务事宜
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum


class RiskLevel(Enum):
    """风险等级"""
    HIGH = "高"
    MEDIUM = "中"
    LOW = "低"
    NONE = "无"


@dataclass
class LegalRiskResult:
    """法律风险分析结果"""
    has_legal_risk: bool              # 是否有法律风险
    risk_level: RiskLevel            # 风险等级
    risk_palaces: List[str]          # 风险宫位
    risk_stars: List[str]            # 风险星曜
    risk_periods: List[str]        # 风险时期
    precautions: List[str]            # 预防措施
    behavior_guidelines: List[str]   # 行为准则
    contracts_advice: str            # 合同建议
    financial_advice: str            # 财务建议
    dispute_resolution: str          # 纠纷处理建议


class LegalRiskAdvisor:
    """
    法律风险建议器
    
    检测命盘中官非牢狱风险，提供防范建议
    """
    
    # 法律风险相关星曜
    LEGAL_RISK_STARS = [
        "擎羊", "陀罗", "火星", "铃星",  # 四煞星
        "地空", "地劫",                     # 空劫
        "天刑", "天姚", "天虚", "天哭"     # 刑耗星
    ]
    
    # 官非星
    DISPUTE_STARS = ["巨门", "廉贞", "七杀", "贪狼"]
    
    # 牢狱相关宫位
    LEGAL_PALACES = ["官禄宫", "疾厄宫", "迁移宫", "父母宫"]
    
    def __init__(self):
        pass
    
    def analyze_legal_risk(
        self,
        natal_plate: Dict[str, Any],
        current_daxian: Optional[Dict] = None,
        liunian_info: Optional[Dict] = None
    ) -> LegalRiskResult:
        """
        分析法律风险
        
        Args:
            natal_plate: 本命盘
            current_daxian: 当前大限（可选）
            liunian_info: 流年信息（可选）
            
        Returns:
            LegalRiskResult 风险分析结果
        """
        # 检测本命盘风险
        natal_risk = self._check_natal_risk(natal_plate)
        
        # 检测大限风险
        daxian_risk = []
        if current_daxian:
            daxian_risk = self._check_period_risk(current_daxian, "大限")
        
        # 检测流年风险
        liunian_risk = []
        if liunian_info:
            liunian_risk = self._check_period_risk(liunian_info, "流年")
        
        # 综合风险
        all_risk_stars = list(set(natal_risk["stars"] + daxian_risk + liunian_risk))
        all_risk_palaces = list(set(natal_risk["palaces"]))
        
        # 评估风险等级
        risk_level = self._assess_risk_level(
            len(all_risk_stars),
            len(all_risk_palaces),
            bool(current_daxian),
            bool(liunian_info)
        )
        
        # 生成建议
        precautions = self._generate_precautions(risk_level, all_risk_stars)
        guidelines = self._generate_guidelines(risk_level)
        contracts = self._contracts_advice(risk_level)
        financial = self._financial_advice(risk_level)
        dispute = self._dispute_resolution(risk_level)
        
        # 风险时期
        risk_periods = []
        if daxian_risk:
            risk_periods.append("当前大限")
        if liunian_risk:
            risk_periods.append("当前流年")
        if not risk_periods:
            risk_periods.append("本命存在")
        
        return LegalRiskResult(
            has_legal_risk=len(all_risk_stars) > 0,
            risk_level=risk_level,
            risk_palaces=all_risk_palaces,
            risk_stars=all_risk_stars,
            risk_periods=risk_periods,
            precautions=precautions,
            behavior_guidelines=guidelines,
            contracts_advice=contracts,
            financial_advice=financial,
            dispute_resolution=dispute
        )
    
    def _check_natal_risk(self, natal_plate: Dict) -> Dict:
        """检查本命盘风险"""
        risk_stars = []
        risk_palaces = []
        
        for palace_name, palace_info in natal_plate.items():
            if not isinstance(palace_info, dict):
                continue
            
            stars = palace_info.get("星曜", [])
            sha_stars = palace_info.get("煞星", [])
            
            # 检查风险星
            for star in stars + sha_stars:
                if star in self.LEGAL_RISK_STARS:
                    risk_stars.append(star)
                    if palace_name not in risk_palaces:
                        risk_palaces.append(palace_name)
            
            # 检查官非星组合
            dispute_count = sum(1 for s in stars if s in self.DISPUTE_STARS)
            if dispute_count >= 2:
                for s in stars:
                    if s in self.DISPUTE_STARS and s not in risk_stars:
                        risk_stars.append(s)
                if palace_name not in risk_palaces:
                    risk_palaces.append(palace_name)
        
        return {"stars": risk_stars, "palaces": risk_palaces}
    
    def _check_period_risk(self, period_plate: Dict, period_name: str) -> List[str]:
        """检查时期风险"""
        risk_stars = []
        
        for palace_name in self.LEGAL_PALACES:
            palace_info = period_plate.get(palace_name, {})
            stars = palace_info.get("星曜", [])
            
            for star in stars:
                if star in self.LEGAL_RISK_STARS and star not in risk_stars:
                    risk_stars.append(star)
        
        return risk_stars
    
    def _assess_risk_level(
        self,
        star_count: int,
        palace_count: int,
        has_daxian: bool,
        has_liunian: bool
    ) -> RiskLevel:
        """评估风险等级"""
        if star_count >= 4 and has_liunian:
            return RiskLevel.HIGH
        elif star_count >= 3 and has_daxian:
            return RiskLevel.HIGH
        elif star_count >= 2:
            return RiskLevel.MEDIUM
        elif star_count >= 1:
            return RiskLevel.LOW
        else:
            return RiskLevel.NONE
    
    def _generate_precautions(self, risk_level: RiskLevel, risk_stars: List[str]) -> List[str]:
        """生成预防措施"""
        precautions = [
            "严格遵守法律法规，不触犯刑法",
            "谨慎签署合同，仔细阅读条款",
            "避免参与非法经营活动",
            "财务往来留有凭证，账目清晰"
        ]
        
        if risk_level == RiskLevel.HIGH:
            precautions.extend([
                "高风险期避免借贷、担保",
                "避免与他人发生经济纠纷",
                "出行注意交通安全，遵守交规",
                "遇到法律问题及时咨询专业律师"
            ])
        
        if "擎羊" in risk_stars or "陀罗" in risk_stars:
            precautions.append("特别注意避免暴力冲突，遇事冷静")
        
        if "火星" in risk_stars or "铃星" in risk_stars:
            precautions.append("控制脾气，避免冲动行事")
        
        return precautions
    
    def _generate_guidelines(self, risk_level: RiskLevel) -> List[str]:
        """生成行为准则"""
        guidelines = [
            "诚实守信，不欺诈",
            "依法纳税，不偷漏税",
            "遵守交通规则，不酒驾"
        ]
        
        if risk_level in [RiskLevel.HIGH, RiskLevel.MEDIUM]:
            guidelines.extend([
                "不参与非法集会或激进活动",
                "网络发言谨慎，不传谣不信谣",
                "商业活动合规经营，不越红线"
            ])
        
        return guidelines
    
    def _contracts_advice(self, risk_level: RiskLevel) -> str:
        """合同建议"""
        if risk_level == RiskLevel.HIGH:
            return "所有合同必须经过专业律师审核，避免签署担保协议，不参与合伙经营"
        elif risk_level == RiskLevel.MEDIUM:
            return "重要合同请律师把关，仔细阅读违约责任条款，避免口头协议"
        else:
            return "正常签署合同，注意保留凭证"
    
    def _financial_advice(self, risk_level: RiskLevel) -> str:
        """财务建议"""
        if risk_level == RiskLevel.HIGH:
            return "高风险期避免大额借贷、担保他人、参与非法集资，财务公开透明"
        elif risk_level == RiskLevel.MEDIUM:
            return "谨慎借贷，不做担保，保留财务凭证"
        else:
            return "正常理财，合法合规"
    
    def _dispute_resolution(self, risk_level: RiskLevel) -> str:
        """纠纷处理建议"""
        if risk_level == RiskLevel.HIGH:
            return "遇纠纷优先调解，避免诉讼，必要时请律师代理，不私自处理"
        elif risk_level == RiskLevel.MEDIUM:
            return "尽量和解，诉讼为最后手段"
        else:
            return "依法维护权益，理性处理"


# 便捷函数
def check_legal_risk(
    natal_plate: Dict[str, Any],
    current_daxian: Optional[Dict] = None,
    liunian_info: Optional[Dict] = None
) -> LegalRiskResult:
    """
    便捷函数：检查法律风险
    
    Args:
        natal_plate: 本命盘
        current_daxian: 当前大限（可选）
        liunian_info: 流年信息（可选）
        
    Returns:
        法律风险分析结果
    """
    advisor = LegalRiskAdvisor()
    return advisor.analyze_legal_risk(natal_plate, current_daxian, liunian_info)


__all__ = [
    'LegalRiskAdvisor',
    'LegalRiskResult',
    'RiskLevel',
    'check_legal_risk'
]
