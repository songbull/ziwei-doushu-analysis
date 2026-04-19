#!/usr/bin/env python3
"""检查数据结构兼容性"""

import sys
sys.path.insert(0, '/Users/bullsong/Desktop/紫微斗数分析（全球版）/src')

from ziwei_calculator import ZiweiCalculator

def check_data_structure():
    calc = ZiweiCalculator()

    # generate_plate 返回的数据结构
    print("=== generate_plate 返回的数据结构 ===")
    plate = calc.generate_plate(1990, 6, 15, 12, is_lunar=False)
    print(f"ming_gong: {plate.ming_gong}")
    print(f"shen_gong: {plate.shen_gong}")
    print(f"raw_plate_data keys: {plate.raw_plate_data.keys()}")

    if 'palaces' in plate.raw_plate_data:
        palaces = plate.raw_plate_data['palaces']
        print(f"\npalaces 类型: {type(palaces)}")
        print(f"palaces 长度: {len(palaces)}")

        # 查看第一个宫位的结构
        if isinstance(palaces, dict):
            first_key = list(palaces.keys())[0]
            first_palace = palaces[first_key]
            print(f"\n第一个宫位的 key: {first_key}")
            print(f"第一个宫位的字段: {first_palace.keys()}")
            for k, v in first_palace.items():
                print(f"  {k}: {v}")

    # calculate 返回的数据结构
    print("\n=== calculate 返回的数据结构 ===")
    result = calc.calculate(
        solar_year=1990, solar_month=6, solar_day=15,
        lunar_month=5, lunar_day=23, birth_time="午", gender="男"
    )
    palaces2 = result.get('palaces', {})
    print(f"palaces 类型: {type(palaces2)}")
    print(f"palaces 长度: {len(palaces2)}")

    if palaces2:
        first_key2 = list(palaces2.keys())[0]
        first_palace2 = palaces2[first_key2]
        print(f"\n第一个宫位的 key: {first_key2}")
        print(f"第一个宫位的字段: {first_palace2.keys()}")
        for k, v in first_palace2.items():
            print(f"  {k}: {v}")

    # 检查 generate_liunian_palace_map 的问题
    print("\n=== 检查 generate_liunian_palace_map 调用 ===")
    try:
        # 构造模拟的 base_palace_map
        base_map = {
            'birth_month': 6,
            'birth_shichen': '午',
            'ming_gong_dizhi': plate.ming_gong,
            'raw_data': plate,
        }
        # 添加宫位
        if 'palaces' in plate.raw_plate_data:
            for k, v in plate.raw_plate_data['palaces'].items():
                base_map[k] = v

        print(f"base_map keys: {base_map.keys()}")
        print(f"base_map['命宫'] type: {type(base_map.get('命宫'))}")

        # 尝试调用
        liunian = calc.generate_liunian_palace_map(base_map, 2026)
        print(f"✅ generate_liunian_palace_map 成功")
    except Exception as e:
        print(f"❌ generate_liunian_palace_map 失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_data_structure()
