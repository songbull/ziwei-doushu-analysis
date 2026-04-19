#!/usr/bin/env python3
"""简单测试 ziwei_calculator.py 核心功能"""

import sys
sys.path.insert(0, '/Users/bullsong/Desktop/紫微斗数分析（全球版）/src')

from ziwei_calculator import ZiweiCalculator

def test_basic_calculation():
    """测试基本排盘功能"""
    print("=" * 60)
    print("测试 ziwei_calculator.py 基本功能")
    print("=" * 60)

    calc = ZiweiCalculator()

    # 测试1: 基本命盘生成
    print("\n1. 测试命盘生成 (1990年6月15日12时)")
    try:
        plate = calc.generate_plate(1990, 6, 15, 12, is_lunar=False)
        print(f"   命宫: {plate.ming_gong}")
        print(f"   身宫: {plate.shen_gong}")
        print(f"   年柱: {plate.ganzhi_year}")
        print(f"   月柱: {plate.ganzhi_month}")
        print(f"   日柱: {plate.ganzhi_day}")
        print(f"   时柱: {plate.ganzhi_hour}")
        print(f"   ✅ 命盘生成成功")
    except Exception as e:
        print(f"   ❌ 命盘生成失败: {e}")
        return False

    # 测试2: 直接调用 calculate
    print("\n2. 测试 calculate 方法")
    try:
        result = calc.calculate(
            solar_year=1990,
            solar_month=6,
            solar_day=15,
            lunar_month=5,  # 农历五月
            lunar_day=23,
            birth_time="午",
            gender="男"
        )
        print(f"   命宫地支: {result.get('命宫地支')}")
        print(f"   身宫地支: {result.get('身宫地支')}")
        print(f"   五行局: {result.get('wuxing_ju')}")
        print(f"   紫微位置: {result.get('ziwei_position')}")
        print(f"   天府位置: {result.get('tianfu_position')}")
        print(f"   ✅ calculate 方法正常")
    except Exception as e:
        print(f"   ❌ calculate 方法失败: {e}")
        import traceback
        traceback.print_exc()
        return False

    # 测试3: 验证星曜亮度查询
    print("\n3. 测试星曜亮度查询")
    try:
        brightness = calc.get_star_brightness("紫微", "午")
        score = calc.get_star_brightness_score(brightness)
        print(f"   紫微在午: {brightness} (分数: {score})")
        print(f"   ✅ 亮度查询正常")
    except Exception as e:
        print(f"   ❌ 亮度查询失败: {e}")
        return False

    # 测试4: 验证命盘宫位结构
    print("\n4. 验证命盘宫位结构")
    try:
        palaces = result.get('palaces', {})
        if palaces:
            print(f"   宫位数量: {len(palaces)}")
            # 显示第一个宫位的内容
            first_palace = list(palaces.values())[0]
            print(f"   示例宫位: {first_palace.get('name')} ({first_palace.get('dizhi')})")
            stars = first_palace.get('stars', [])
            print(f"   星曜数量: {len(stars)}")
            if stars:
                print(f"   示例星曜: {', '.join(stars[:3])}")
        print(f"   ✅ 宫位结构正常")
    except Exception as e:
        print(f"   ❌ 宫位结构检查失败: {e}")
        return False

    print("\n" + "=" * 60)
    print("✅ 所有基础测试通过!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    success = test_basic_calculation()
    sys.exit(0 if success else 1)
