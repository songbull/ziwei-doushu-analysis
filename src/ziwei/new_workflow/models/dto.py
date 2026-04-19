"""
数据传输对象 (DTO)

定义所有标准化的数据模型
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any, Union
from enum import Enum


class RiskLevel(Enum):
    """风险等级枚举"""

    LOW = "低"
    MEDIUM = "中"
    HIGH = "高"


class PalaceName(Enum):
    """宫位名称枚举"""

    MING = "命宫"
    FUQI = "夫妻宫"
    CAIBO = "财帛宫"
    GUANLU = "官禄宫"
    QIANYI = "迁移宫"
    JIAOJI = "交友宫"
    JIE = "疾厄宫"
    ZAI = "子女宫"
    FUMU = "父母宫"
    TIANZHAI = "田宅宫"
    XIONGDI = "兄弟宫"
    SHEN = "身宫"


@dataclass
class StarInfo:
    """星曜信息"""

    name: str  # 星名
    type: str  # 类型：主星/辅星/煞星
    brightness: str = ""  # 亮度：庙/旺/得/利/平/不/陷
    palace: str = ""  # 所在宫位


@dataclass
class PalaceInfo:
    """宫位信息"""

    name: str  # 宫位名称
    dizhi: str  # 地支
    tiangan: Optional[str] = None  # 天干
    main_stars: List[str] = field(default_factory=list)  # 主星
    auxiliary_stars: List[str] = field(default_factory=list)  # 辅星
    sha_stars: List[str] = field(default_factory=list)  # 煞星
    all_stars: List[str] = field(default_factory=list)  # 所有星曜
    brightness: str = ""  # 宫位亮度


@dataclass
class PlateData:
    """完整命盘数据"""

    birth_info: Dict[str, Any] = field(default_factory=dict)  # 出生信息
    ming_gong_dizhi: str = ""  # 命宫地支
    shen_gong_dizhi: str = ""  # 身宫地支
    ganzhi_year: str = ""  # 年柱
    ganzhi_month: str = ""  # 月柱
    ganzhi_day: str = ""  # 日柱
    ganzhi_hour: str = ""  # 时柱
    wuxing_ju: str = ""  # 五行局
    yinyang: str = ""  # 阴阳
    daxian_direction: str = ""  # 大限运行方向
    daxian_start_age: int = 0  # 起限年龄
    palaces: Dict[str, PalaceInfo] = field(default_factory=dict)  # 十二宫位

    @classmethod
    def from_raw(cls, raw_data: Dict[str, Any]) -> "PlateData":
        """从原始数据构造"""
        # 解析宫位
        palaces = {}
        if "palaces" in raw_data:
            for name, info in raw_data["palaces"].items():
                palaces[name] = PalaceInfo(
                    name=name,
                    dizhi=info.get("地支", ""),
                    tiangan=info.get("天干"),
                    main_stars=info.get("主星", []),
                    auxiliary_stars=info.get("辅星", []),
                    sha_stars=info.get("煞星", []),
                    all_stars=info.get("星曜", []),
                    brightness=info.get("亮度", ""),
                )

        return cls(
            birth_info=raw_data.get("birth_info", {}),
            ming_gong_dizhi=raw_data.get("命宫地支", ""),
            shen_gong_dizhi=raw_data.get("身宫地支", ""),
            ganzhi_year=raw_data.get("年柱", ""),
            ganzhi_month=raw_data.get("月柱", ""),
            ganzhi_day=raw_data.get("日柱", ""),
            ganzhi_hour=raw_data.get("时柱", ""),
            wuxing_ju=raw_data.get("wuxing_ju", raw_data.get("五行局", "")),
            yinyang=raw_data.get("阴阳", ""),
            daxian_direction=raw_data.get("大限", {}).get("运行方向", ""),
            daxian_start_age=raw_data.get("大限", {}).get("起限年龄", 0),
            palaces=palaces,
        )


@dataclass
class StandardResponse:
    """标准响应结构"""

    data: Any = None  # 业务数据
    code: int = 0  # 状态码：0成功，非0失败
    message: str = "success"  # 描述信息
    error: Optional[str] = None  # 错误信息

    @classmethod
    def success(cls, data: Any, message: str = "success") -> "StandardResponse":
        """创建成功响应"""
        return cls(data=data, code=0, message=message, error=None)

    @classmethod
    def error(cls, message: str, code: int = -1) -> "StandardResponse":
        """创建错误响应"""
        return cls(data=None, code=code, message=message, error=message)

    @property
    def is_success(self) -> bool:
        """是否成功"""
        return self.code == 0


@dataclass
class AnalysisResult:
    """分析结果基类"""

    summary: str = ""  # 分析摘要
    risk_level: RiskLevel = RiskLevel.LOW  # 风险等级
    details: Dict[str, Any] = field(default_factory=dict)  # 详细结果
    recommendations: List[str] = field(default_factory=list)  # 建议列表


@dataclass
class NatalResult(AnalysisResult):
    """本命分析结果"""

    ming_gong: Optional[PalaceInfo] = None  # 命宫详情
    career_palace: Optional[PalaceInfo] = None  # 事业宫
    wealth_palace: Optional[PalaceInfo] = None  # 财帛宫
    marriage_palace: Optional[PalaceInfo] = None  # 夫妻宫
    sihua: Dict[str, str] = field(default_factory=dict)  # 四化分布
    pattern: Optional[str] = None  # 格局


@dataclass
class DaxianResult(AnalysisResult):
    """大限分析结果"""

    current_daxian: Dict[str, Any] = field(default_factory=dict)  # 当前大限
    daxian_palace: Optional[PalaceInfo] = None  # 大限宫位
    start_age: int = 0  # 起始年龄
    end_age: int = 0  # 结束年龄
    xu_sui: int = 0  # 虚岁


@dataclass
class LiunianResult(AnalysisResult):
    """流年分析结果"""

    year: int = 0  # 流年年份
    ganzhi: str = ""  # 流年干支
    liunian_palace: Optional[PalaceInfo] = None  # 流年命宫
    xu_sui: int = 0  # 虚岁


@dataclass
class AdviceItem:
    """建议项"""

    priority: str = ""  # 优先级：高/中/低
    category: str = ""  # 类别
    title: str = ""  # 标题
    description: str = ""  # 描述
    action_items: List[str] = field(default_factory=list)  # 行动项


@dataclass
class JimingResult(AnalysisResult):
    """改运建议结果"""

    advice_list: List[AdviceItem] = field(default_factory=list)  # 建议列表
    bingdian_list: List[Dict] = field(default_factory=list)  # 病点列表


@dataclass
class MarriageResult(AnalysisResult):
    """婚姻建议结果"""

    palace_assessment: str = ""  # 夫妻宫评估
    recommended_strategy: str = ""  # 推荐策略
    spouse_suggestion: Dict[str, Any] = field(default_factory=dict)  # 配偶建议
    timing_suggestion: str = ""  # 时机建议
