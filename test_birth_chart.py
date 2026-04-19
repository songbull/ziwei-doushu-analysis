#!/usr/bin/env python3
"""
测试命例：男命
阳历：1985年8月12日戌时
阴历：乙丑年六月二十六日戌时
"""

import sys

sys.path.insert(0, "/Users/bullsong/Desktop/紫微斗数分析（全球版）/src")

from ziwei_calculator import ZiweiCalculator


def test_birth_chart():
    calc = ZiweiCalculator()

    print("=" * 70)
    print("命例测试：男命 阳历1985年8月12日戌时")
    print("=" * 70)

    # 使用 generate_plate 方法（阳历）
    print("\n【方式1】使用 generate_plate（阳历输入）")
    plate = calc.generate_plate(1985, 8, 12, 20, is_lunar=False)  # 戌时 = 20点

    print(f"\n公历：{plate.year}年{plate.month}月{plate.day}日 {plate.hour}时")
    print(f"农历：{plate.lunar_year}年{plate.lunar_month}月{plate.lunar_day}日")
    print(
        f"四柱：{plate.ganzhi_year} {plate.ganzhi_month} {plate.ganzhi_day} {plate.ganzhi_hour}"
    )
    print(f"命宫：{plate.ming_gong}")
    print(f"身宫：{plate.shen_gong}")
    print(f"出生时辰支：{plate.birth_time_branch}")

    # 使用 calculate 方法
    print("\n" + "=" * 70)
    print("【方式2】使用 calculate（手动指定农历）")
    print("=" * 70)

    result = calc.calculate(
        solar_year=1985,
        solar_month=8,
        solar_day=12,
        lunar_month=6,  # 农历六月
        lunar_day=26,  # 农历二十六
        birth_time="戌",  # 戌时
        gender="男",
    )

    print(f"\n命宫地支：{result.get('命宫地支')}")
    print(f"身宫地支：{result.get('身宫地支')}")
    print(f"五行局：{result.get('wuxing_ju')}")
    print(f"命宫天干：{result.get('命宫天干')}")
    print(f"紫微位置：{result.get('ziwei_position')}")
    print(f"天府位置：{result.get('tianfu_position')}")

    # 打印四柱
    sizhu = result.get("birth_info", {}).get("四柱", {})
    print(f"\n四柱（紫微斗数版）：")
    for key, value in sizhu.items():
        print(f"  {key}：{value}")

    # 打印十二宫星曜分布
    print("\n" + "=" * 70)
    print("【十二宫星曜分布】")
    print("=" * 70)

    palaces = result.get("palaces", {})
    for palace_name, info in palaces.items():
        dizhi = info.get("地支", "")
        tiangan = info.get("天干", "")
        stars = info.get("星曜", [])
        is_shen_gong = info.get("身宫", False)

        # 标记身宫
        marker = " 【身宫】" if is_shen_gong else ""

        print(f"\n{palace_name}（{tiangan}{dizhi}）{marker}")

        # 分类显示星曜
        categories = info.get("星曜分类", {})
        for cat_name, cat_stars in categories.items():
            if cat_stars:
                print(f"  {cat_name}：{', '.join(cat_stars)}")

    # 四化
    print("\n" + "=" * 70)
    print("【四化】")
    print("=" * 70)
    hua = result.get("hua", {})
    for star, hua_type in hua.items():
        print(f"  {star}：{hua_type}")

    # 格局
    print("\n" + "=" * 70)
    print("【格局】")
    print("=" * 70)
    pattern = result.get("pattern", {})
    if pattern:
        print(f"  主格局：{pattern.get('主格局', '无')}")
        print(f"  辅格局：{', '.join(pattern.get('辅格局', []))}")
    else:
        print("  未识别特殊格局")

    # 大限
    print("\n" + "=" * 70)
    print("【大限分布】")
    print("=" * 70)
    daxian = result.get("大限", [])
    if isinstance(daxian, list):
        for dx in daxian[:6]:  # 显示前6个大限
            print(
                f"  {dx.get('大限')}：{dx.get('年龄')} {dx.get('宫位')}（{dx.get('天干')}）"
            )
    elif isinstance(daxian, dict):
        for key, value in list(daxian.items())[:6]:
            print(f"  {key}：{value}")
    else:
        print(f"  大限数据类型：{type(daxian)}")
        print(f"  内容：{daxian}")

    print("\n" + "=" * 70)
    print("✅ 命盘排盘完成！")
    print("=" * 70)


if __name__ == "__main__":
    test_birth_chart()
