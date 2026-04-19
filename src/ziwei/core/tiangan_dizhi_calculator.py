# -*- coding: utf-8 -*-
"""天干地支统一计算模块

此模块提供所有天干地支相关的计算函数，确保计算逻辑单一、准确。
参考《紫微斗数精成》原著规则。

基准年: 1984年 = 甲子年
"""
from typing import Tuple
from ..constants import TIANGAN_SEQUENCE, DIZHI_SEQUENCE

# 基准年定义（1984年 = 甲子年）
BASE_YEAR = 1984
BASE_TIANGAN_INDEX = 0  # 甲
BASE_DIZHI_INDEX = 0    # 子


def get_year_tiangan(year: int) -> str:
    """根据公历年份推算年干

    基准: 1984年 = 甲子年
    公式: (year - 1984) % 10，对应天干序列

    Args:
        year: 公历年份

    Returns:
        年干（甲、乙、丙、丁、戊、己、庚、辛、壬、癸）

    Examples:
        >>> get_year_tiangan(1984)
        '甲'
        >>> get_year_tiangan(1985)
        '乙'
        >>> get_year_tiangan(1990)
        '庚'
    """
    offset = (year - BASE_YEAR) % 10
    return TIANGAN_SEQUENCE[offset]


def get_year_dizhi(year: int) -> str:
    """根据公历年份推算年支（生肖）

    基准: 1984年 = 甲子年（鼠年）
    公式: (year - 1984) % 12，对应地支序列

    Args:
        year: 公历年份

    Returns:
        年支（子、丑、寅、卯、辰、巳、午、未、申、酉、戌、亥）

    Examples:
        >>> get_year_dizhi(1984)
        '子'
        >>> get_year_dizhi(1985)
        '丑'
        >>> get_year_dizhi(1990)
        '午'
    """
    offset = (year - BASE_YEAR) % 12
    return DIZHI_SEQUENCE[offset]


def get_year_ganzhi(year: int) -> Tuple[str, str]:
    """根据公历年份推算年干支

    Args:
        year: 公历年份

    Returns:
        (年干, 年支) 元组

    Examples:
        >>> get_year_ganzhi(1984)
        ('甲', '子')
        >>> get_year_ganzhi(1990)
        ('庚', '午')
    """
    return get_year_tiangan(year), get_year_dizhi(year)


def get_tiangan_index(tiangan: str) -> int:
    """获取天干在序列中的索引

    Args:
        tiangan: 天干（甲、乙、丙...）

    Returns:
        索引（0-9）

    Raises:
        ValueError: 如果天干无效
    """
    try:
        return TIANGAN_SEQUENCE.index(tiangan)
    except ValueError:
        raise ValueError(f"无效天干: {tiangan}")


def get_dizhi_index(dizhi: str) -> int:
    """获取地支在序列中的索引

    Args:
        dizhi: 地支（子、丑、寅...）

    Returns:
        索引（0-11）

    Raises:
        ValueError: 如果地支无效
    """
    try:
        return DIZHI_SEQUENCE.index(dizhi)
    except ValueError:
        raise ValueError(f"无效地支: {dizhi}")


def is_yang_tiangan(tiangan: str) -> bool:
    """判断是否为阳干

    阳干: 甲、丙、戊、庚、壬
    阴干: 乙、丁、己、辛、癸

    Args:
        tiangan: 天干

    Returns:
        True为阳干，False为阴干
    """
    return tiangan in {'甲', '丙', '戊', '庚', '壬'}


def get_nayin_wuxing(tiangan: str, dizhi: str) -> str:
    """计算纳音五行

    公式: (天干配数 + 地支配数) % 5
    天干配数: 甲乙=1, 丙丁=2, 戊己=3, 庚辛=4, 壬癸=5
    地支配数: 子午丑未=1, 寅卯申酉=2, 辰巳戌亥=3

    结果: 1=木, 2=金, 3=水, 4=火, 5=土

    Args:
        tiangan: 天干
        dizhi: 地支

    Returns:
        纳音五行（木、金、水、火、土）

    Examples:
        >>> get_nayin_wuxing('甲', '子')  # 甲子 = 海中金
        '金'
    """
    tiangan_nums = {'甲': 1, '乙': 1, '丙': 2, '丁': 2, '戊': 3,
                    '己': 3, '庚': 4, '辛': 4, '壬': 5, '癸': 5}
    dizhi_nums = {'子': 1, '丑': 1, '午': 1, '未': 1,
                  '寅': 2, '卯': 2, '申': 2, '酉': 2,
                  '辰': 3, '巳': 3, '戌': 3, '亥': 3}

    tg_num = tiangan_nums.get(tiangan, 1)
    dz_num = dizhi_nums.get(dizhi, 1)

    result = (tg_num + dz_num) % 5
    if result == 0:
        result = 5

    nayin_map = {1: '木', 2: '金', 3: '水', 4: '火', 5: '土'}
    return nayin_map[result]


def get_nayin_name(tiangan: str, dizhi: str) -> str:
    """获取纳音名称（如海中金、炉中火等）

    Args:
        tiangan: 天干
        dizhi: 地支

    Returns:
        纳音名称（如"海中金"）
    """
    # 60甲子纳音表
    nayin_table = {
        ('甲', '子'): '海中金', ('乙', '丑'): '海中金',
        ('丙', '寅'): '炉中火', ('丁', '卯'): '炉中火',
        ('戊', '辰'): '大林木', ('己', '巳'): '大林木',
        ('庚', '午'): '路旁土', ('辛', '未'): '路旁土',
        ('壬', '申'): '剑锋金', ('癸', '酉'): '剑锋金',
        ('甲', '戌'): '山头火', ('乙', '亥'): '山头火',
        ('丙', '子'): '涧下水', ('丁', '丑'): '涧下水',
        ('戊', '寅'): '城头土', ('己', '卯'): '城头土',
        ('庚', '辰'): '白腊金', ('辛', '巳'): '白腊金',
        ('壬', '午'): '杨柳木', ('癸', '未'): '杨柳木',
        ('甲', '申'): '泉中水', ('乙', '酉'): '泉中水',
        ('丙', '戌'): '屋上土', ('丁', '亥'): '屋上土',
        ('戊', '子'): '霹雳火', ('己', '丑'): '霹雳火',
        ('庚', '寅'): '松柏木', ('辛', '卯'): '松柏木',
        ('壬', '辰'): '长流水', ('癸', '巳'): '长流水',
        ('甲', '午'): '沙中金', ('乙', '未'): '沙中金',
        ('丙', '申'): '山下火', ('丁', '酉'): '山下火',
        ('戊', '戌'): '平地木', ('己', '亥'): '平地木',
        ('庚', '子'): '壁上土', ('辛', '丑'): '壁上土',
        ('壬', '寅'): '金箔金', ('癸', '卯'): '金箔金',
        ('甲', '辰'): '覆灯火', ('乙', '巳'): '覆灯火',
        ('丙', '午'): '天河水', ('丁', '未'): '天河水',
        ('戊', '申'): '大驿土', ('己', '酉'): '大驿土',
        ('庚', '戌'): '钗钏金', ('辛', '亥'): '钗钏金',
        ('壬', '子'): '桑柘木', ('癸', '丑'): '桑柘木',
        ('甲', '寅'): '大溪水', ('乙', '卯'): '大溪水',
        ('丙', '辰'): '沙中土', ('丁', '巳'): '沙中土',
        ('戊', '午'): '天上火', ('己', '未'): '天上火',
        ('庚', '申'): '石榴木', ('辛', '酉'): '石榴木',
        ('壬', '戌'): '大海水', ('癸', '亥'): '大海水',
    }
    return nayin_table.get((tiangan, dizhi), '未知')
