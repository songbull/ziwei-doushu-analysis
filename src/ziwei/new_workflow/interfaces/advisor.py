"""
建议器接口定义
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, List, Dict, Any

if TYPE_CHECKING:
    from ziwei.new_workflow.models.dto import (
        PlateData,
        JimingResult,
        MarriageResult,
        AdviceItem,
    )


class IAdvisor(ABC):
    """建议器接口基类"""
    
    def __init__(self, plate_data: "PlateData", **kwargs):
        self.plate_data = plate_data
        self.params = kwargs
    
    @abstractmethod
    def generate_advice(self):
        """生成建议"""
        pass
    
    @abstractmethod
    def get_priority(self) -> str:
        """获取建议优先级"""
        pass


class IJimingAdvisor(IAdvisor):
    """改运建议器接口"""
    
    def __init__(self, plate_data: "PlateData", year: int, **kwargs):
        super().__init__(plate_data, **kwargs)
        self.year = year
    
    @abstractmethod
    def generate_advice(self) -> "JimingResult":
        """生成改运建议"""
        pass
    
    @abstractmethod
    def find_bingdian(self) -> List[Dict[str, Any]]:
        """查找病点"""
        pass


class IMarriageAdvisor(IAdvisor):
    """婚姻建议器接口"""
    
    def __init__(self, plate_data: "PlateData", gender: str, current_age: int, **kwargs):
        super().__init__(plate_data, **kwargs)
        self.gender = gender
        self.current_age = current_age
    
    @abstractmethod
    def analyze_marriage(self) -> "MarriageResult":
        """分析婚姻"""
        pass
    
    @abstractmethod
    def get_spouse_suggestion(self) -> Dict[str, Any]:
        """获取配偶建议"""
        pass
    
    @abstractmethod
    def get_timing_suggestion(self) -> str:
        """获取时机建议"""
        pass
