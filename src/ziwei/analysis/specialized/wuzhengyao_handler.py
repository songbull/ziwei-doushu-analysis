"""
WuzhengyaoHandler - 命无正曜处理器

处理命宫无主星(十四正星都不在)的情况

原著依据: 《紫微斗数精成》第696-700行
处理规则:
1. 借对宫(迁移宫)所有主星
2. 庙旺失陷以原宫(命宫)地支为准
3. 吉凶打5折(约50%影响)
4. 参看迁移宫、身宫、父母宫

特性:
- 空虚不实性或迟疑不决性
- 喜怒哀乐受外界影响
- 六亲缘薄，宜外乡发展
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass


@dataclass
class WuzhengyaoResult:
    """命无正曜处理结果"""
    is_empty_ming: bool           # 是否命无正曜
    borrowed_stars: List[str]    # 借入的主星
    from_palace: str             # 借星来源宫位
    brightness_adjustment: str   # 亮度调整说明
    effect_discount: float        # 吉凶折扣(0.5=50%)
    analysis_notes: List[str]    # 分析备注


class WuzhengyaoHandler:
    """
    命无正曜处理器
    
    处理命宫无主星的情况，按照原著规则借对宫星曜
    """
    
    # 十四主星列表
    FOURTEEN_MAIN_STARS = [
        "紫微", "天机", "太阳", "武曲", "天同", "廉贞", "天府",
        "太阴", "贪狼", "巨门", "天相", "天梁", "七杀", "破军"
    ]
    
    # 对宫映射
    OPPOSITE_PALACE = {
        "子宫": "午宫", "午宫": "子宫",
        "丑宫": "未宫", "未宫": "丑宫",
        "寅宫": "申宫", "申宫": "寅宫",
        "卯宫": "酉宫", "酉宫": "卯宫",
        "辰宫": "戌宫", "戌宫": "辰宫",
        "巳宫": "亥宫", "亥宫": "巳宫",
        "命宫": "迁移宫", "迁移宫": "命宫",
        "兄弟宫": "奴仆宫", "奴仆宫": "兄弟宫",
        "夫妻宫": "官禄宫", "官禄宫": "夫妻宫",
        "子女宫": "田宅宫", "田宅宫": "子女宫",
        "财帛宫": "福德宫", "福德宫": "财帛宫",
        "疾厄宫": "父母宫", "父母宫": "疾厄宫",
    }
    
    def __init__(self):
        self.discount_rate = 0.5  # 吉凶打5折
    
    def check_wuzhengyao(self, ming_palace: Dict[str, Any]) -> bool:
        """
        检查是否命无正曜
        
        Args:
            ming_palace: 命宫信息
            
        Returns:
            True 表示命无正曜，False 表示有主星
        """
        stars = ming_palace.get("stars", [])
        
        # 检查是否有十四主星
        for star in stars:
            if star in self.FOURTEEN_MAIN_STARS:
                return False
        
        return True
    
    def handle_wuzheng_ming(
        self, 
        ming_palace: Dict[str, Any],
        all_palaces: Dict[str, Dict[str, Any]]
    ) -> WuzhengyaoResult:
        """
        处理命无正曜情况
        
        Args:
            ming_palace: 命宫信息
            all_palaces: 所有宫位信息
            
        Returns:
            WuzhengyaoResult 处理结果
        """
        # 检查是否真的命无正曜
        if not self.check_wuzhengyao(ming_palace):
            return WuzhengyaoResult(
                is_empty_ming=False,
                borrowed_stars=[],
                from_palace="",
                brightness_adjustment="命宫有主星，无需借星",
                effect_discount=1.0,
                analysis_notes=["命宫有主星，正常分析"]
            )
        
        # 获取命宫地支
        ming_dizhi = ming_palace.get("dizhi", "")
        ming_name = ming_palace.get("name", "命宫")
        
        # 找到对宫(迁移宫)
        opposite_name = self.OPPOSITE_PALACE.get(ming_name, "迁移宫")
        opposite_palace = all_palaces.get(opposite_name, {})
        
        # 借对宫主星
        opposite_stars = opposite_palace.get("stars", [])
        borrowed_stars = [
            star for star in opposite_stars 
            if star in self.FOURTEEN_MAIN_STARS
        ]
        
        # 准备分析备注
        notes = [
            f"命宫({ming_dizhi})无主星，借对宫{opposite_name}星曜",
            f"借入主星: {', '.join(borrowed_stars) if borrowed_stars else '无'}"
        ]
        
        if borrowed_stars:
            notes.append(f"庙旺以命宫({ming_dizhi})地支为准，非以{opposite_name}为准")
            notes.append(f"吉凶影响力打{int(self.discount_rate * 100)}%折扣")
            notes.append("特性: 空虚不实、迟疑不决、喜怒哀乐受外界影响")
            notes.append("建议: 六亲缘薄，宜外乡发展")
        else:
            notes.append("对宫也无主星，需参看身宫和父母宫")
        
        return WuzhengyaoResult(
            is_empty_ming=True,
            borrowed_stars=borrowed_stars,
            from_palace=opposite_name,
            brightness_adjustment=f"以命宫({ming_dizhi})地支为准",
            effect_discount=self.discount_rate,
            analysis_notes=notes
        )
    
    def apply_brightness_discount(
        self, 
        original_brightness: str, 
        discount: float = 0.5
    ) -> str:
        """
        应用亮度折扣
        
        命无正曜时，吉凶影响打折扣
        庙旺->利益/平和，陷地->更陷
        
        Args:
            original_brightness: 原始亮度
            discount: 折扣率
            
        Returns:
            调整后的亮度描述
        """
        brightness_levels = ["庙", "旺", "得地", "利益", "平和", "不得地", "陷"]
        
        if original_brightness not in brightness_levels:
            return original_brightness
        
        original_index = brightness_levels.index(original_brightness)
        
        # 计算调整后的索引
        # 庙旺的往下降，陷的往更陷降
        if original_index <= 2:  # 庙、旺、得地
            new_index = min(len(brightness_levels) - 1, original_index + 2)
        elif original_index >= 5:  # 不得地、陷
            new_index = len(brightness_levels) - 1  # 保持最陷
        else:
            new_index = min(len(brightness_levels) - 1, original_index + 1)
        
        return brightness_levels[new_index]
    
    def get_reference_palaces(
        self, 
        ming_palace: Dict[str, Any],
        all_palaces: Dict[str, Dict[str, Any]]
    ) -> List[str]:
        """
        获取需要参考的其他宫位
        
        命无正曜时，需参看:
        1. 迁移宫(对宫) - 已借星
        2. 身宫
        3. 父母宫
        
        Args:
            ming_palace: 命宫信息
            all_palaces: 所有宫位信息
            
        Returns:
            参考宫位名称列表
        """
        references = []
        
        # 迁移宫(已借星)
        ming_name = ming_palace.get("name", "命宫")
        opposite = self.OPPOSITE_PALACE.get(ming_name)
        if opposite and opposite in all_palaces:
            references.append(opposite)
        
        # 身宫
        for palace_name, palace_info in all_palaces.items():
            if palace_info.get("is_shen_gong", False):
                references.append(palace_name)
                break
        
        # 父母宫
        if "父母宫" in all_palaces:
            references.append("父母宫")
        
        return references
    
    def analyze_empty_ming_character(self) -> Dict[str, str]:
        """
        分析命无正曜的性格特征
        
        Returns:
            性格特征分析
        """
        return {
            "基本特质": "空虚不实，迟疑不决",
            "情绪特点": "喜怒哀乐易受外界影响",
            "人际关系": "六亲缘薄，与亲人关系较淡",
            "发展方向": "宜外乡发展，离乡背井反吉",
            "决策风格": "优柔寡断，缺乏主见",
            "适应环境": "随波逐流，顺应时势",
            "优点": "谦虚随和，不争不抢，适应力强",
            "缺点": "缺乏自信，容易受人影响，决策困难"
        }


# 便捷函数
def check_and_handle_wuzhengyao(
    ming_palace: Dict[str, Any],
    all_palaces: Dict[str, Dict[str, Any]]
) -> WuzhengyaoResult:
    """
    便捷函数：检查并处理命无正曜
    
    Args:
        ming_palace: 命宫信息
        all_palaces: 所有宫位信息
        
    Returns:
        处理结果
    """
    handler = WuzhengyaoHandler()
    return handler.handle_wuzheng_ming(ming_palace, all_palaces)


__all__ = [
    'WuzhengyaoHandler',
    'WuzhengyaoResult',
    'check_and_handle_wuzhengyao'
]
