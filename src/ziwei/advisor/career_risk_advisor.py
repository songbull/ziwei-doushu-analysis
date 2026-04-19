"""
CareerRiskAdvisor - 行业避险建议

根据命盘提供行业选择和避险建议
原著依据：《紫微斗数精成》解灾12法

核心原则：
- 根据命宫主星选择适合行业
- 避免与凶星相关的行业
- 选择能够化解命盘缺陷的行业
"""

from typing import Dict, List, Any
from dataclasses import dataclass


@dataclass
class CareerRiskResult:
    """行业避险建议结果"""
    suitable_industries: List[str]       # 适合的行业
    avoid_industries: List[str]          # 避免的行业
    career_strategy: str                 # 事业策略
    job_selection_criteria: List[str]      # 择业标准
    development_advice: str              # 发展建议
    risk_industries: List[str]           # 高风险行业警示


class CareerRiskAdvisor:
    """
    行业避险建议器
    
    提供行业选择和发展建议
    """
    
    # 主星与适合行业映射
    STAR_INDUSTRY_MAP = {
        "紫微": ["管理", "行政", "公务员", "大企业"],
        "天府": ["金融", "地产", "收藏", "仓储"],
        "天相": ["服务", "秘书", "协调", "中介"],
        "天梁": ["教育", "医疗", "宗教", "慈善"],
        "七杀": ["军警", "外科", "技术", "工程"],
        "破军": ["创新", "艺术", "破坏", "改革"],
        "贪狼": ["演艺", "公关", "销售", "餐饮"],
        "廉贞": ["电子", "精密", "次桃花行业"],
        "巨门": ["律师", "教师", "咨询", "传播"],
        "太阳": ["能源", "政治", "男性行业"],
        "太阴": ["女性行业", "美容", "地产", "理财"],
        "天同": ["服务", "儿童", "休闲", "福业"]
    }
    
    # 凶星相关风险行业
    EVIL_STAR_RISKS = {
        "擎羊": ["外科", "军警", "危险作业"],
        "陀罗": ["拖延", "反复修改的工作"],
        "火星": ["易燃", "高温", "化工"],
        "铃星": ["夜间工作", "高风险投机"],
        "地空": ["投机", "虚业", "不踏实的工作"],
        "地劫": ["借贷", "担保", "高风险金融"],
        "天刑": ["法律边缘", "灰色地带"]
    }
    
    def __init__(self):
        pass
    
    def analyze_career_risk(
        self,
        natal_plate: Dict[str, Any]
    ) -> CareerRiskResult:
        """
        分析行业风险
        
        Args:
            natal_plate: 本命盘
            
        Returns:
            CareerRiskResult 行业建议
        """
        # 命宫分析
        ming_palace = natal_plate.get("命宫", {})
        ming_stars = ming_palace.get("星曜", [])
        ming_sha = ming_palace.get("煞星", [])
        
        # 官禄宫分析
        guanlu_palace = natal_plate.get("官禄宫", {})
        guanlu_stars = guanlu_palace.get("星曜", [])
        
        # 适合行业
        suitable = self._suitable_industries(ming_stars, guanlu_stars)
        
        # 避免行业
        avoid = self._avoid_industries(ming_sha, ming_stars)
        
        # 事业策略
        strategy = self._career_strategy(ming_stars, ming_sha)
        
        # 择业标准
        criteria = self._job_criteria(ming_stars)
        
        # 发展建议
        development = self._development_advice(ming_stars, guanlu_stars)
        
        # 高风险行业警示
        risks = self._risk_industries(ming_sha)
        
        return CareerRiskResult(
            suitable_industries=suitable,
            avoid_industries=avoid,
            career_strategy=strategy,
            job_selection_criteria=criteria,
            development_advice=development,
            risk_industries=risks
        )
    
    def _suitable_industries(
        self,
        ming_stars: List[str],
        guanlu_stars: List[str]
    ) -> List[str]:
        """适合的行业"""
        industries = []
        
        # 根据命宫主星
        for star in ming_stars:
            if star in self.STAR_INDUSTRY_MAP:
                for industry in self.STAR_INDUSTRY_MAP[star]:
                    if industry not in industries:
                        industries.append(industry)
        
        # 根据官禄宫
        for star in guanlu_stars:
            if star in self.STAR_INDUSTRY_MAP:
                for industry in self.STAR_INDUSTRY_MAP[star]:
                    if industry not in industries:
                        industries.append(industry)
        
        return industries[:8] if industries else ["根据兴趣选择，稳健发展为上"]
    
    def _avoid_industries(
        self,
        sha_stars: List[str],
        ming_stars: List[str]
    ) -> List[str]:
        """避免的行业"""
        avoid = []
        
        # 根据煞星
        for star in sha_stars:
            if star in self.EVIL_STAR_RISKS:
                for risk in self.EVIL_STAR_RISKS[star]:
                    if risk not in avoid:
                        avoid.append(risk)
        
        # 根据命宫凶星
        evil_stars = ["七杀", "破军", "廉贞", "巨门"]
        for star in ming_stars:
            if star in evil_stars:
                if star == "七杀":
                    avoid.append("过于安稳的工作")
                elif star == "破军":
                    avoid.append("守成型工作")
                elif star == "廉贞":
                    avoid.append("与次桃花相关的行业")
                elif star == "巨门":
                    avoid.append("需要沉默寡言的工作")
        
        return avoid if avoid else ["无特别忌讳，正常择业即可"]
    
    def _career_strategy(self, ming_stars: List[str], sha: List[str]) -> str:
        """事业策略"""
        if "紫微" in ming_stars or "天府" in ming_stars:
            return "稳扎稳打，步步高升，适合大企业或体制内发展"
        elif "七杀" in ming_stars or "破军" in ming_stars:
            return "开创为主，变动中求发展，适合创业或技术路线"
        elif "太阳" in ming_stars or "太阴" in ming_stars:
            return "发挥光芒，服务大众，适合公共事业或大众服务"
        elif len(sha) >= 2:
            return "谨慎选择，以稳为主，避免高风险行业"
        else:
            return "根据兴趣选择，专注深耕，必有成就"
    
    def _job_criteria(self, ming_stars: List[str]) -> List[str]:
        """择业标准"""
        criteria = [
            "选择正规公司，合法经营",
            "工作内容符合自身能力",
            "发展前景良好"
        ]
        
        if "天梁" in ming_stars:
            criteria.append("有利于社会、有益他人的工作")
        
        if "天同" in ming_stars:
            criteria.append("工作环境和谐，压力适中")
        
        if "武曲" in ming_stars:
            criteria.append("薪资待遇良好")
        
        return criteria
    
    def _development_advice(
        self,
        ming_stars: List[str],
        guanlu_stars: List[str]
    ) -> str:
        """发展建议"""
        if "紫微" in ming_stars or "紫微" in guanlu_stars:
            return "宜向管理层发展，培养领导力"
        elif "天府" in ming_stars or "天府" in guanlu_stars:
            return "宜积累财富，稳健投资，财富增值"
        elif "文昌" in ming_stars or "文曲" in ming_stars:
            return "宜提升专业技能，走专家路线"
        elif "左辅" in ming_stars or "右弼" in ming_stars:
            return "宜团队合作，发挥辅助协调作用"
        else:
            return "脚踏实地，积累经验，等待机会"
    
    def _risk_industries(self, sha: List[str]) -> List[str]:
        """高风险行业警示"""
        risks = []
        
        for star in sha:
            if star in self.EVIL_STAR_RISKS:
                for risk in self.EVIL_STAR_RISKS[star]:
                    if risk not in risks:
                        risks.append(risk)
        
        return risks if risks else ["当前无特别高风险行业警示"]


# 便捷函数
def get_career_advice(natal_plate: Dict[str, Any]) -> CareerRiskResult:
    """
    便捷函数：获取行业建议
    
    Args:
        natal_plate: 本命盘
        
    Returns:
        行业避险建议
    """
    advisor = CareerRiskAdvisor()
    return advisor.analyze_career_risk(natal_plate)


__all__ = [
    'CareerRiskAdvisor',
    'CareerRiskResult',
    'get_career_advice'
]
