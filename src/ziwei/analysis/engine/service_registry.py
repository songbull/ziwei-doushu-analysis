# -*- coding: utf-8 -*-
"""
Service Registry - 服务注册表

提供全局服务实例管理和访问
"""

from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class PlateGenerationService:
    """命盘生成服务"""
    
    def __init__(self):
        self._cache: Dict[str, Any] = {}
    
    def generate_plate(self, birth_data: Dict[str, Any], use_cache: bool = True) -> Dict[str, Any]:
        """生成命盘"""
        import sys
        sys.path.insert(0, 'src')
        from ziwei_calculator import ZiweiCalculator
        
        calc = ZiweiCalculator()
        plate = calc.generate_plate(
            year=birth_data.get('year', 2000),
            month=birth_data.get('month', 1),
            day=birth_data.get('day', 1),
            hour=birth_data.get('hour', 12)
        )
        
        return {
            'success': True,
            'plate': plate,
            'birth_data': birth_data
        }


class ValidationService:
    """验证服务"""
    
    def validate_birth_data(self, birth_data: Dict[str, Any]) -> list:
        """验证出生数据"""
        errors = []
        
        year = birth_data.get('year')
        month = birth_data.get('month')
        day = birth_data.get('day')
        hour = birth_data.get('hour')
        
        if not year or year < 1900 or year > 2100:
            errors.append("年份必须在 1900-2100 之间")
        
        if not month or month < 1 or month > 12:
            errors.append("月份必须在 1-12 之间")
        
        if not day or day < 1 or day > 31:
            errors.append("日期必须在 1-31 之间")
        
        if hour is None or hour < 0 or hour > 23:
            errors.append("小时必须在 0-23 之间")
        
        return errors


class ReportService:
    """报告生成服务"""
    
    def generate_report(self, plate_data: Dict[str, Any], 
                       analysis_results: Dict[str, Any],
                       format: str = 'md',
                       title: str = '紫微斗数命盘分析') -> str:
        """生成报告"""
        if format == 'md':
            return self._generate_md_report(plate_data, analysis_results, title)
        elif format == 'json':
            import json
            return json.dumps({
                'plate': plate_data,
                'analysis': analysis_results
            }, ensure_ascii=False, indent=2)
        else:
            return f"{title}\n\n格式: {format}"
    
    def _generate_md_report(self, plate_data: Dict[str, Any],
                            analysis_results: Dict[str, Any],
                            title: str) -> str:
        """生成 Markdown 报告"""
        lines = [
            f"# {title}",
            "",
            "## 命盘数据",
            f"```json",
            f"{plate_data}",
            f"```",
            "",
            "## 分析结果",
            f"{analysis_results}",
        ]
        return '\n'.join(lines)


class ServiceRegistry:
    """
    服务注册表
    
    管理所有分析服务的单例实例
    """
    
    _instance: Optional['ServiceRegistry'] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self._plate_gen_service: Optional[PlateGenerationService] = None
        self._validation_service: Optional[ValidationService] = None
        self._report_service: Optional[ReportService] = None
        self._initialized = True
        
        logger.info("✅ ServiceRegistry 初始化完成")
    
    def get_plate_generation_service(self) -> PlateGenerationService:
        """获取命盘生成服务"""
        if self._plate_gen_service is None:
            self._plate_gen_service = PlateGenerationService()
        return self._plate_gen_service
    
    def get_validation_service(self) -> ValidationService:
        """获取验证服务"""
        if self._validation_service is None:
            self._validation_service = ValidationService()
        return self._validation_service
    
    def get_report_service(self) -> ReportService:
        """获取报告服务"""
        if self._report_service is None:
            self._report_service = ReportService()
        return self._report_service
    
    def reset_all(self):
        """重置所有服务（用于测试）"""
        self._plate_gen_service = None
        self._validation_service = None
        self._report_service = None
        logger.info("✅ 所有服务已重置")


# 全局服务注册表实例
_registry: Optional[ServiceRegistry] = None


def get_service_registry() -> ServiceRegistry:
    """
    获取全局服务注册表实例
    
    Returns:
        ServiceRegistry 单例
    """
    global _registry
    if _registry is None:
        _registry = ServiceRegistry()
    return _registry


# 便捷函数
def get_plate_service() -> PlateGenerationService:
    """便捷获取命盘生成服务"""
    return get_service_registry().get_plate_generation_service()


def get_validation_service() -> ValidationService:
    """便捷获取验证服务"""
    return get_service_registry().get_validation_service()


def get_report_service() -> ReportService:
    """便捷获取报告服务"""
    return get_service_registry().get_report_service()
