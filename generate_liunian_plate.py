#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成流年命盘（txt格式）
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

# 流年年份
liu_nian_year = 2026

# 准备输出内容
output_lines = []
output_lines.append("# 流年命盘生成")
output_lines.append("")
output_lines.append("## 基本信息")
output_lines.append(f"- **阳历**：{result['birth_info']['公历']}")
output_lines.append(f"- **阴历**：{result['birth_info']['农历']}")
output_lines.append(
    f"- **命宫**：{result['命宫地支']}（{result['命宫天干']}{result['命宫地支']}）"
)
output_lines.append(f"- **身宫**：{result['身宫地支']}")
output_lines.append(f"- **五行局**：{result['wuxing_ju']}")

# 计算流年星曜位置
liunian_stars = calc.calculate_liunian_star_positions(liu_nian_year)

output_lines.append("")
output_lines.append("## 流年信息")
output_lines.append(f"- **流年**：{liu_nian_year}年（{liunian_stars['流年干支']}）")
output_lines.append(f"- **流年天干**：{liunian_stars['流年天干']}")
output_lines.append(f"- **流年地支**：{liunian_stars['流年地支']}")
output_lines.append(f"- **流年四化**：{liunian_stars['流年四化']}")
output_lines.append(f"- **流年禄存**：{liunian_stars['流年禄存']}")
output_lines.append(f"- **流年天马**：{liunian_stars['流年天马']}")
output_lines.append(f"- **流年擎羊**：{liunian_stars['流年擎羊']}")
output_lines.append(f"- **流年陀罗**：{liunian_stars['流年陀罗']}")

# 生成流年宫位图
liunian_palace_map = calc.generate_liunian_palace_map(result["palaces"], liu_nian_year)

output_lines.append("")
output_lines.append("## 流年宫位星曜分布")
output_lines.append("")

# 显示每个宫位的流年星曜
for palace_name, palace_info in liunian_palace_map.items():
    output_lines.append(f"### {palace_name}（{palace_info['地支']}）")
    output_lines.append("")
    output_lines.append(f"- **星曜**：{palace_info['星曜']}")

    # 添加星曜亮度
    star_details = []
    for star in palace_info["星曜"]:
        # 移除四化后缀
        base_star = star.split("【")[0] if "【" in star else star
        try:
            brightness = calc.get_star_brightness(base_star, palace_info["地支"])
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
        # 分类匹配（包括流年星曜的细分分类）
        categorized = False
        for cat_name, cat_stars in calc.STAR_CATEGORIES.items():
            if star in cat_stars:
                if cat_name not in categories:
                    categories[cat_name] = []
                categories[cat_name].append(star)
                categorized = True
                break
        # 检查是否为流年星（未匹配到具体分类的流年星曜）
        if not categorized and "(流)" in star:
            if "流年星曜" not in categories:
                categories["流年星曜"] = []
            categories["流年星曜"].append(star)
            categorized = True
        # 未分类的星曜
        if not categorized:
            if "其他" not in categories:
                categories["其他"] = []
            categories["其他"].append(star)
    if categories:
        output_lines.append(f"- **星曜分类**：{categories}")

    if palace_info["流年星曜"]:
        output_lines.append(f"- **流年星曜**：{palace_info['流年星曜']}")
    if palace_info["流年四化"]:
        output_lines.append(f"- **流年四化**：{palace_info['流年四化']}")
    output_lines.append("")

output_lines.append("")
output_lines.append("---")
output_lines.append("")
output_lines.append("**流年命盘生成完成**")

# 写入 md 文件
output_file = f"outputs/1985_male_8_12_liunian_{liu_nian_year}_plate.md"
with open(output_file, "w", encoding="utf-8") as f:
    f.write("\n".join(output_lines))

print(f"✅ 流年命盘已生成：{output_file}")
