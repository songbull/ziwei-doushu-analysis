"""
TextGenerator - 建议文本生成器

生成人类可读的分析建议文本
"""

from typing import List, Dict


class TextGenerator:
    """
    建议文本生成器
    
    将分析结果转换为人类可读的文本建议
    """
    
    @staticmethod
    def generate_natal_summary(focal_result: Dict) -> str:
        """
        生成本命分析摘要
        
        Args:
            focal_result: 焦点分析结果
            
        Returns:
            摘要文本
        """
        parts = []
        
        # 病点
        bingdian = focal_result.get("bingdian", [])
        if bingdian:
            bd_names = [f"{b.palace_name}({b.main_star})" for b in bingdian]
            parts.append(f"本命病点：{', '.join(bd_names)}。需注意健康与运势起伏。")
        
        # 药点
        yaodian = focal_result.get("yaodian", [])
        if yaodian:
            yd_names = [y.palace_name for y in yaodian]
            parts.append(f"本命药点：{', '.join(yd_names)}。可在此方向发展。")
        
        return "\n".join(parts) if parts else "本命整体平稳，无显著病点。"
    
    @staticmethod
    def generate_daxian_advice(daxian_result: Dict) -> str:
        """
        生成大限建议
        
        Args:
            daxian_result: 大限分析结果
            
        Returns:
            建议文本
        """
        parts = []
        
        # 四化叠用
        overlaps = daxian_result.get("sihua_overlaps", [])
        for ov in overlaps:
            if ov["type"] == "叠忌":
                parts.append(f"【注意】{ov['star']}化忌重叠，{ov['effect']}。此限需谨慎。")
            elif ov["type"] == "叠禄":
                parts.append(f"【机遇】{ov['star']}化禄重叠，{ov['effect']}。可把握机会。")
        
        # 冲克
        clashes = daxian_result.get("hua_clashes", [])
        if clashes:
            parts.append("【健康】化忌冲原局病点，此限需特别注意身体健康，宜体检。")
        
        return "\n".join(parts) if parts else "此大限整体平顺。"
    
    @staticmethod
    def generate_liunian_warning(liunian_result: Dict) -> str:
        """
        生成流年预警
        
        Args:
            liunian_result: 流年分析结果
            
        Returns:
            预警文本
        """
        parts = []
        
        # 凶格
        xiongge = liunian_result.get("xiongge_records", [])
        for xg in xiongge:
            if xg["severity"] == "极高":
                parts.append(f"【重大预警】{xg['description']}，今年务必谨慎，避免风险。")
            elif xg["severity"] == "高":
                parts.append(f"【预警】{xg['description']}，今年需注意。")
        
        # 小限
        xu_sui = liunian_result.get("xu_sui", 0)
        xiaoxian = liunian_result.get("xiao_xian_palace", ("", 0))
        parts.append(f"今年{xu_sui}岁，小限在{xiaoxian[0]}宫。")
        
        return "\n".join(parts) if parts else f"今年{xu_sui}岁，流年整体平顺。"
    
    @staticmethod
    def generate_jiming_advice(jiming_result: Dict) -> str:
        """
        生成改运建议
        
        Args:
            jiming_result: 逢凶化吉分析结果
            
        Returns:
            建议文本
        """
        parts = []
        
        # 吉利方位
        lucky_dirs = jiming_result.get("lucky_directions", [])
        if lucky_dirs:
            best = lucky_dirs[0]
            parts.append(f"【发展方位】优先向{best['direction']}方向发展，可增强运势。")
        
        # 规避方位
        avoid_dirs = jiming_result.get("avoid_directions", [])
        if avoid_dirs:
            dirs = [d['direction'] for d in avoid_dirs if d['direction']]
            if dirs:
                parts.append(f"【规避方向】避免前往{', '.join(dirs)}方向，以避凶煞。")
        
        # 移星换斗
        advice_list = jiming_result.get("advice_list", [])
        for advice in advice_list:
            if advice["type"] == "移星换斗":
                parts.append(f"【化解方案】{advice['title']}：{advice['description']}")
        
        return "\n".join(parts) if parts else "暂无特别改运建议。"
    
    @staticmethod
    def generate_full_report(natal: Dict, daxian: Dict, liunian: Dict, 
                            jiming: Dict) -> str:
        """
        生成完整分析报告
        
        Returns:
            完整报告文本
        """
        sections = [
            "=== 紫微斗数命盘分析报告 ===\n",
            "【本命格局】",
            TextGenerator.generate_natal_summary(natal.get("focal_analysis", {})),
            "\n【大限运势】",
            TextGenerator.generate_daxian_advice(daxian),
            "\n【流年预警】",
            TextGenerator.generate_liunian_warning(liunian),
            "\n【改运建议】",
            TextGenerator.generate_jiming_advice(jiming),
            "\n=== 报告结束 ==="
        ]
        
        return "\n".join(sections)


if __name__ == "__main__":
    # 测试
    sample_natal = {"focal_analysis": {"bingdian": [], "yaodian": []}}
    sample_daxian = {"sihua_overlaps": [], "hua_clashes": []}
    sample_liunian = {"xiongge_records": [], "xu_sui": 37, "xiao_xian_palace": ("子", 0)}
    sample_jiming = {"lucky_directions": [{"direction": "北"}], "avoid_directions": [], "advice_list": []}
    
    report = TextGenerator.generate_full_report(sample_natal, sample_daxian, sample_liunian, sample_jiming)
    print(report)
