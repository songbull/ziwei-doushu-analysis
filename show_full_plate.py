#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
显示完整命盘
"""

import sys

sys.path.insert(0, "src")

from ziwei_calculator import ZiweiCalculator

calc = ZiweiCalculator()

# 1985年男性命盘
result = calc.calculate(
    solar_year=1985,
    solar_month=8,
    solar_day=12,
    lunar_month=6,
    lunar_day=26,
    birth_time="戌",
    gender="男",
)

print("=" * 80)
print("1985年男性完整命盘")
print("=" * 80)

print(f"\n【基本信息】")
print(f"公历：{result['birth_info']['公历']}")
print(f"农历：{result['birth_info']['农历']}  {result['birth_info']['时辰']}")
print(f"命宫：{result['命宫地支']}（{result['命宫天干']}{result['命宫地支']}）")
print(f"身宫：{result['身宫地支']}")
print(f"五行局：{result['wuxing_ju']}")
print(f"紫微星：{result['ziwei_position']}宫")
print(f"天府星：{result['tianfu_position']}宫")
print(
    f"格局：{result['pattern']['name']}（{result['pattern']['level']}，{result['pattern']['score']}/10）"
)

print(f"\n【十二宫位星曜】")
for palace_name, info in result["palaces"].items():
    stars = info["星曜"]
    print(f"\n{info['天干']}{info['地支']}  {palace_name}：")
    print(f"  星曜（{len(stars)}个）：{', '.join(stars)}")

print(f"\n【大限信息】")
daxian = result["大限"]
print(f"运行方向：{daxian['运行方向']}")
print(f"起限年龄：{daxian['起限年龄']}岁")
print(f"性别年干组合：{daxian['性别年干组合']}")
print(f"\n大限分布：")
for dx in daxian["大限分布"]:
    print(
        f"  {dx['序号']}. {dx['年龄区间']}：{dx['大限天干']}{dx['地支']}（{dx['宫位']}）"
    )
    print(f"     大限四化：{dx['大限四化']}")

print(f"\n【四化星】")
hua = result["hua"]
print(f"四化数据：{hua}")

print("\n" + "=" * 80)
