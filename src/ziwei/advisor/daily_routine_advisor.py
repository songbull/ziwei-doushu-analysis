"""
DailyRoutineAdvisor - 起居方位建议

根据命盘提供日常起居方位建议
原著依据：《紫微斗数精成》解灾12法

核心原则：
- 根据命宫、身宫吉方安排日常活动
- 睡眠、工作、用餐方位的选择
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass


@dataclass
class DailyRoutineResult:
    """起居方位建议结果"""
    sleep_direction: str           # 睡眠方位
    work_direction: str            # 工作方位
    dining_direction: str          # 用餐方位
    exercise_direction: str        # 运动方位
    leisure_direction: str         # 休闲方位
    lucky_directions: List[str]  # 吉利方位
    unlucky_directions: List[str]  # 忌讳方位
    daily_schedule: List[str]      # 每日安排建议


class DailyRoutineAdvisor:
    """
    起居方位建议器
    
    提供日常起居的方位指导
    """
    
    # 方位对应
    DIRECTIONS = {
        "子": "北", "丑": "东北", "寅": "东北",
        "卯": "东", "辰": "东南", "巳": "东南",
        "午": "南", "未": "西南", "申": "西南",
        "酉": "西", "戌": "西北", "亥": "西北"
    }
    
    # 活动最佳方位映射
    ACTIVITY_DIRECTIONS = {
        "睡眠": ["北", "东", "南"],      # 头朝这些方向
        "工作": ["东", "南", "北"],      # 面向这些方向
        "用餐": ["东", "东南", "南"],    # 坐向
        "运动": ["东", "南", "西"],      # 户外运动方向
        "休闲": ["南", "西", "北"]       # 放松方位
    }
    
    def __init__(self):
        pass
    
    def analyze_daily_routine(
        self,
        natal_plate: Dict[str, Any],
        lucky_directions: Optional[List[str]] = None
    ) -> DailyRoutineResult:
        """
        分析起居方位
        
        Args:
            natal_plate: 本命盘
            lucky_directions: 吉利方位列表（可选）
            
        Returns:
            DailyRoutineResult 起居建议
        """
        # 如果没有提供吉利方位，从命盘推算
        if not lucky_directions:
            lucky_directions = self._calculate_lucky_directions(natal_plate)
        
        # 计算忌讳方位
        unlucky_directions = self._calculate_unlucky_directions(lucky_directions)
        
        # 各项活动方位
        sleep_dir = self._best_direction("睡眠", lucky_directions)
        work_dir = self._best_direction("工作", lucky_directions)
        dining_dir = self._best_direction("用餐", lucky_directions)
        exercise_dir = self._best_direction("运动", lucky_directions)
        leisure_dir = self._best_direction("休闲", lucky_directions)
        
        # 每日安排
        schedule = self._generate_schedule(lucky_directions, unlucky_directions)
        
        return DailyRoutineResult(
            sleep_direction=sleep_dir,
            work_direction=work_dir,
            dining_direction=dining_dir,
            exercise_direction=exercise_dir,
            leisure_direction=leisure_dir,
            lucky_directions=lucky_directions,
            unlucky_directions=unlucky_directions,
            daily_schedule=schedule
        )
    
    def _calculate_lucky_directions(self, natal_plate: Dict) -> List[str]:
        """从命盘计算吉利方位"""
        lucky = []
        
        # 根据命宫地支
        ming_palace = natal_plate.get("命宫", {})
        ming_dizhi = ming_palace.get("地支", "")
        if ming_dizhi and ming_dizhi in self.DIRECTIONS:
            ming_dir = self.DIRECTIONS[ming_dizhi]
            if ming_dir not in lucky:
                lucky.append(ming_dir)
        
        # 根据身宫
        shen_palace = natal_plate.get("身宫", {})
        shen_dizhi = shen_palace.get("地支", "")
        if shen_dizhi and shen_dizhi in self.DIRECTIONS:
            shen_dir = self.DIRECTIONS[shen_dizhi]
            if shen_dir not in lucky:
                lucky.append(shen_dir)
        
        # 根据财帛宫
        caibo = natal_plate.get("财帛宫", {})
        caibo_dizhi = caibo.get("地支", "")
        if caibo_dizhi and caibo_dizhi in self.DIRECTIONS:
            caibo_dir = self.DIRECTIONS[caibo_dizhi]
            if caibo_dir not in lucky:
                lucky.append(caibo_dir)
        
        # 如果没有找到，返回默认值
        if not lucky:
            lucky = ["东", "南"]
        
        return lucky
    
    def _calculate_unlucky_directions(self, lucky: List[str]) -> List[str]:
        """计算忌讳方位（与吉利相反）"""
        all_directions = ["北", "东北", "东", "东南", "南", "西南", "西", "西北"]
        unlucky = [d for d in all_directions if d not in lucky]
        return unlucky[:3]  # 返回前3个
    
    def _best_direction(self, activity: str, lucky: List[str]) -> str:
        """选择最佳活动方位"""
        activity_dirs = self.ACTIVITY_DIRECTIONS.get(activity, [])
        
        # 优先选择同时在吉利列表和活动最佳列表中的方位
        for direction in activity_dirs:
            if direction in lucky:
                return direction
        
        # 否则返回吉利列表中的第一个
        if lucky:
            return lucky[0]
        
        # 默认
        return activity_dirs[0] if activity_dirs else "东"
    
    def _generate_schedule(
        self,
        lucky: List[str],
        unlucky: List[str]
    ) -> List[str]:
        """生成每日安排建议"""
        lucky_str = "、".join(lucky[:2])
        unlucky_str = "、".join(unlucky[:2])
        
        return [
            f"晨起面向{lucky_str}方做深呼吸，吸收吉气",
            f"睡眠时头朝{self._best_direction('睡眠', lucky)}方，利健康",
            f"工作时面向{self._best_direction('工作', lucky)}方，利事业",
            f"用餐时坐向{self._best_direction('用餐', lucky)}方，利消化",
            f"运动时选择{self._best_direction('运动', lucky)}方户外，利身心",
            f"避免长时间面向{unlucky_str}方，减少不利影响",
            f"重要会议或谈判，选择面向{lucky_str}方的位置",
            f"休闲放松时，选择{self._best_direction('休闲', lucky)}方的环境"
        ]


# 便捷函数
def get_daily_routine_advice(
    natal_plate: Dict[str, Any],
    lucky_directions: Optional[List[str]] = None
) -> DailyRoutineResult:
    """
    便捷函数：获取起居建议
    
    Args:
        natal_plate: 本命盘
        lucky_directions: 吉利方位
        
    Returns:
        起居方位建议
    """
    advisor = DailyRoutineAdvisor()
    return advisor.analyze_daily_routine(natal_plate, lucky_directions)


__all__ = [
    'DailyRoutineAdvisor',
    'DailyRoutineResult',
    'get_daily_routine_advice'
]
