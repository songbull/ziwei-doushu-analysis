"""
CareerAdvisor - 职业建议器

根据命盘星曜配置提供职业方向建议
原著依据：紫微斗数精成职业宫位分析
"""

from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass


@dataclass
class CareerSuggestion:
    """职业建议"""
    career_type: str
    description: str
    suitable_stars: List[str]
    confidence: float  # 0-1


class CareerAdvisor:
    """
    职业建议器
    
    根据命盘中官禄宫、财帛宫及命宫星曜配置
    提供适合的职业方向建议
    """
    
    # 职业类型与适合星曜的映射
    CAREER_MAPPINGS = {
        "管理领导类": {
            "stars": ["紫微", "天府", "天相", "左辅", "右弼", "天魁", "天钺"],
            "description": "适合担任管理职位，具有领导才能和统筹能力",
            "examples": ["企业高管", "政府官员", "项目经理", "团队领导"]
        },
        "财务金融类": {
            "stars": ["武曲", "天府", "太阴", "禄存"],
            "description": "善于理财和管理资金，对数字敏感",
            "examples": ["会计师", "金融分析师", "投资银行", "财务经理", "税务顾问"]
        },
        "技术研发类": {
            "stars": ["天机", "天梁", "文昌", "文曲"],
            "description": "思维缜密，善于研究和创新",
            "examples": ["软件工程师", "数据科学家", "研究员", "技术顾问", "系统架构师"]
        },
        "艺术创意类": {
            "stars": ["贪狼", "太阴", "文昌", "文曲", "红鸾", "天喜"],
            "description": "具有艺术天赋和创意能力",
            "examples": ["设计师", "艺术家", "音乐家", "演员", "作家", "摄影师"]
        },
        "销售营销类": {
            "stars": ["贪狼", "廉贞", "太阳", "巨门", "天马"],
            "description": "善于沟通，具有说服力",
            "examples": ["销售经理", "市场营销", "公关专员", "商务拓展", "品牌经理"]
        },
        "法律政治类": {
            "stars": ["廉贞", "天相", "巨门", "太阳"],
            "description": "公正严明，善于辩论和分析",
            "examples": ["律师", "法官", "公务员", "政治顾问", "政策研究员"]
        },
        "医疗健康类": {
            "stars": ["天梁", "天机", "天同", "太阳"],
            "description": "有救死扶伤的情怀和医术天赋",
            "examples": ["医生", "护士", "药剂师", "心理咨询师", "健康管理师"]
        },
        "教育学术类": {
            "stars": ["太阳", "天梁", "文昌", "文曲", "天魁", "天钺"],
            "description": "善于传授知识，具有教育情怀",
            "examples": ["教师", "教授", "培训师", "教育顾问", "学术研究员"]
        },
        "军警安保类": {
            "stars": ["七杀", "破军", "擎羊", "火星", "铃星"],
            "description": "勇敢果断，执行力强",
            "examples": ["军人", "警察", "保安", "消防员", "运动员", "教练"]
        },
        "服务咨询类": {
            "stars": ["天同", "天相", "太阴", "禄存"],
            "description": "善于服务他人，有耐心",
            "examples": ["客服经理", "人力资源", "行政助理", "咨询顾问", "社工"]
        },
        "自由职业类": {
            "stars": ["贪狼", "破军", "七杀", "天马", "地空", "地劫"],
            "description": "不喜欢受约束，适合独立工作",
            "examples": ["创业者", "自由撰稿人", "独立顾问", "自由艺术家", "网红主播"]
        }
    }
    
    # 宫位权重
    PALACE_WEIGHTS = {
        "官禄": 0.4,  # 事业宫最重要
        "财帛": 0.3,  # 财帛宫次之
        "命宫": 0.2,  # 命宫基础
        "迁移": 0.1   # 迁移宫辅助
    }
    
    def __init__(self, natal_plate: Dict):
        """
        初始化职业建议器
        
        Args:
            natal_plate: 本命盘数据
        """
        self.natal_plate = natal_plate
        self.palaces = natal_plate.get("palaces", {})
    
    def analyze_career(self) -> List[CareerSuggestion]:
        """
        分析适合的职业方向
        
        Returns:
            职业建议列表（按置信度排序）
        """
        # 统计各职业类型的匹配分数
        scores = {}
        
        for career_type, mapping in self.CAREER_MAPPINGS.items():
            score = self._calculate_career_score(mapping["stars"])
            if score > 0:
                scores[career_type] = {
                    "score": score,
                    "details": mapping
                }
        
        # 按分数排序，生成建议
        sorted_careers = sorted(scores.items(), key=lambda x: x[1]["score"], reverse=True)
        
        suggestions = []
        for career_type, data in sorted_careers[:5]:  # 前5个建议
            matching_stars = self._get_matching_stars(data["details"]["stars"])
            confidence = min(data["score"] / 10, 1.0)  # 归一化到0-1
            
            suggestions.append(CareerSuggestion(
                career_type=career_type,
                description=data["details"]["description"],
                suitable_stars=matching_stars,
                confidence=round(confidence, 2)
            ))
        
        return suggestions
    
    def _calculate_career_score(self, target_stars: List[str]) -> float:
        """计算职业匹配分数"""
        score = 0.0
        
        # 根据权重检查各宫位
        for palace_name, weight in self.PALACE_WEIGHTS.items():
            palace_data = self.palaces.get(palace_name, {})
            stars = palace_data.get("stars", [])
            
            for star in stars:
                star_name = star.get("name", "")
                brightness = star.get("brightness", "平")
                
                if star_name in target_stars:
                    # 根据亮度给分
                    brightness_bonus = {
                        "庙": 2.0, "旺": 1.5, "得地": 1.2,
                        "利": 1.0, "平": 0.8, "不": 0.5, "陷": 0.3
                    }.get(brightness, 1.0)
                    
                    score += weight * brightness_bonus
        
        return score
    
    def _get_matching_stars(self, target_stars: List[str]) -> List[str]:
        """获取命盘中匹配的星曜"""
        matched = []
        
        for palace_name in ["官禄", "财帛", "命宫", "迁移"]:
            palace_data = self.palaces.get(palace_name, {})
            stars = palace_data.get("stars", [])
            
            for star in stars:
                star_name = star.get("name", "")
                if star_name in target_stars and star_name not in matched:
                    matched.append(star_name)
        
        return matched
    
    def get_career_advice(self) -> Dict:
        """
        获取完整的职业建议报告
        
        Returns:
            职业建议报告
        """
        suggestions = self.analyze_career()
        
        # 获取官禄宫详细信息
        guanlu_palace = self.palaces.get("官禄", {})
        guanlu_stars = [s.get("name", "") for s in guanlu_palace.get("stars", [])]
        
        # 最佳建议
        best_match = suggestions[0] if suggestions else None
        
        return {
            "best_career_type": best_match.career_type if best_match else "未知",
            "confidence": best_match.confidence if best_match else 0.0,
            "guanlu_stars": guanlu_stars,
            "all_suggestions": [
                {
                    "type": s.career_type,
                    "description": s.description,
                    "matching_stars": s.suitable_stars,
                    "confidence": s.confidence
                }
                for s in suggestions
            ],
            "career_examples": best_match and self.CAREER_MAPPINGS.get(
                best_match.career_type, {}
            ).get("examples", [])
        }
    
    def get_specific_advice(self, career_type: str) -> Optional[Dict]:
        """
        获取特定职业类型的详细建议
        
        Args:
            career_type: 职业类型名称
            
        Returns:
            详细建议
        """
        if career_type not in self.CAREER_MAPPINGS:
            return None
        
        mapping = self.CAREER_MAPPINGS[career_type]
        matching_stars = self._get_matching_stars(mapping["stars"])
        score = self._calculate_career_score(mapping["stars"])
        
        return {
            "career_type": career_type,
            "description": mapping["description"],
            "suitable_stars": mapping["stars"],
            "matching_stars_in_chart": matching_stars,
            "score": round(score, 2),
            "examples": mapping["examples"],
            "advice": f"您的命盘显示适合从事{career_type}，"
                      f"尤其在{', '.join(matching_stars[:3])}等星曜的正面影响下，"
                      f"建议向此方向发展。"
        }


if __name__ == "__main__":
    # 简单测试
    print("CareerAdvisor 模块已创建")
