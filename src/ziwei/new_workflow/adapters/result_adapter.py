"""
结果适配器

转换分析结果为标准响应格式
"""

from typing import Any, List

from ziwei.new_workflow.models.dto import (
    StandardResponse,
    AnalysisResult,
    NatalResult,
    DaxianResult,
    LiunianResult,
    JimingResult,
    MarriageResult,
)


class ResultAdapter:
    """结果适配器"""
    
    @staticmethod
    def to_standard_response(result: Any, analyzer_type: str) -> StandardResponse:
        """
        转换为标准响应
        
        Args:
            result: 分析结果
            analyzer_type: 分析器类型
            
        Returns:
            标准响应对象
        """
        if isinstance(result, AnalysisResult):
            return StandardResponse.success(
                data=result,
                message=f"{analyzer_type}分析完成"
            )
        elif isinstance(result, list):
            return StandardResponse.success(
                data=result,
                message=f"{analyzer_type}分析完成，共{len(result)}项"
            )
        elif isinstance(result, dict) and 'error' in result:
            return StandardResponse.error(
                message=result['error'],
                code=-1
            )
        else:
            return StandardResponse.error(
                message=f"未知的返回类型: {type(result)}"
            )
    
    @staticmethod
    def extract_summary(result: AnalysisResult) -> str:
        """提取分析摘要"""
        return result.summary
    
    @staticmethod
    def extract_risk_level(result: AnalysisResult) -> str:
        """提取风险等级"""
        return result.risk_level.value
    
    @staticmethod
    def extract_recommendations(result: AnalysisResult) -> List[str]:
        """提取建议列表"""
        return result.recommendations
