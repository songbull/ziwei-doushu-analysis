"""
NameWuxingAdvisor - 姓名五行建议

根据命盘五行局提供姓名五行配合建议
原著依据：《紫微斗数精成》第十六章方法6（第7156行）

核心原则：
- 名字五行应配合命宫五行局
- 补足命局所缺五行
- 避免五行相克
"""

from typing import Dict, List, Any, Tuple
from dataclasses import dataclass


@dataclass
class NameWuxingResult:
    """姓名五行建议结果"""
    ming_ju_wuxing: str              # 命宫五行
    shengke_relations: Dict[str, str]  # 生克关系
    recommended_chars: List[str]     # 推荐用字
    avoid_chars: List[str]           # 避免用字
    name_structure: str              # 姓名结构建议
    examples: List[str]              # 示例名字
    explanation: str               # 解释说明


class NameWuxingAdvisor:
    """
    姓名五行建议器
    
    根据命宫五行局提供姓名建议
    """
    
    # 五行相生：木->火->土->金->水->木
    SHENG_CYCLE = {
        "木": "火",
        "火": "土",
        "土": "金",
        "金": "水",
        "水": "木"
    }
    
    # 五行相克：木克土，土克水，水克火，火克金，金克木
    KE_CYCLE = {
        "木": "土",
        "土": "水",
        "水": "火",
        "火": "金",
        "金": "木"
    }
    
    # 五行对应常用字（示例）
    WUXING_CHARS = {
        "木": ["林", "森", "松", "柏", "柳", "梅", "竹", "桂", "芳", "芬", "英", "华", "荣", "茂", "栋", "梁", "梓", "楠"],
        "火": ["炎", "焱", "辉", "煌", "照", "耀", "明", "亮", "昌", "盛", "旺", "焕", "炳", "灿", "光", "晶", "晴", "暖"],
        "土": ["坤", "垚", "城", "垣", "培", "基", "均", "圣", "坚", "垒", "堂", "境", "墨", "壁", "壤", "域", "地", "山"],
        "金": ["鑫", "铭", "钧", "铮", "银", "锋", "锐", "钢", "铁", "铜", "锡", "钰", "铃", "钟", "鼎", "剑", "刚", "强"],
        "水": ["淼", "洋", "海", "江", "河", "湖", "波", "涛", "浪", "潮", "清", "澄", "深", "渊", "润", "泽", "沐", "浩"]
    }
    
    # 天干对应五行
    TIANGAN_WUXING = {
        "甲": "木", "乙": "木",
        "丙": "火", "丁": "火",
        "戊": "土", "己": "土",
        "庚": "金", "辛": "金",
        "壬": "水", "癸": "水"
    }
    
    def __init__(self):
        pass
    
    def analyze_name_wuxing(
        self,
        ming_ju: str,
        year_gan: str = ""
    ) -> NameWuxingResult:
        """
        分析姓名五行建议
        
        Args:
            ming_ju: 命宫五行局（如：水二局、木三局等）
            year_gan: 年干（可选）
            
        Returns:
            NameWuxingResult 姓名建议
        """
        # 提取五行
        ming_wuxing = self._extract_wuxing(ming_ju)
        
        # 计算生克关系
        shengke = self._calculate_shengke(ming_wuxing)
        
        # 推荐用字
        recommended = self._recommend_chars(ming_wuxing, shengke)
        
        # 避免用字
        avoid = self._avoid_chars(ming_wuxing)
        
        # 姓名结构
        structure = self._name_structure(ming_wuxing)
        
        # 示例
        examples = self._generate_examples(ming_wuxing, recommended)
        
        # 解释
        explanation = self._generate_explanation(ming_wuxing, shengke)
        
        return NameWuxingResult(
            ming_ju_wuxing=ming_wuxing,
            shengke_relations=shengke,
            recommended_chars=recommended,
            avoid_chars=avoid,
            name_structure=structure,
            examples=examples,
            explanation=explanation
        )
    
    def _extract_wuxing(self, ming_ju: str) -> str:
        """从命宫局提取五行"""
        wuxing_map = {
            "水": "水", "木": "木", "火": "火",
            "土": "土", "金": "金"
        }
        
        for char, wuxing in wuxing_map.items():
            if char in ming_ju:
                return wuxing
        
        return "水"  # 默认
    
    def _calculate_shengke(self, wuxing: str) -> Dict[str, str]:
        """计算生克关系"""
        sheng_from = None
        for k, v in self.SHENG_CYCLE.items():
            if v == wuxing:
                sheng_from = k
                break
        
        sheng_to = self.SHENG_CYCLE.get(wuxing)
        ke_from = None
        for k, v in self.KE_CYCLE.items():
            if v == wuxing:
                ke_from = k
                break
        
        ke_to = self.KE_CYCLE.get(wuxing)
        
        return {
            "sheng_wo": sheng_from or "无",      # 生我者
            "wo_sheng": sheng_to or "无",        # 我生者
            "ke_wo": ke_from or "无",            # 克我者
            "wo_ke": ke_to or "无"               # 我克者
        }
    
    def _recommend_chars(
        self,
        ming_wuxing: str,
        shengke: Dict[str, str]
    ) -> List[str]:
        """推荐用字"""
        chars = []
        
        # 首选：生我的五行（印星）- 补充能量
        sheng_wo = shengke.get("sheng_wo")
        if sheng_wo and sheng_wo in self.WUXING_CHARS:
            chars.extend(self.WUXING_CHARS[sheng_wo][:8])
        
        # 次选：同我五行（比劫）- 增强力量
        if ming_wuxing in self.WUXING_CHARS:
            chars.extend(self.WUXING_CHARS[ming_wuxing][:6])
        
        # 第三选：我生的五行（食伤）- 泄秀
        wo_sheng = shengke.get("wo_sheng")
        if wo_sheng and wo_sheng in self.WUXING_CHARS:
            chars.extend(self.WUXING_CHARS[wo_sheng][:4])
        
        return chars[:15]
    
    def _avoid_chars(self, ming_wuxing: str) -> List[str]:
        """避免用字"""
        chars = []
        
        # 避免克我的五行
        ke_wo = None
        for k, v in self.KE_CYCLE.items():
            if v == ming_wuxing:
                ke_wo = k
                break
        
        if ke_wo and ke_wo in self.WUXING_CHARS:
            chars.extend(self.WUXING_CHARS[ke_wo][:10])
        
        return chars
    
    def _name_structure(self, wuxing: str) -> str:
        """姓名结构建议"""
        structures = {
            "木": "宜用双木、水木、火木组合，增强生发之气",
            "火": "宜用火土、木火组合，保持光明炽烈",
            "土": "宜用土金、火土组合，厚实稳重",
            "金": "宜用金水、土金组合，刚柔相济",
            "水": "宜用水木、金水组合，流畅通达"
        }
        
        return structures.get(wuxing, "五行平衡，生克有序为佳")
    
    def _generate_examples(
        self,
        wuxing: str,
        chars: List[str]
    ) -> List[str]:
        """生成示例名字"""
        if len(chars) >= 2:
            return [
                f"{chars[0]}{chars[1]}",
                f"{chars[2] if len(chars) > 2 else chars[0]}{chars[3] if len(chars) > 3 else chars[1]}",
                f"{chars[4] if len(chars) > 4 else chars[0]}子",
                f"{chars[5] if len(chars) > 5 else chars[1]}文"
            ]
        return ["请咨询专业命名师"]
    
    def _generate_explanation(
        self,
        wuxing: str,
        shengke: Dict[str, str]
    ) -> str:
        """生成解释说明"""
        explanations = {
            "木": "木主生发，宜用相生之水或同气之木，忌金克",
            "火": "火主光明，宜用相生之木或同气之火，忌水克",
            "土": "土主厚重，宜用相生之火或同气之土，忌木克",
            "金": "金主刚坚，宜用相生之土或同气之金，忌火克",
            "水": "水主流动，宜用相生之金或同气之水，忌土克"
        }
        
        base = explanations.get(wuxing, "")
        
        sheng_wo = shengke.get("sheng_wo")
        wo_sheng = shengke.get("wo_sheng")
        
        return f"{base} 建议用{sheng_wo}字相生，或用{wo_sheng}字泄秀。"


# 便捷函数
def get_name_advice(ming_ju: str, year_gan: str = "") -> NameWuxingResult:
    """
    便捷函数：获取姓名建议
    
    Args:
        ming_ju: 命宫五行局
        year_gan: 年干
        
    Returns:
        姓名五行建议
    """
    advisor = NameWuxingAdvisor()
    return advisor.analyze_name_wuxing(ming_ju, year_gan)


__all__ = [
    'NameWuxingAdvisor',
    'NameWuxingResult',
    'get_name_advice'
]
