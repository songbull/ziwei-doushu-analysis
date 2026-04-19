"""
命盘数据适配器

将原始 raw_plate_data 转换为标准 PlateData 格式
"""

from typing import Dict, Any

from ziwei.new_workflow.models.dto import PlateData, PalaceInfo


class PlateDataAdapter:
    """命盘数据适配器"""
    
    @staticmethod
    def adapt(raw_data: Dict[str, Any]) -> PlateData:
        """
        适配原始数据为标准 PlateData
        
        Args:
            raw_data: 原始命盘数据
            
        Returns:
            标准 PlateData 对象
        """
        # 解析宫位
        palaces = {}
        if 'palaces' in raw_data:
            for name, info in raw_data['palaces'].items():
                palaces[name] = PalaceInfo(
                    name=name,
                    dizhi=info.get('地支', ''),
                    tiangan=info.get('天干'),
                    main_stars=info.get('主星', []),
                    auxiliary_stars=info.get('辅星', []),
                    sha_stars=info.get('煞星', []),
                    all_stars=info.get('星曜', []),
                    brightness=info.get('亮度', '')
                )
        
        # 获取大限信息
        daxian_info = raw_data.get('大限', {})
        
        return PlateData(
            birth_info=raw_data.get('birth_info', {}),
            ming_gong_dizhi=raw_data.get('命宫地支', ''),
            shen_gong_dizhi=raw_data.get('身宫地支', ''),
            ganzhi_year=raw_data.get('年柱', ''),
            ganzhi_month=raw_data.get('月柱', ''),
            ganzhi_day=raw_data.get('日柱', ''),
            ganzhi_hour=raw_data.get('时柱', ''),
            wuxing_ju=raw_data.get('wuxing_ju', raw_data.get('五行局', '')),
            yinyang=raw_data.get('阴阳', ''),
            daxian_direction=daxian_info.get('运行方向', ''),
            daxian_start_age=daxian_info.get('起限年龄', 0),
            palaces=palaces
        )
    
    @staticmethod
    def extract_palace_info(plate_data: PlateData, palace_name: str) -> Dict[str, Any]:
        """
        提取指定宫位信息
        
        Args:
            plate_data: 命盘数据
            palace_name: 宫位名称
            
        Returns:
            宫位信息字典
        """
        palace = plate_data.palaces.get(palace_name)
        if not palace:
            return {}
        
        return {
            'name': palace.name,
            'dizhi': palace.dizhi,
            'tiangan': palace.tiangan,
            'main_stars': palace.main_stars,
            'sha_stars': palace.sha_stars,
            'brightness': palace.brightness,
        }
