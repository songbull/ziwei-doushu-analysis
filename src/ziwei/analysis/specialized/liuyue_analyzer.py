"""
LiuyueAnalyzer - 流月分析器

分析流月运势和流月与命盘的互动
原著依据：紫微斗数精成流月章节
"""

from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass


@dataclass
class LiuyueAnalysis:
    """流月分析结果"""
    month: int              # 农历月份
    month_name: str         # 月份名称
    palace_dizhi: str       # 流月宫位
    main_stars: List[str]   # 主星
    flow_stars: List[str]  # 流月星
    analysis: str           # 分析文本


class LiuyueAnalyzer:
    """
    流月分析器
    
    结合斗君计算和命盘，分析每月运势
    """
    
    # 月份名称
    MONTH_NAMES = ["正月", "二月", "三月", "四月", "五月", "六月",
                   "七月", "八月", "九月", "十月", "十一月", "腊月"]
    
    # 流月星
    LIUYUE_STARS = {
        "正月": "岁建",
        "二月": "晦气",
        "三月": "天空",
        "四月": "丧门",
        "五月": "白虎",
        "六月": "龙德",
        "七月": "岁破",
        "八月": "大耗",
        "九月": "小耗",
        "十月": "将军",
        "十一月": "月德",
        "腊月": "劫煞"
    }
    
    def __init__(self, natal_plate: Dict, doujun_dizhi: str):
        """
        初始化流月分析器
        
        Args:
            natal_plate: 本命盘
            doujun_dizhi: 斗君宫位（正月所在）
        """
        self.natal_plate = natal_plate
        self.doujun_dizhi = doujun_dizhi
    
    def calculate_liuyue_palace(self, month: int) -> str:
        """
        计算某月的流月宫位
        
        从斗君宫起正月，顺行十二宫
        
        Args:
            month: 月份（1-12）
            
        Returns:
            宫位地支
        """
        from ziwei.core.doujun_calculator import DoujunCalculator
        
        calc = DoujunCalculator()
        liuyue_list = calc.calculate_liuyue_distribution(self.doujun_dizhi)
        
        for ly in liuyue_list:
            if ly.month == month:
                return ly.palace_dizhi
        
        return self.doujun_dizhi
    
    def analyze_liuyue(self, month: int) -> LiuyueAnalysis:
        """
        分析某流月
        
        Args:
            month: 月份（1-12）
            
        Returns:
            流月分析结果
        """
        palace_dizhi = self.calculate_liuyue_palace(month)
        
        # 获取该宫位本命盘数据
        palace_data = self.natal_plate.get("palaces", {}).get(palace_dizhi, {})
        main_stars = [s.get("name", "") for s in palace_data.get("main_stars", [])]
        
        # 流月星
        month_name = self.MONTH_NAMES[month - 1]
        flow_star = self.LIUYUE_STARS.get(month_name, "")
        
        # 简单分析
        analysis = self._generate_analysis(month_name, palace_dizhi, main_stars, flow_star)
        
        return LiuyueAnalysis(
            month=month,
            month_name=month_name,
            palace_dizhi=palace_dizhi,
            main_stars=main_stars,
            flow_stars=[flow_star] if flow_star else [],
            analysis=analysis
        )
    
    def _generate_analysis(self, month_name: str, palace: str, 
                          main_stars: List[str], flow_star: str) -> str:
        """生成流月分析文本"""
        parts = [f"{month_name}在{palace}宫"]
        
        if main_stars:
            parts.append(f"遇本命主星：{', '.join(main_stars)}")
        
        if flow_star:
            parts.append(f"流月星：{flow_star}")
            
            # 简单的流月星影响
            if flow_star in ["白虎", "丧门", "岁破"]:
                parts.append("本月宜静不宜动")
            elif flow_star in ["龙德", "月德", "岁建"]:
                parts.append("本月运势较好")
        
        return "；".join(parts)
    
    def analyze_year_liuyue(self) -> List[LiuyueAnalysis]:
        """
        分析全年流月
        
        Returns:
            12个月的流月分析
        """
        return [self.analyze_liuyue(m) for m in range(1, 13)]


if __name__ == "__main__":
    sample_plate = {"palaces": {"子": {"main_stars": [{"name": "紫微"}]}}}
    
    analyzer = LiuyueAnalyzer(sample_plate, "子")
    result = analyzer.analyze_liuyue(1)
    print(f"{result.month_name}: {result.analysis}")
