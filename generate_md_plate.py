#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成Markdown格式命盘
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

# 生成Markdown
md_lines = []
md_lines.append("# 1985年男性紫微斗数命盘")
md_lines.append("")
md_lines.append("## 基本信息")
md_lines.append(f"- **公历**：{result['birth_info']['公历']}")
md_lines.append(f"- **农历**：{result['birth_info']['农历']}  {result['birth_info']['时辰']}")
md_lines.append(f"- **命宫**：{result['命宫地支']}（{result['命宫天干']}{result['命宫地支']}）")
md_lines.append(f"- **身宫**：{result['身宫地支']}")
md_lines.append(f"- **五行局**：{result['wuxing_ju']}")
md_lines.append(f"- **紫微星**：{result['ziwei_position']}宫")
md_lines.append(f"- **天府星**：{result['tianfu_position']}宫")
md_lines.append(f"- **格局**：{result['pattern']['name']}（{result['pattern']['level']}，{result['pattern']['score']}/10）")
md_lines.append("")

md_lines.append("## 十二宫位星曜")
md_lines.append("")
for palace_name, info in result["palaces"].items():
    stars = info["星曜"]
    md_lines.append(f"### {info['天干']}{info['地支']} {palace_name}")
    md_lines.append(f"**星曜（{len(stars)}个）**：{', '.join(stars)}")
    md_lines.append("")

md_lines.append("## 大限信息")
md_lines.append("")
daxian = result["大限"]
md_lines.append(f"- **运行方向**：{daxian['运行方向']}")
md_lines.append(f"- **起限年龄**：{daxian['起限年龄']}岁")
md_lines.append(f"- **性别年干组合**：{daxian['性别年干组合']}")
md_lines.append("")
md_lines.append("### 大限分布")
md_lines.append("")
for dx in daxian['大限分布']:
    md_lines.append(f"**{dx['序号']}. {dx['年龄区间']}**：{dx['大限天干']}{dx['地支']}（{dx['宫位']}）")
    hua_str = ', '.join([f"{k}{v}" for k, v in dx['大限四化'].items()])
    md_lines.append(f"- 大限四化：{hua_str}")
    md_lines.append("")

md_lines.append("## 四化星")
md_lines.append("")
hua = result["hua"]
for star, hua_type in hua.items():
    md_lines.append(f"- {star}{hua_type}")
md_lines.append("")

# 写入文件
md_content = '\n'.join(md_lines)
output_file = "outputs/1985_male_8_12_plate.md"
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(md_content)

print(f"✅ Markdown命盘已生成：{output_file}")
