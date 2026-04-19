#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查命盘星曜完整性
"""

import sys
sys.path.insert(0, 'src')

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

print("=" * 60)
print("1985年男性命盘 - 所有星曜")
print("=" * 60)

for palace_name, info in result["palaces"].items():
    stars = info["星曜"]
    print(f"\n{info['天干']}{info['地支']}  {palace_name}：")
    print(f"  星曜数量：{len(stars)}")
    print(f"  所有星曜：{', '.join(stars)}")
    
    # 分类显示
    main_stars = [s for s in stars if any(x in s for x in ["紫微", "天机", "太阳", "武曲", "天同", "廉贞", "天府", "太阴", "贪狼", "巨门", "天相", "天梁", "七杀", "破军"])]
    lucky_stars = [s for s in stars if any(x in s for x in ["禄存", "天魁", "天钺", "文昌", "文曲", "左辅", "右弼", "恩光", "天官", "天福"])]
    sha_stars = [s for s in stars if any(x in s for x in ["擎羊", "陀罗", "火星", "铃星", "地空", "地劫", "阴煞"])]
    hua_stars = [s for s in stars if "化" in s]
    other_stars = [s for s in stars if s not in main_stars + lucky_stars + sha_stars + hua_stars]
    
    if main_stars:
        print(f"  主星：{', '.join(main_stars)}")
    if lucky_stars:
        print(f"  吉星：{', '.join(lucky_stars)}")
    if sha_stars:
        print(f"  煞星：{', '.join(sha_stars)}")
    if hua_stars:
        print(f"  四化：{', '.join(hua_stars)}")
    if other_stars:
        print(f"  其他：{', '.join(other_stars)}")

print("\n" + "=" * 60)
print("星曜统计")
print("=" * 60)
total_stars = set()
for palace_info in result["palaces"].values():
    total_stars.update(palace_info["星曜"])

print(f"命盘中总共有 {len(total_stars)} 种不同的星曜")
print(f"所有星曜：{sorted(total_stars)}")
