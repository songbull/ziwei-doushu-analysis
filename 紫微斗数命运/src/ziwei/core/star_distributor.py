# -*- coding: utf-8 -*-
"""星曜分布器

统一处理所有星曜的位置计算和分布逻辑。
替代 ziwei_calculator.py 中的硬编码分布方法。
"""

from typing import Dict, Any
from ..config.star_positions import (
    get_star_dizhi_by_niangan,
    get_star_dizhi_by_month,
    get_star_dizhi_by_hour,
    QINGYANG_OFFSET,
    TUOLUO_OFFSET,
)
from ..constants import DIZHI_SEQUENCE


class StarDistributor:
    """星曜分布器

    负责计算和分布所有辅星的位置。
    使用配置化的位置规则，消除硬编码。
    """

    def __init__(self):
        self.dizhi = DIZHI_SEQUENCE

    def distribute_niangan_stars(
        self, year_tiangan: str, palace_map: Dict[str, Any]
    ) -> Dict[str, Any]:
        """安年干系辅星

        根据年干分布：禄存、擎羊、陀罗、天魁、天钺、天官、天福

        Args:
            year_tiangan: 年干
            palace_map: 宫位映射

        Returns:
            更新后的宫位映射
        """
        # 安禄存
        lucun_dizhi = get_star_dizhi_by_niangan("禄存", year_tiangan)
        if lucun_dizhi:
            self._add_star_to_palace(palace_map, lucun_dizhi, "禄存")

            # 安擎羊（禄存前一位，顺时针）
            qingyang_dizhi = self._get_relative_dizhi(lucun_dizhi, QINGYANG_OFFSET)
            self._add_star_to_palace(palace_map, qingyang_dizhi, "擎羊")

            # 安陀罗（禄存后一位，逆时针）
            tuoluo_dizhi = self._get_relative_dizhi(lucun_dizhi, TUOLUO_OFFSET)
            self._add_star_to_palace(palace_map, tuoluo_dizhi, "陀罗")

        # 安天魁天钺
        tiankui_dizhi = get_star_dizhi_by_niangan("天魁", year_tiangan)
        tianyue_dizhi = get_star_dizhi_by_niangan("天钺", year_tiangan)
        if tiankui_dizhi:
            self._add_star_to_palace(palace_map, tiankui_dizhi, "天魁")
        if tianyue_dizhi:
            self._add_star_to_palace(palace_map, tianyue_dizhi, "天钺")

        # 安天官
        tianguan_dizhi = get_star_dizhi_by_niangan("天官", year_tiangan)
        if tianguan_dizhi:
            self._add_star_to_palace(palace_map, tianguan_dizhi, "天官")

        # 安天福
        tianfu_dizhi = get_star_dizhi_by_niangan("天福", year_tiangan)
        if tianfu_dizhi:
            self._add_star_to_palace(palace_map, tianfu_dizhi, "天福")

        return palace_map

    def distribute_yuexi_stars(
        self, lunar_month: int, palace_map: Dict[str, Any]
    ) -> Dict[str, Any]:
        """安月系辅星

        根据月份分布：阴煞等

        Args:
            lunar_month: 农历月份（1-12）
            palace_map: 宫位映射

        Returns:
            更新后的宫位映射
        """
        # 安阴煞
        yinsha_dizhi = get_star_dizhi_by_month("阴煞", lunar_month)
        if yinsha_dizhi:
            self._add_star_to_palace(palace_map, yinsha_dizhi, "阴煞")

        return palace_map

    def distribute_shixi_stars(
        self, birth_time: str, palace_map: Dict[str, Any]
    ) -> Dict[str, Any]:
        """安时系辅星

        根据时辰分布：文昌、文曲、地空、地劫、台辅、封诰

        Args:
            birth_time: 出生时辰地支
            palace_map: 宫位映射

        Returns:
            更新后的宫位映射
        """
        # 安文昌
        wenchang_dizhi = get_star_dizhi_by_hour("文昌", birth_time)
        if wenchang_dizhi:
            self._add_star_to_palace(palace_map, wenchang_dizhi, "文昌")

        # 安文曲
        wenqu_dizhi = get_star_dizhi_by_hour("文曲", birth_time)
        if wenqu_dizhi:
            self._add_star_to_palace(palace_map, wenqu_dizhi, "文曲")

        # 安地空
        dikong_dizhi = get_star_dizhi_by_hour("地空", birth_time)
        if dikong_dizhi:
            self._add_star_to_palace(palace_map, dikong_dizhi, "地空")

        # 安地劫
        dijie_dizhi = get_star_dizhi_by_hour("地劫", birth_time)
        if dijie_dizhi:
            self._add_star_to_palace(palace_map, dijie_dizhi, "地劫")

        # 安台辅
        taifu_dizhi = get_star_dizhi_by_hour("台辅", birth_time)
        if taifu_dizhi:
            self._add_star_to_palace(palace_map, taifu_dizhi, "台辅")

        # 安封诰
        fenggao_dizhi = get_star_dizhi_by_hour("封诰", birth_time)
        if fenggao_dizhi:
            self._add_star_to_palace(palace_map, fenggao_dizhi, "封诰")

        return palace_map

    def _add_star_to_palace(
        self, palace_map: Dict[str, Any], dizhi: str, star: str
    ) -> None:
        """将星曜添加到指定地支的宫位

        Args:
            palace_map: 宫位映射
            dizhi: 地支
            star: 星曜名称
        """
        for palace_name, palace_info in palace_map.items():
            if palace_info.get("dizhi") == dizhi:
                if "stars" not in palace_info:
                    palace_info["stars"] = []
                if star not in palace_info["stars"]:
                    palace_info["stars"].append(star)
                break

    def _get_relative_dizhi(self, base_dizhi: str, offset: int) -> str:
        """获取相对位置的地支

        Args:
            base_dizhi: 基准地支
            offset: 偏移量（+为顺行，-为逆行)

        Returns:
            目标地支
        """
        base_idx = self.dizhi.index(base_dizhi)
        target_idx = (base_idx + offset) % 12
        return self.dizhi[target_idx]


def distribute_all_stars(
    year_tiangan: str, lunar_month: int, birth_time: str, palace_map: Dict[str, Any]
) -> Dict[str, Any]:
    """一次性分布所有辅星

    Args:
        year_tiangan: 年干
        lunar_month: 农历月份
        birth_time: 出生时辰
        palace_map: 宫位映射

    Returns:
        更新后的宫位映射
    """
    distributor = StarDistributor()

    # 安年干系星曜
    palace_map = distributor.distribute_niangan_stars(year_tiangan, palace_map)

    # 安月系星曜
    palace_map = distributor.distribute_yuexi_stars(lunar_month, palace_map)

    # 安时系星曜
    palace_map = distributor.distribute_shixi_stars(birth_time, palace_map)

    return palace_map
