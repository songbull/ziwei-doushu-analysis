"""
本命分析器实现
"""

from typing import Dict, Any, List

from ziwei.new_workflow.interfaces import INatalAnalyzer
from ziwei.new_workflow.models.dto import (
    PlateData,
    NatalResult,
    PalaceInfo,
    RiskLevel,
)


class NatalAnalyzer(INatalAnalyzer):
    """本命分析器"""
    
    def analyze(self) -> NatalResult:
        """
        本命分析
        
        Returns:
            NatalResult: 本命分析结果
        """
        # 获取命宫
        ming = self.plate_data.palaces.get('命宫')
        
        if not ming:
            return NatalResult(
                summary="命宫信息缺失",
                risk_level=RiskLevel.HIGH,
                details={"error": "命宫数据不存在"},
                recommendations=["请检查命盘数据完整性"],
            )
        
        # 分析逻辑
        summary = self._generate_summary(ming)
        risk = self._assess_risk(ming)
        recommendations = self._generate_recommendations(ming)
        
        # 获取其他宫位
        career = self.get_career_analysis()
        wealth = self.get_wealth_analysis()
        marriage = self.get_marriage_analysis()
        
        # 分析四化
        sihua = self._analyze_sihua()
        
        return NatalResult(
            summary=summary,
            risk_level=risk,
            details={
                "命宫": ming,
                "事业宫": career,
                "财帛宫": wealth,
                "夫妻宫": marriage,
            },
            recommendations=recommendations,
            ming_gong=ming,
            career_palace=career,
            wealth_palace=wealth,
            marriage_palace=marriage,
            sihua=sihua,
        )
    
    def validate(self) -> bool:
        """验证数据完整性"""
        return '命宫' in self.plate_data.palaces
    
    def get_career_analysis(self) -> PalaceInfo:
        """事业宫分析"""
        return self.plate_data.palaces.get('官禄宫', PalaceInfo(name='官禄宫', dizhi=''))
    
    def get_wealth_analysis(self) -> PalaceInfo:
        """财帛宫分析"""
        return self.plate_data.palaces.get('财帛宫', PalaceInfo(name='财帛宫', dizhi=''))
    
    def get_marriage_analysis(self) -> PalaceInfo:
        """夫妻宫分析"""
        return self.plate_data.palaces.get('夫妻宫', PalaceInfo(name='夫妻宫', dizhi=''))
    
    def _generate_summary(self, ming: PalaceInfo) -> str:
        """生成分析摘要"""
        if not ming.main_stars:
            return f"命宫在{ming.dizhi}，无主星"
        
        stars_text = "、".join(ming.main_stars)
        summary = f"命宫在{ming.dizhi}，主星：{stars_text}"
        
        if ming.brightness:
            summary += f"，亮度{ming.brightness}"
        
        if ming.sha_stars:
            sha_text = "、".join(ming.sha_stars)
            summary += f"，遇{sha_text}"
        
        return summary
    
    def _assess_risk(self, ming: PalaceInfo) -> RiskLevel:
        """评估风险等级"""
        if ming.sha_stars and len(ming.sha_stars) > 1:
            return RiskLevel.HIGH
        elif ming.sha_stars or ming.brightness in ['陷', '落陷']:
            return RiskLevel.MEDIUM
        return RiskLevel.LOW
    
    def _generate_recommendations(self, ming: PalaceInfo) -> List[str]:
        """生成建议"""
        recommendations = []
        
        if ming.sha_stars:
            recommendations.append(f"命宫有{ming.sha_stars}，需注意化解")
        
        if ming.brightness in ['陷', '落陷']:
            recommendations.append("命宫亮度较弱，宜保守行事")
        
        if not recommendations:
            recommendations.append("命宫格局良好，可积极进取")
        
        return recommendations
    
    def _analyze_sihua(self) -> Dict[str, str]:
        """分析四化分布"""
        # 根据年干计算四化
        tiangan = self.plate_data.ganzhi_year[0] if self.plate_data.ganzhi_year else ''
        
        # 四化表
        sihua_map = {
            '甲': {'禄': '廉贞', '权': '破军', '科': '武曲', '忌': '太阳'},
            '乙': {'禄': '天机', '权': '天梁', '科': '紫微', '忌': '太阴'},
            '丙': {'禄': '天同', '权': '天机', '科': '文昌', '忌': '廉贞'},
            '丁': {'禄': '太阴', '权': '天同', '科': '天机', '忌': '巨门'},
            '戊': {'禄': '贪狼', '权': '太阴', '科': '右弼', '忌': '天机'},
            '己': {'禄': '武曲', '权': '贪狼', '科': '天梁', '忌': '文曲'},
            '庚': {'禄': '太阳', '权': '武曲', '科': '太阴', '忌': '天同'},
            '辛': {'禄': '巨门', '权': '太阳', '科': '文曲', '忌': '文昌'},
            '壬': {'禄': '天梁', '权': '紫微', '科': '左辅', '忌': '武曲'},
            '癸': {'禄': '破军', '权': '巨门', '科': '太阴', '忌': '贪狼'},
        }
        
        return sihua_map.get(tiangan, {})
