"""
分析器接口定义
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ziwei.new_workflow.models.dto import (
        PlateData,
        NatalResult,
        DaxianResult,
        LiunianResult,
        PalaceInfo,
    )


class IPlateAnalyzer(ABC):
    """分析器接口基类"""

    def __init__(self, plate_data: "PlateData"):
        self.plate_data = plate_data

    @abstractmethod
    def analyze(self):
        """执行分析，返回结果"""
        pass

    @abstractmethod
    def validate(self) -> bool:
        """验证数据完整性"""
        pass


class INatalAnalyzer(IPlateAnalyzer):
    """本命分析器接口"""

    @abstractmethod
    def analyze(self) -> "NatalResult":
        """本命分析"""
        pass

    @abstractmethod
    def get_career_analysis(self) -> "PalaceInfo":
        """事业宫分析"""
        pass

    @abstractmethod
    def get_wealth_analysis(self) -> "PalaceInfo":
        """财帛宫分析"""
        pass

    @abstractmethod
    def get_marriage_analysis(self) -> "PalaceInfo":
        """夫妻宫分析"""
        pass


class IDaxianAnalyzer(IPlateAnalyzer):
    """大限分析器接口"""

    def __init__(self, plate_data: "PlateData", year: int):
        super().__init__(plate_data)
        self.year = year

    @abstractmethod
    def analyze(self) -> "DaxianResult":
        """大限分析"""
        pass

    @abstractmethod
    def calculate_daxian(self):
        """计算大限信息"""
        pass


class ILiunianAnalyzer(IPlateAnalyzer):
    """流年分析器接口"""

    def __init__(self, plate_data: "PlateData", year: int):
        super().__init__(plate_data)
        self.year = year

    @abstractmethod
    def analyze(self) -> "LiunianResult":
        """流年分析"""
        pass
