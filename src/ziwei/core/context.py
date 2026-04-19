"""
命盘上下文管理器

提供统一的排盘结果管理和依赖注入机制
"""

from dataclasses import dataclass, field
from typing import Dict, Any, Optional, List
from abc import ABC


@dataclass
class PlateContext:
    """
    命盘上下文容器

    封装排盘相关的所有数据，提供统一访问接口
    """

    calculator: Any  # ZiweiCalculator
    birth_data: Dict[str, Any]
    plate_data: Any  # ChartData
    cached_results: Dict[str, Any] = field(default_factory=dict)

    def get_palace(self, palace_name: str) -> Dict:
        """
        获取指定宫位信息

        Args:
            palace_name: 宫位名称（如"命宫"、"夫妻宫"）

        Returns:
            宫位信息字典
        """
        if hasattr(self.plate_data, "raw_plate_data"):
            return self.plate_data.raw_plate_data.get(palace_name, {})
        elif isinstance(self.plate_data, dict):
            return self.plate_data.get(palace_name, {})
        return {}

    def get_ming_gong(self) -> str:
        """获取命宫地支"""
        if hasattr(self.plate_data, "ming_gong"):
            return self.plate_data.ming_gong
        return self.get_palace("命宫").get("地支", "")

    def get_shen_gong(self) -> str:
        """获取身宫地支"""
        if hasattr(self.plate_data, "shen_gong"):
            return self.plate_data.shen_gong
        return self.get_palace("身宫").get("地支", "")

    def get_ganzhi_year(self) -> str:
        """获取年柱"""
        if hasattr(self.plate_data, "ganzhi_year"):
            return self.plate_data.ganzhi_year
        return ""

    def get_main_stars(self, palace_name: str) -> List[str]:
        """获取指定宫位的主星列表"""
        palace = self.get_palace(palace_name)
        return palace.get("主星", palace.get("星曜", []))

    def get_sha_stars(self, palace_name: str) -> List[str]:
        """获取指定宫位的煞星列表"""
        palace = self.get_palace(palace_name)
        return palace.get("煞星", [])

    def get_brightness(self, palace_name: str) -> str:
        """获取指定宫位的亮度"""
        palace = self.get_palace(palace_name)
        return palace.get("亮度", "")

    def cache_result(self, key: str, value: Any):
        """缓存计算结果"""
        self.cached_results[key] = value

    def get_cached(self, key: str) -> Optional[Any]:
        """获取缓存结果"""
        return self.cached_results.get(key)


class PlateContextManager:
    """
    全局命盘上下文管理器（单例模式）

    管理全局唯一的命盘上下文，为所有模块提供统一的数据访问入口

    使用示例:
        >>> from ziwei.core.context import PlateContextManager
        >>> from ziwei_calculator import ZiweiCalculator
        >>>
        >>> calc = ZiweiCalculator()
        >>> birth_data = {"year": 1990, "month": 6, "day": 15, "hour": 12}
        >>> context = PlateContextManager.initialize(calc, birth_data)
        >>>
        >>> # 之后任何模块都可以获取当前上下文
        >>> current = PlateContextManager.get_context()
    """

    _instance = None
    _current_context: Optional[PlateContext] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    def initialize(cls, calculator: Any, birth_data: Dict[str, Any]) -> PlateContext:
        """
        初始化全局命盘上下文

        Args:
            calculator: ZiweiCalculator 实例
            birth_data: 出生数据字典，包含 year, month, day, hour

        Returns:
            PlateContext 实例
        """
        # 生成命盘
        plate_data = calculator.generate_plate(**birth_data)

        # 创建上下文
        cls._current_context = PlateContext(
            calculator=calculator, birth_data=birth_data, plate_data=plate_data
        )

        return cls._current_context

    @classmethod
    def get_context(cls) -> Optional[PlateContext]:
        """
        获取当前命盘上下文

        Returns:
            当前 PlateContext 实例，如果未初始化则返回 None
        """
        return cls._current_context

    @classmethod
    def is_initialized(cls) -> bool:
        """检查上下文是否已初始化"""
        return cls._current_context is not None

    @classmethod
    def reset(cls):
        """重置上下文（用于测试）"""
        cls._current_context = None


class PlateDependentModule(ABC):
    """
    依赖命盘的模块基类

    所有需要访问排盘结果的模块都应该继承此类。
    子类会自动获取当前的命盘上下文。

    使用示例:
        >>> class MyAdvisor(PlateDependentModule):
        ...     def analyze(self):
        ...         ming_gong = self.plate_data.ming_gong
        ...         # ...
    """

    def __init__(self, context: Optional[PlateContext] = None):
        """
        初始化模块

        Args:
            context: 可选的 PlateContext 实例，如果不提供则自动从管理器获取

        Raises:
            ValueError: 如果未提供上下文且管理器也未初始化
        """
        self._context = context or PlateContextManager.get_context()
        if not self._context:
            raise ValueError(
                "未初始化命盘上下文。请先调用 PlateContextManager.initialize() "
                "或在构造函数中传入 context 参数。"
            )

    @property
    def context(self) -> PlateContext:
        """获取命盘上下文"""
        return self._context

    @property
    def plate_data(self) -> Any:
        """获取排盘数据（ChartData）"""
        return self._context.plate_data

    @property
    def calculator(self) -> Any:
        """获取计算器实例"""
        return self._context.calculator

    @property
    def birth_data(self) -> Dict[str, Any]:
        """获取出生数据"""
        return self._context.birth_data

    def get_palace(self, palace_name: str) -> Dict:
        """便捷方法：获取宫位信息"""
        return self._context.get_palace(palace_name)

    def get_ming_gong(self) -> str:
        """便捷方法：获取命宫地支"""
        return self._context.get_ming_gong()

    def get_shen_gong(self) -> str:
        """便捷方法：获取身宫地支"""
        return self._context.get_shen_gong()


# 便捷函数
def get_current_context() -> Optional[PlateContext]:
    """获取当前全局上下文（便捷函数）"""
    return PlateContextManager.get_context()


def initialize_context(calculator: Any, birth_data: Dict[str, Any]) -> PlateContext:
    """初始化全局上下文（便捷函数）"""
    return PlateContextManager.initialize(calculator, birth_data)
