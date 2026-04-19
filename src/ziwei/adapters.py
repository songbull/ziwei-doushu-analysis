# -*- coding: utf-8 -*-
"""
ZiweiPlateGenerator 向后兼容性适配层
将现有的 ZiweiPlateGenerator 与新的 Phase 3 Service 层集成

使用场景:
1. 新代码直接使用 Service 层
2. 旧代码通过适配层继续使用现有 ZiweiPlateGenerator
3. 逐步迁移旧代码到新的 Service 层
"""

import logging
import sys
from typing import Dict, Any, Optional
from ziwei.analysis.engine.service_registry import get_service_registry

logger = logging.getLogger(__name__)


class ZiweiPlateGeneratorServiceAdapter:
    """
    ZiweiPlateGenerator 适配层

    提供一个兼容的接口，将现有的 ZiweiPlateGenerator API
    映射到新的 Phase 3 Service 层上。

    使用示例：
    ```python
    # 旧方式（仍然适用）
    from ziwei_plate_generator import ZiweiPlateGenerator
    gen = ZiweiPlateGenerator()
    plate = gen.generate(...)

    # 新方式（优先选择）
    from ziwei.services import PlateGenerationService
    from ziwei.analysis.engine.service_registry import get_service_registry

    registry = get_service_registry()
    service = registry.get_plate_generation_service()
    plate = service.generate_plate(birth_data)
    ```
    """

    def __init__(self, use_service_layer: bool = True):
        """
        初始化适配层

        Args:
            use_service_layer: 是否使用新的 Service 层（推荐 True）
        """
        self.use_service_layer = use_service_layer
        self.registry = None
        self.plate_gen_service = None
        self.validation_service = None
        self.report_service = None

        if use_service_layer:
            try:
                self.registry = get_service_registry()
                self.plate_gen_service = self.registry.get_plate_generation_service()
                self.validation_service = self.registry.get_validation_service()
                self.report_service = self.registry.get_report_service()
                logger.info("✅ 已连接到 Phase 3 Service 层")
            except Exception as e:
                logger.warning(f"无法连接 Service 层: {e}，将回退到原始实现")
                self.use_service_layer = False

    def generate_plate(
        self, birth_data: Dict[str, Any], use_cache: bool = True
    ) -> Dict[str, Any]:
        """
        生成命盘（新 API）

        Args:
            birth_data: 出生信息，包含:
                - year, month, day, hour, minute
                - gender, calendar_type 等
            use_cache: 是否使用缓存

        Returns:
            命盘数据字典
        """
        if self.use_service_layer and self.plate_gen_service:
            try:
                # 使用 Service 层生成命盘
                plate = self.plate_gen_service.generate_plate(birth_data, use_cache)
                if plate.get("success"):
                    logger.info(f"✓ 使用 Service 层生成命盘成功")
                    return plate
            except Exception as e:
                logger.error(f"Service 层生成失败: {e}")

        # 回退到原始实现（这里应该是原始 ZiweiPlateGenerator 的调用）
        logger.warning("⚠️  使用备用生成方法")
        return self._generate_plate_legacy(birth_data)

    def generate_report(
        self,
        plate_data: Dict[str, Any],
        analysis_results: Optional[Dict[str, Any]] = None,
        format: str = "md",
    ) -> str:
        """
        生成报告

        Args:
            plate_data: 命盘数据
            analysis_results: 分析结果
            format: 报告格式 (md/json/csv/html)

        Returns:
            格式化的报告内容
        """
        if self.use_service_layer and self.report_service:
            try:
                report = self.report_service.generate_report(
                    plate_data,
                    analysis_results or {},
                    format=format,
                    title="紫微斗数命盘分析",
                )
                logger.info(f"✓ 使用 Service 层生成 {format} 报告成功")
                return report
            except Exception as e:
                logger.error(f"Service 层报告生成失败: {e}")

        # 回退方案
        logger.warning("⚠️  使用备用报告生成方法")
        return self._generate_report_legacy(plate_data, format)

    def validate_birth_data(self, birth_data: Dict[str, Any]) -> list:
        """
        验证出生信息

        Args:
            birth_data: 出生信息

        Returns:
            验证错误列表（为空表示有效）
        """
        if self.use_service_layer and self.validation_service:
            try:
                errors = self.validation_service.validate_birth_data(birth_data)
                if errors:
                    logger.warning(f"验证发现 {len(errors)} 个错误")
                else:
                    logger.info("✓ 出生信息验证通过")
                return errors
            except Exception as e:
                logger.error(f"Service 层验证失败: {e}")

        # 回退方案
        return []

    # ==================== 内部方法：原始实现回退 ====================

    def _generate_plate_legacy(self, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        旧的命盘生成实现（用于向后兼容）

        调用原始的 ZiweiCalculator 实现作为回退方案
        """
        logger.info("使用 ZiweiCalculator 生成命盘")

        try:
            # 调用原始实现
            sys.path.insert(0, "src")
            from ziwei_calculator import ZiweiCalculator

            calc = ZiweiCalculator()
            plate = calc.generate_plate(
                year=birth_data.get("year", 2000),
                month=birth_data.get("month", 1),
                day=birth_data.get("day", 1),
                hour=birth_data.get("hour", 12),
            )

            return {
                "success": True,
                "plate": plate,
                "birth_data": birth_data,
                "source": "legacy_calculator",
            }
        except Exception as e:
            logger.error(f"原始实现调用失败: {e}")
            return {
                "success": False,
                "error": f"命盘生成失败: {str(e)}",
                "birth_data": birth_data,
            }

    def _generate_report_legacy(
        self, plate_data: Dict[str, Any], format: str = "md"
    ) -> str:
        """
        旧的报告生成实现（用于向后兼容）
        """
        logger.warning(f"使用备用/旧的 {format} 报告生成实现")

        return f"""
# 紫微斗数命盘分析报告 (备用实现)

## 说明
此报告由备用实现生成。建议使用新的 Service 层进行报告生成。

## 命盘数据
```json
{plate_data}
```

---
生成时间: {logging.datetime.datetime.now().isoformat()}
格式: {format}
"""

    # ==================== 集中配置方法 ====================

    @staticmethod
    def get_service_registry():
        """获取全局服务注册表"""
        return get_service_registry()

    @staticmethod
    def get_plate_generation_service():
        """获取命盘生成服务"""
        registry = get_service_registry()
        return registry.get_plate_generation_service()

    @staticmethod
    def get_validation_service():
        """获取验证服务"""
        registry = get_service_registry()
        return registry.get_validation_service()

    @staticmethod
    def get_report_service():
        """获取报告服务"""
        registry = get_service_registry()
        return registry.get_report_service()


def create_adapter(use_service_layer: bool = True) -> ZiweiPlateGeneratorServiceAdapter:
    """
    工厂方法：创建适配器

    推荐用于代码中快速获取适配器实例：
    ```python
    adapter = create_adapter()
    plate = adapter.generate_plate(birth_data)
    ```
    """
    return ZiweiPlateGeneratorServiceAdapter(use_service_layer=use_service_layer)


# ==================== 简化导入 ====================


class PlateGeneration:
    """
    简化的全局访问接口（推荐用于生产代码）

    使用示例：
    ```python
    from ziwei.adapters import PlateGeneration

    # 直接生成命盘
    plate = PlateGeneration.generate_plate(birth_data)

    # 生成报告
    report = PlateGeneration.generate_report(plate, format='md')

    # 验证数据
    errors = PlateGeneration.validate(birth_data)
    ```
    """

    _adapter = None

    @classmethod
    def _get_adapter(cls):
        """获取或创建适配器"""
        if cls._adapter is None:
            cls._adapter = create_adapter(use_service_layer=True)
        return cls._adapter

    @classmethod
    def generate_plate(
        cls, birth_data: Dict[str, Any], use_cache: bool = True
    ) -> Dict[str, Any]:
        """生成命盘"""
        return cls._get_adapter().generate_plate(birth_data, use_cache)

    @classmethod
    def generate_report(
        cls,
        plate_data: Dict[str, Any],
        analysis_results: Optional[Dict[str, Any]] = None,
        format: str = "md",
    ) -> str:
        """生成报告"""
        return cls._get_adapter().generate_report(plate_data, analysis_results, format)

    @classmethod
    def validate(cls, birth_data: Dict[str, Any]) -> list:
        """验证出生信息"""
        return cls._get_adapter().validate_birth_data(birth_data)

    @classmethod
    def reset_cache(cls):
        """重置缓存（清空所有缓存数据）"""
        try:
            registry = get_service_registry()
            cache_service = registry.get_cache_service()
            if cache_service:
                cache_service.clear()
                logger.info("✓ 缓存已清空")
        except Exception as e:
            logger.error(f"清空缓存时出错: {e}")

    @classmethod
    def get_cache_stats(cls) -> Dict[str, Any]:
        """获取缓存统计信息"""
        try:
            registry = get_service_registry()
            cache_service = registry.get_cache_service()
            if cache_service:
                return cache_service.get_statistics()
        except Exception as e:
            logger.error(f"获取缓存统计失败: {e}")
        return {}
