"""
简化的包初始化（仅为副本中的排盘器暴露接口）
"""

__all__ = ["ZiweiCalculator"]


def _get_calculator():
    # 延迟导入，确保依赖模块在包路径就绪时再加载
    from .ziwei_calculator import ZiweiCalculator as _ZC

    return _ZC


class ZiweiCalculator:
    """包装类：延迟加载真实的 `ZiweiCalculator` 实现。"""

    def __new__(cls, *args, **kwargs):
        real_cls = _get_calculator()
        return real_cls(*args, **kwargs)
