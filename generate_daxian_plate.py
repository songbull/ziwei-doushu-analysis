#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成大限命盘（txt格式）
"""

import sys

sys.path.insert(0, "src")

from ziwei_calculator import ZiweiCalculator

calc = ZiweiCalculator()

# 生成本命盘
result = calc.calculate(
    solar_year=1985,
    solar_month=8,
    solar_day=12,
    lunar_month=6,
    lunar_day=26,
    birth_time="戌",
    gender="男",
)

# 准备输出内容
output_lines = []
output_lines.append("# 大限命盘生成")
output_lines.append("")
output_lines.append("## 基本信息")
output_lines.append(f"- **阳历**：{result['birth_info']['公历']}")
output_lines.append(f"- **阴历**：{result['birth_info']['农历']}")
output_lines.append(
    f"- **命宫**：{result['命宫地支']}（{result['命宫天干']}{result['命宫地支']}）"
)
output_lines.append(f"- **身宫**：{result['身宫地支']}")
output_lines.append(f"- **五行局**：{result['wuxing_ju']}")

# 获取大限信息
daxian_info = result["大限"]
output_lines.append("")
output_lines.append("## 大限信息")
output_lines.append(f"- **运行方向**：{daxian_info['运行方向']}")
output_lines.append(f"- **起限年龄**：{daxian_info['起限年龄']}岁")
output_lines.append(f"- **性别年干组合**：{daxian_info['性别年干组合']}")

output_lines.append("")
output_lines.append("## 十二大限分布")
for daxian in daxian_info["大限分布"]:
    output_lines.append(
        f"- **{daxian['序号']}. {daxian['年龄区间']}**：{daxian['大限天干']}{daxian['地支']}（{daxian['宫位']}）"
    )
    output_lines.append(f"  - 大限四化：{daxian['大限四化']}")

# 生成每个大限的宫位图
output_lines.append("")
output_lines.append("## 大限宫位星曜分布")

for daxian in daxian_info["大限分布"]:
    output_lines.append("")
    output_lines.append(
        f"### 第{daxian['序号']}大限：{daxian['年龄区间']} - {daxian['大限天干']}{daxian['地支']}（{daxian['宫位']}）"
    )
    output_lines.append("")

    # 生成大限宫位图
    daxian_palace_map = calc.generate_daxian_palace_map(
        result["palaces"], daxian["序号"], daxian["大限天干"]
    )

    # 显示每个宫位的大限星曜
    for palace_name, palace_info in daxian_palace_map.items():
        if palace_info["大限星曜"]:
            output_lines.append(f"#### {palace_name}（{palace_info['地支']}）")
            output_lines.append("")
            output_lines.append(f"- **星曜**：{palace_info['星曜']}")

            # 添加星曜亮度
            star_details = []
            for star in palace_info["星曜"]:
                # 移除四化后缀
                base_star = star.split("【")[0] if "【" in star else star
                try:
                    brightness = calc.get_star_brightness(
                        base_star, palace_info["地支"]
                    )
                    star_details.append(f"{star}({brightness})")
                except KeyError:
                    # 如果亮度数据不存在，跳过该星
                    star_details.append(f"{star}(未知)")
            output_lines.append(f"- **星曜亮度**：{star_details}")

            # 添加星曜分类
            categories = {}
            for star in palace_info["星曜"]:
                # 移除四化后缀
                base_star = star.split("【")[0] if "【" in star else star
                # 分类主星
                if base_star in calc.FOURTEEN_MAIN_STARS:
                    if "十四主星" not in categories:
                        categories["十四主星"] = []
                    categories["十四主星"].append(star)
                    continue
                # 分类匹配
                for cat_name, cat_stars in calc.STAR_CATEGORIES.items():
                    if star in cat_stars:
                        if cat_name not in categories:
                            categories[cat_name] = []
                        categories[cat_name].append(star)
                        break
            if categories:
                output_lines.append(f"  星曜分类：{categories}")

            output_lines.append(f"- **大限星曜**：{palace_info['大限星曜']}")
            if palace_info["大限四化"]:
                output_lines.append(f"- **大限四化**：{palace_info['大限四化']}")
            output_lines.append("")

output_lines.append("")
output_lines.append("---")
output_lines.append("")
output_lines.append("**大限命盘生成完成**")

# 写入 md 文件
output_file = "outputs/1985_male_8_12_daxian_plate.md"
with open(output_file, "w", encoding="utf-8") as f:
    f.write("\n".join(output_lines))

print(f"✅ 大限命盘已生成：{output_file}")
