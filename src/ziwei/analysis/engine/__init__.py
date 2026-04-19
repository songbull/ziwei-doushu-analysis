# -*- coding: utf-8 -*-
"""
分析引擎层

提供标准化的服务接口
"""

from .service_registry import get_service_registry, ServiceRegistry

__all__ = ["get_service_registry", "ServiceRegistry"]
