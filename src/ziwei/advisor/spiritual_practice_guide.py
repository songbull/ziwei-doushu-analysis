"""
SpiritualPracticeGuide - 身心修炼指导

提供身心修炼、积善改命的建议
原著依据：《紫微斗数精成》第十六章方法11（第7161行）

核心原则：
- 体内阴阳五行常趋平衡
- 皈依佛道、念准提咒、忏悔改过
- 积善之家，必有余庆
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum


class PracticeType(Enum):
    """修炼类型"""

    MEDITATION = "静坐冥想"
    BUDDHA_RECITE = "念佛诵经"
    MERIT_WORK = "积德行善"
    SELF_REFLECTION = "忏悔改过"
    TAI_CHI = "太极气功"
    BREATHING = "吐纳导引"


@dataclass
class SpiritualPracticeResult:
    """身心修炼指导结果"""

    overall_guidance: str  # 总体指导
    recommended_practices: List[PracticeType]  # 推荐修炼
    daily_practice: List[str]  # 日常修炼
    merit_suggestions: List[str]  # 积德建议
    mental_cultivation: List[str]  # 心性修养
    lifestyle_adjustments: List[str]  # 生活调整
    prayers_mantras: List[str]  # 祈祷咒语
    reading_recommendations: List[str]  # 阅读推荐
    practice_schedule: str  # 修炼时间表


class SpiritualPracticeGuide:
    """
    身心修炼指导器

    提供全面的身心修炼建议
    """

    def __init__(self):
        pass

    def generate_guide(
        self, natal_plate: Dict[str, Any], bingdian_list: Optional[List[Dict]] = None
    ) -> SpiritualPracticeResult:
        """
        生成修炼指导

        Args:
            natal_plate: 本命盘
            bingdian_list: 病点列表（可选）

        Returns:
            SpiritualPracticeResult 修炼指导
        """
        # 检测病点
        has_bingdian = bool(bingdian_list and len(bingdian_list) > 0)

        # 总体指导
        overall = self._overall_guidance(has_bingdian)

        # 推荐修炼
        practices = self._recommend_practices(has_bingdian)

        # 日常修炼
        daily = self._daily_practice()

        # 积德建议
        merit = self._merit_suggestions()

        # 心性修养
        mental = self._mental_cultivation()

        # 生活调整
        lifestyle = self._lifestyle_adjustments()

        # 祈祷咒语
        prayers = self._prayers_mantras()

        # 阅读推荐
        reading = self._reading_recommendations()

        # 修炼时间表
        schedule = self._practice_schedule()

        return SpiritualPracticeResult(
            overall_guidance=overall,
            recommended_practices=practices,
            daily_practice=daily,
            merit_suggestions=merit,
            mental_cultivation=mental,
            lifestyle_adjustments=lifestyle,
            prayers_mantras=prayers,
            reading_recommendations=reading,
            practice_schedule=schedule,
        )

    def _overall_guidance(self, has_bingdian: bool) -> str:
        """总体指导"""
        if has_bingdian:
            return """命有病点，需通过身心修炼化解。
核心原则：命由我造，福由我求。
通过积德行善、忏悔改过，可以改变命运的走向。
建议皈依佛道，寻求心灵寄托。"""
        else:
            return """命运平顺，亦需修养身心。
保持阴阳平衡，五行协调。
通过修炼提升精神境界，积福积德。
心态平和，顺其自然。"""

    def _recommend_practices(self, has_bingdian: bool) -> List[PracticeType]:
        """推荐修炼"""
        practices = [
            PracticeType.MEDITATION,
            PracticeType.BREATHING,
            PracticeType.MERIT_WORK,
        ]

        if has_bingdian:
            practices.extend([PracticeType.BUDDHA_RECITE, PracticeType.SELF_REFLECTION])

        return practices

    def _daily_practice(self) -> List[str]:
        """日常修炼"""
        return [
            "晨起静坐15-30分钟，调息静心",
            "日行一善，积累功德",
            "晚间反思当日言行，忏悔过错",
            "保持规律作息，早睡早起",
            "饮食清淡，少食荤腥",
            "适量运动，如太极、八段锦",
        ]

    def _merit_suggestions(self) -> List[str]:
        """积德建议"""
        return [
            "放生：救度众生，积累福德",
            "布施：捐助贫困，帮助需要之人",
            "护生：素食或减少肉食",
            "敬老：孝顺父母，尊敬长辈",
            "爱幼：关爱儿童，帮助教育",
            "济急：救急不救贫，雪中送炭",
            "护病：照顾病人，给予关怀",
            "修路：方便他人，利益大众",
        ]

    def _mental_cultivation(self) -> List[str]:
        """心性修养"""
        return [
            "培养慈悲心，善待一切众生",
            "保持宽容心，不计较得失",
            "常怀感恩心，珍惜所拥有",
            "保持谦卑心，不骄傲自满",
            "培养定力，不被外境所动",
            "增长智慧，明辨是非善恶",
            "去除贪欲，知足常乐",
            "消除嗔恨，心平气和",
        ]

    def _lifestyle_adjustments(self) -> List[str]:
        """生活调整"""
        return [
            "居室保持整洁，通风采光良好",
            "床头朝向吉利方位",
            "避免熬夜，23点前入睡",
            "饮食规律，不暴饮暴食",
            "少去人多嘈杂之地",
            "多接触自然，爬山、散步",
            "减少娱乐应酬，节约精神",
            "远离不良嗜好，戒烟限酒",
        ]

    def _prayers_mantras(self) -> List[str]:
        """祈祷咒语"""
        return [
            "南无准提菩萨（准提神咒）- 求消灾解厄",
            "南无阿弥陀佛 - 求往生净土",
            "南无观世音菩萨 - 求慈悲救度",
            "南无地藏菩萨 - 求超拔亡灵",
            "心经 - 开启智慧",
            "大悲咒 - 消除业障",
            "金刚经 - 破除执着",
            "地藏经 - 孝顺超度",
        ]

    def _reading_recommendations(self) -> List[str]:
        """阅读推荐"""
        return [
            "《了凡四训》- 袁了凡改命实例",
            "《太上感应篇》- 善恶因果",
            "《文昌帝君阴骘文》- 积德行善",
            "《心经》- 智慧开启",
            "《道德经》- 道家智慧",
            "《论语》- 儒家修养",
            "《金刚经》- 空性智慧",
            "《六祖坛经》- 禅宗心法",
        ]

    def _practice_schedule(self) -> str:
        """修炼时间表"""
        return """建议每日修炼安排：

早晨（5:00-7:00）：
- 起床洗漱
- 静坐冥想15-30分钟
- 诵经持咒

上午（工作学习）：
- 保持正念
- 善待他人
- 积累功德

午间：
- 午餐清淡
- 午休片刻

下午：
- 继续工作
- 适时休息
- 助人为乐

晚间（19:00-21:00）：
- 晚餐早吃
- 散步运动
- 阅读经典

睡前（21:00-22:00）：
- 反思忏悔
- 感恩回向
- 早睡养息

周末可安排：
- 放生
- 布施
- 参访寺庙
- 亲近自然
"""

    def get_specific_practice(self, issue_type: str) -> List[str]:
        """
        针对特定问题的修炼建议

        Args:
            issue_type: 问题类型

        Returns:
            具体建议
        """
        practices = {
            "健康": ["多念药师佛心咒", "做瑜伽或太极", "素食为主", "定期放生回向健康"],
            "事业": [
                "供奉文昌帝君",
                "念诵文殊菩萨心咒",
                "多做助学功德",
                "保持谦虚学习",
            ],
            "财运": ["布施行善", "供养三宝", "帮助贫困", "不贪图不义之财"],
            "感情": ["培养慈悲心", "宽容理解对方", "做和合功德", "化解冤亲债主"],
            "灾难": ["大量放生", "念准提咒", "忏悔业障", "请高僧超度"],
        }

        return practices.get(issue_type, ["多行善积德", "诵经忏悔"])


# 便捷函数
def get_spiritual_guide(
    natal_plate: Dict[str, Any], bingdian_list: Optional[List[Dict]] = None
) -> SpiritualPracticeResult:
    """
    便捷函数：获取修炼指导

    Args:
        natal_plate: 本命盘
        bingdian_list: 病点列表

    Returns:
        修炼指导
    """
    guide = SpiritualPracticeGuide()
    return guide.generate_guide(natal_plate, bingdian_list)


__all__ = [
    "SpiritualPracticeGuide",
    "SpiritualPracticeResult",
    "PracticeType",
    "get_spiritual_guide",
]
