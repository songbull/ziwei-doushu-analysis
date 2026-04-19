#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成完整紫微斗数分析报告
男命 | 阳历：1985年8月12日戌时 | 阴历：乙丑年六月廿六日戌时
"""

import sys

sys.path.insert(0, "src")

from ziwei_calculator import ZiweiCalculator

calc = ZiweiCalculator()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成完整紫微斗数分析报告
用法: python generate_full_report.py <年> <月> <日> <时> <性别>
示例: python generate_full_report.py 1990 3 25 8 女
"""

import sys

sys.path.insert(0, "src")

from ziwei_calculator import ZiweiCalculator

if len(sys.argv) != 6:
    print("用法: python generate_full_report.py <年> <月> <日> <时(24h)> <性别>")
    print("示例: python generate_full_report.py 1990 3 25 8 女")
    sys.exit(1)

year = int(sys.argv[1])
month = int(sys.argv[2])
day = int(sys.argv[3])
hour = int(sys.argv[4])
gender = sys.argv[5]

# 时辰转换
shichen_map = {
    0: "子", 1: "丑", 2: "丑", 3: "寅", 4: "卯", 5: "卯",
    6: "辰", 7: "辰", 8: "巳", 9: "巳", 10: "午", 11: "午",
    12: "未", 13: "未", 14: "申", 15: "申", 16: "酉", 17: "酉",
    18: "戌", 19: "戌", 20: "亥", 21: "亥", 22: "子", 23: "子"
}
birth_time = shichen_map.get(hour, "子")

calc = ZiweiCalculator()

# 计算命盘
result = calc.calculate(
    solar_year=year,
    solar_month=month,
    solar_day=day,
    birth_time=birth_time,
    gender=gender,
)

# 获取当前年份和虚岁
current_year = 2026
xu_sui = current_year - year + 1

# 生成完整分析报告
md_lines = []

# 标题
md_lines.append("# 紫微斗数完整分析报告")
md_lines.append("")
md_lines.append(f"> **{'女命' if gender=='女' else '男命'}** | 阳历：{year}年{month}月{day}日{birth_time}时")
md_lines.append("")
md_lines.append("> **分析时间**：2026年（丙午年）| **虚岁**：{}岁".format(xu_sui))
md_lines.append("")
md_lines.append("---")
md_lines.append("")

# ==================== 第一部分：命盘基本信息 ====================
md_lines.append("## 一、命盘基本信息")
md_lines.append("")
md_lines.append("| 项目 | 内容 |")
md_lines.append("|------|------|")
md_lines.append(f"| 公历生日 | 1985年8月12日 |")
md_lines.append(f"| 农历生日 | 乙丑年六月廿六日 |")
md_lines.append(f"| 出生时辰 | 戌时（19:00-21:00）|")
md_lines.append(f"| 年柱纳音 | 乙丑（海中金）|")
md_lines.append(
    f"| **命宫** | **{result['命宫地支']}宫（{result['命宫天干']}{result['命宫地支']}）** |"
)
md_lines.append(f"| 身宫 | {result['身宫地支']}宫 |")
md_lines.append(f"| 五行局 | {result['wuxing_ju']} |")
md_lines.append(f"| 紫微星 | {result['ziwei_position']}宫 |")
md_lines.append(f"| 天府星 | {result['tianfu_position']}宫 |")
md_lines.append(
    f"| **格局** | **{result['pattern']['name']}（{result['pattern']['level']}，{result['pattern']['score']}/10）** |"
)
md_lines.append(f"| 运行方向 | {result['大限']['运行方向']}运 |")
md_lines.append(f"| 起限年龄 | {result['大限']['起限年龄']}岁 |")
md_lines.append("")

# ==================== 第二部分：本命四化分析 ====================
md_lines.append("## 二、本命四化深度分析")
md_lines.append("")
md_lines.append("### 2.1 乙年生人四化总览")
md_lines.append("")
md_lines.append("| 四化 | 星曜 | 宫位 | 核心影响 |")
md_lines.append("|------|------|------|----------|")

# 获取各化星所在宫位
hua_positions = {"天机": "", "天梁": "", "紫微": "", "太阴": ""}
for palace_name, info in result["palaces"].items():
    for star in info["星曜"]:
        if star in hua_positions:
            hua_positions[star] = palace_name

md_lines.append(f"| **化禄** | 天机 | {hua_positions['天机']} | 智慧、变动、机会 |")
md_lines.append(f"| **化权** | 天梁 | {hua_positions['天梁']} | 权威、管理、支柱 |")
md_lines.append(f"| **化科** | 紫微 | {hua_positions['紫微']} | 科甲、名声、贵人 |")
md_lines.append(
    f"| **化忌** ⚠️ | 太阴 | {hua_positions['太阴']} | **感情、财务、母亲** |"
)
md_lines.append("")

md_lines.append("### 2.2 四化详解")
md_lines.append("")
md_lines.append("#### 【天机化禄】- 智慧之星得禄")
md_lines.append("")
md_lines.append("- **性质**：天机为智慧、变动、谋划之星，化禄增强其正面力量")
md_lines.append("- **影响**：")
md_lines.append("  - 思维敏捷，善于策划分析")
md_lines.append("  - 适合技术、咨询、策划、教育行业")
md_lines.append("  - 有机会因智慧而得财")
md_lines.append("- **注意**：聪明反被聪明误，需防想法多变、虎头蛇尾")
md_lines.append("")

md_lines.append("#### 【天梁化权】- 荫星得权")
md_lines.append("")
md_lines.append("- **性质**：天梁为荫星、寿星，化权增强管理权威")
md_lines.append("- **影响**：")
md_lines.append("  - 有管理才能，可掌权柄")
md_lines.append("  - 为人正直，能建立规矩制度")
md_lines.append("  - 逢凶化吉能力强，能解厄制化")
md_lines.append("- **建议**：以太梁化权化解太阴化忌的感性困扰")
md_lines.append("")

md_lines.append("#### 【紫微化科】- 帝星得科")
md_lines.append("")
md_lines.append("- **性质**：紫微为帝星，化科主名声、贵人")
md_lines.append("- **影响**：")
md_lines.append("  - 贵人运强，易得长辈提携")
md_lines.append("  - 利于求名，重视信用建设")
md_lines.append("  - 有领导气质，受人尊重")
md_lines.append("")

md_lines.append("#### 【太阴化忌】- 先天病点 ⚠️")
md_lines.append("")
md_lines.append("- **性质**：太阴为阴柔之星，主感情、财务、母亲，化忌为一生隐患")
md_lines.append("- **影响领域**：")
md_lines.append("  - **感情婚姻**：多波折，宜晚婚，需防第三者")
md_lines.append("  - **财务投资**：易判断失误，不宜投机")
md_lines.append("  - **母亲健康**：需特别关注母亲身体")
md_lines.append("  - **女性关系**：与女性缘分较薄或易生是非")
md_lines.append("- **化解之道**：")
md_lines.append("  - 以太梁化权建立理性框架")
md_lines.append("  - 以天机化禄灵活应变")
md_lines.append("  - 以紫微化科贵人相助")
md_lines.append("  - 凡事保守，现金为王")
md_lines.append("")

# ==================== 第三部分：十二宫位详解 ====================
md_lines.append("## 三、十二宫位深度解析")
md_lines.append("")


# 亮度emoji
def get_brightness_emoji(brightness):
    emoji_map = {
        "庙": "★★★",
        "旺": "★★☆",
        "得地": "★☆☆",
        "利益": "◇",
        "平和": "○",
        "不得地": "△",
        "陷": "▼",
    }
    return emoji_map.get(brightness, "")


# 宫位分析
palace_analysis = {
    "命宫": {
        "主星分析": "天同得地，主温和善良，有福气。左辅旺增强助力。",
        "煞星影响": "地劫不得地，有破财、幻想之虑，需脚踏实地。",
        "综合评价": "天同坐命为福星，一生衣食无忧，但地劫同宫需防不切实际。",
        "人生建议": "发挥天同的福气特质，但需警惕地劫带来的空想和财务风险。",
    },
    "兄弟宫": {
        "主星分析": "七杀庙旺，兄弟性格刚强独立。",
        "煞星影响": "铃星庙，兄弟可能有急躁倾向。",
        "综合评价": "兄弟缘中等，七杀庙利于兄弟独立发展，可互助但不宜过度依赖。",
        "人生建议": "尊重兄弟独立性，保持适当距离，有事可互助但不宜经济纠葛。",
    },
    "夫妻宫": {
        "主星分析": "天梁庙旺，配偶成熟稳重，可能年长或心理年龄成熟。",
        "煞星影响": "天虚平和、截空不得地，感情有虚浮不实之象。",
        "综合评价": "配偶稳重可靠，但感情生活可能平淡，需主动经营。",
        "人生建议": "珍惜配偶的稳重特质，主动增进感情交流，防第三者介入。",
    },
    "子女宫": {
        "主星分析": "廉贞不得地+天相庙，子女性格复杂，外在表现与内心不一。",
        "综合评价": "子女缘中等，需耐心教育，子女有艺术或技术天赋。",
        "人生建议": "多关注子女心理健康，培养艺术或技术特长。",
    },
    "财帛宫": {
        "主星分析": "巨门陷地，以口求财，适合律师、销售、咨询。",
        "吉星助力": "右弼得地，有贵人助财。",
        "综合评价": "财源来自口才和专业技能，但巨门陷需防口舌是非损财。",
        "人生建议": "发挥专业技能，但谨言慎行，防因言损财。",
    },
    "疾厄宫": {
        "主星分析": "贪狼得地，主肝胆、神经系统。",
        "煞星影响": "擎羊庙，防意外伤害。",
        "综合评价": "整体健康尚可，但需注意肝胆保养和意外伤害。",
        "人生建议": "定期体检，注意肝胆、神经系统，防意外外伤。",
    },
    "迁移宫": {
        "主星分析": "太阴利益+禄存庙，外出有财利。",
        "重要提示": "⚠️ 太阴化忌所在，外出发展有利但需防感情是非。",
        "综合评价": "宜外出发展，有财运，但太阴化忌需防异地感情困扰。",
        "人生建议": "可外出求财，但感情问题需谨慎处理，防异地桃花。",
    },
    "奴仆宫": {
        "主星分析": "紫微旺+天府庙，紫府同宫大贵之象。",
        "综合评价": "贵人运极强，易得有力人士帮助，朋友中多权贵。",
        "人生建议": "善交贵人，但需辨别真假朋友，保持适当距离。",
    },
    "官禄宫": {
        "主星分析": "天机不得地+地劫不得地+火星平和。",
        "煞星影响": "地劫、火星同宫，事业多变动起伏。",
        "综合评价": "事业多变，天机化禄可解部分问题，适合变动性行业。",
        "人生建议": "选择技术、策划、变动性行业，避免一成不变的工作。",
    },
    "田宅宫": {
        "主星分析": "破军庙旺，主房产变动。",
        "吉星助力": "天魁、文昌双吉星庙旺，置产运佳。",
        "综合评价": "房产运不错，但破军主变动，可能多次搬迁或换房。",
        "人生建议": "可适当投资房产，但破军主变，不宜过度集中于不动产。",
    },
    "福德宫": {
        "主星分析": "太阳陷地，精神层面易有空虚感。",
        "综合评价": "内心世界需充实，太阳陷需防精神空虚。",
        "人生建议": "培养精神寄托，可学习宗教、哲学或艺术充实内心。",
    },
    "父母宫": {
        "主星分析": "武曲庙旺，父母经济条件尚可。",
        "综合评价": "父母缘不错，武曲庙旺父母有理财能力。",
        "人生建议": "与父母保持良好关系，但太阴化忌需特别关注母亲健康。",
    },
}

palace_order = [
    "命宫",
    "兄弟宫",
    "夫妻宫",
    "子女宫",
    "财帛宫",
    "疾厄宫",
    "迁移宫",
    "奴仆宫",
    "官禄宫",
    "田宅宫",
    "福德宫",
    "父母宫",
]

for palace_name in palace_order:
    if palace_name not in result["palaces"]:
        continue

    info = result["palaces"][palace_name]
    analysis = palace_analysis.get(palace_name, {})

    md_lines.append(f"### {info['天干']}{info['地支']} {palace_name}")
    md_lines.append("")

    # 列出主星
    main_stars = []
    for star in info["星曜"]:
        if star in [
            "紫微",
            "天机",
            "太阳",
            "武曲",
            "天同",
            "廉贞",
            "天府",
            "太阴",
            "贪狼",
            "巨门",
            "天相",
            "天梁",
            "七杀",
            "破军",
        ]:
            try:
                brightness = calc.get_star_brightness(star, info["地支"])
                emoji = get_brightness_emoji(brightness)
                main_stars.append(f"{star}（{brightness}）{emoji}")
            except:
                main_stars.append(star)

    if main_stars:
        md_lines.append(f"**主星**：{', '.join(main_stars)}")
        md_lines.append("")

    # 分析内容
    for key, value in analysis.items():
        md_lines.append(f"- **{key}**：{value}")
    md_lines.append("")

# ==================== 第四部分：大限分析 ====================
md_lines.append("## 四、大限运势分析")
md_lines.append("")
md_lines.append("### 4.1 大限总览")
md_lines.append("")
md_lines.append("| 年龄 | 大限宫位 | 四化 | 运势特点 |")
md_lines.append("|------|----------|------|----------|")

# 找到当前大限
current_daxian = None
for dx in result["大限"]["大限分布"]:
    age_range = dx["年龄区间"]
    start_age = int(age_range.split("-")[0])
    end_age = int(age_range.split("-")[1].replace("岁", ""))
    if start_age <= xu_sui <= end_age:
        current_daxian = dx
        marker = "👈 **当前**"
    else:
        marker = ""

    hua_str = "、".join([f"{k}{v}" for k, v in dx["大限四化"].items()])
    md_lines.append(
        f"| {dx['年龄区间']} | {dx['大限天干']}{dx['地支']}（{dx['宫位']}）| {hua_str} | {marker} |"
    )

md_lines.append("")

# 当前大限详细分析
if current_daxian:
    md_lines.append(f"### 4.2 当前大限详解（{current_daxian['年龄区间']}）")
    md_lines.append("")
    md_lines.append(
        f"- **大限宫位**：{current_daxian['大限天干']}{current_daxian['地支']} {current_daxian['宫位']}"
    )
    md_lines.append(f"- **虚岁年龄**：{xu_sui}岁（{current_year}年）")
    md_lines.append("")
    md_lines.append("**大限四化分析**：")
    for star, hua in current_daxian["大限四化"].items():
        md_lines.append(f"- **{star}{hua}**")
    md_lines.append("")

    md_lines.append("**运势建议**：")
    md_lines.append("- 巨门化禄：以口求财，利律师、销售、咨询行业")
    md_lines.append("- 太阳化权：男性掌权，事业有发展机会")
    md_lines.append("- 文昌化忌：⚠️ 文书合同需特别注意，考试求职可能波折")
    md_lines.append("- 整体：财运有禄，但文昌忌需防文书失误")
    md_lines.append("")

# ==================== 第五部分：流年分析 ====================
md_lines.append("## 五、流年运势分析（2026丙午年）")
md_lines.append("")

md_lines.append("### 5.1 流年四化")
md_lines.append("")
md_lines.append("| 四化 | 星曜 | 影响 |")
md_lines.append("|------|------|------|")
md_lines.append("| 化禄 | 天同 | 福气、享受、人际关系改善 |")
md_lines.append("| 化权 | 天机 | 技术谋划可掌权 |")
md_lines.append("| 化科 | 文昌 | 利考试、求职、文书 |")
md_lines.append("| 化忌 ⚠️ | 廉贞 | 官非、情绪、感情需注意 |")
md_lines.append("")

md_lines.append("### 5.2 流年运势要点")
md_lines.append("")
md_lines.append("- **整体**：今年已过乙年太阴化忌之劫，压力较2025年减轻")
md_lines.append("- **事业**：天机化权利技术掌权，可积极争取发展")
md_lines.append("- **财运**：天同化禄利享受生活，不宜过度冒险投资")
md_lines.append("- **感情**：廉贞化忌需注意情绪管理，防冲动决策")
md_lines.append("- **健康**：廉贞化忌注意血液、眼部、心脏")
md_lines.append("- **注意**：⚠️ 官非口舌，遵纪守法，避免纠纷")
md_lines.append("")

md_lines.append("### 5.3 流月提示")
md_lines.append("")
md_lines.append("| 月份 | 地支 | 提示 |")
md_lines.append("|------|------|------|")
md_lines.append("| 正月 | 寅 | 寅午半合火局，开局有利 |")
md_lines.append("| 二月 | 卯 | 卯酉冲，注意变动 |")
md_lines.append("| 五月 | 午 | 午午自刑，注意情绪管理 |")
md_lines.append("| 六月 | 未 | 丑未冲，变动之月 |")
md_lines.append("| 九月 | 戌 | 戌时出生，本月注意健康 |")
md_lines.append("| 十二月 | 丑 | 丑丑伏吟，自我反思 |")
md_lines.append("")

# ==================== 第六部分：未来十年运势预览 ====================
md_lines.append("## 六、未来十年运势预览（2026-2035）")
md_lines.append("")

future_years = [
    (
        "2026",
        "丙午",
        "42",
        "天同化禄、天机化权、文昌化科、廉贞化忌",
        "压力减轻，注意官非",
    ),
    (
        "2027",
        "丁未",
        "43",
        "太阴化禄、天同化权、天机化科、巨门化忌",
        "太阴禄财运好，巨门忌防口舌",
    ),
    ("2028", "戊申", "44", "贪狼化禄、太阴化权、右弼化科、天机化忌", "偏财旺，防桃花"),
    (
        "2029",
        "己酉",
        "45",
        "武曲化禄、贪狼化权、天梁化科、文曲化忌",
        "正财佳，防文书失误",
    ),
    (
        "2030",
        "庚戌",
        "46",
        "太阳化禄、武曲化权、太阴化科、天同化忌",
        "名气上升，健康需顾",
    ),
    (
        "2031",
        "辛亥",
        "47",
        "巨门化禄、太阳化权、武曲化科、太阴化忌 ⚠️",
        "**叠忌！财务感情高危**",
    ),
    (
        "2032",
        "壬子",
        "48",
        "天梁化禄、紫微化权、左辅化科、武曲化忌",
        "天梁解厄，逢凶化吉",
    ),
    (
        "2033",
        "癸丑",
        "49",
        "破军化禄、巨门化权、太阴化科、贪狼化忌",
        "破旧立新，防桃花",
    ),
    (
        "2034",
        "甲寅",
        "50",
        "廉贞化禄、破军化权、武曲化科、太阳化忌",
        "官运亨通，注意健康",
    ),
    (
        "2035",
        "乙卯",
        "51",
        "天机化禄、天梁化权、紫微化科、太阴化忌 ⚠️",
        "**四化全叠，凡事保守**",
    ),
]

md_lines.append("| 年份 | 干支 | 虚岁 | 流年四化 | 要点 |")
md_lines.append("|------|------|------|----------|------|")
for year, ganzhi, age, sihua, note in future_years:
    md_lines.append(f"| {year} | {ganzhi} | {age} | {sihua} | {note} |")

md_lines.append("")
md_lines.append("### 重要提醒")
md_lines.append("")
md_lines.append(
    "- **⚠️ 2031辛亥年**：太阴化忌叠本命太阴忌，财务、感情、母亲健康高危，需全线防守"
)
md_lines.append("- **⚠️ 2035乙卯年**：四化全叠，与2025年类似，凡事保守")
md_lines.append("- **✅ 2027-2030年**：事业黄金期，可积极发展")
md_lines.append("")

# ==================== 第七部分：改运建议 ====================
md_lines.append("## 七、改运建议")
md_lines.append("")

md_lines.append("### 7.1 方位建议")
md_lines.append("")
md_lines.append("| 方位 | 吉凶 | 建议 |")
md_lines.append("|------|------|------|")
md_lines.append("| 东北（丑位）| 吉 | 丑年本宫，可发展 |")
md_lines.append("| 西南（申酉）| 吉 | 金局生水，利财运 |")
md_lines.append("| 南方（午位）| 凶 | 丑午相害，需避开 |")
md_lines.append("| 西南偏南（未）| 凶 | 丑未相冲，不宜 |")
md_lines.append("")

md_lines.append("### 7.2 颜色建议")
md_lines.append("")
md_lines.append("- **宜多用**：白色、金色、银色（金生水，化解太阴忌）")
md_lines.append("- **宜少用**：红色（火克金，不利财运）")
md_lines.append("- **可选**：黑色、蓝色（水性，助太阴）")
md_lines.append("")

md_lines.append("### 7.3 行业建议")
md_lines.append("")
md_lines.append("- **适合**：金融、水产、运输、旅游、技术、咨询、教育")
md_lines.append("- **不适合**：房地产、矿业（土重埋金）")
md_lines.append("")

md_lines.append("### 7.4 贵人属相")
md_lines.append("")
md_lines.append("- **天乙贵人**：子（鼠）、申（猴）")
md_lines.append("- **文昌贵人**：午（马）")
md_lines.append("- **多结交**：属鼠、属猴的朋友")
md_lines.append("")

md_lines.append("### 7.5 应对太阴化忌")
md_lines.append("")
md_lines.append("#### 财务方面")
md_lines.append("- 保守投资，现金为王")
md_lines.append("- 不担保、不借贷他人")
md_lines.append("- 购置保值资产而非风险投资")
md_lines.append("- 合伙经营，不宜独资")
md_lines.append("")

md_lines.append("#### 感情方面")
md_lines.append("- 已婚者：多陪伴配偶，防第三者")
md_lines.append("- 未婚者：宜晚婚，找年龄差距大的配偶")
md_lines.append("- 多忍让沟通，避免冲动")
md_lines.append("")

md_lines.append("#### 健康方面")
md_lines.append("- 定期体检，注意泌尿、内分泌系统")
md_lines.append("- **母亲健康需特别关注**")
md_lines.append("")

md_lines.append("### 7.6 移星换斗术")
md_lines.append("")
md_lines.append("【原理】太阴化忌所在宫位，找六合宫位化解")
md_lines.append("")
md_lines.append("【方法】")
md_lines.append("1. **若太阴在迁移宫化忌**（本盘情况）：")
md_lines.append("   - 六合丑宫（东北）- 从事稳定行业")
md_lines.append("   - 多穿白色、金色衣服")
md_lines.append("   - 东北方向发展或旅行")
md_lines.append("2. **通用化解**：")
md_lines.append("   - 重要决策选子时（23-1点）")
md_lines.append("   - 避开午时（11-13点）")
md_lines.append("   - 以太梁化权建立理性框架")
md_lines.append("")

# ==================== 第八部分：总结 ====================
md_lines.append("## 八、总结")
md_lines.append("")

md_lines.append("### 命主特质")
md_lines.append("")
md_lines.append("**优势**：")
md_lines.append("- 聪明机智，思维敏捷（天机化禄）")
md_lines.append("- 有管理能力，可掌权柄（天梁化权）")
md_lines.append("- 贵人运好，利求名（紫微化科）")
md_lines.append("- 福气深厚，一生衣食无忧（天同坐命）")
md_lines.append("")

md_lines.append("**劣势**：")
md_lines.append("- 太阴化忌：感情婚姻、财务投资为一生隐患")
md_lines.append("- 地劫同宫：需防不切实际、幻想破财")
md_lines.append("- 巨门陷财帛：以口求财但需防口舌是非")
md_lines.append("")

md_lines.append("### 人生阶段策略")
md_lines.append("")
md_lines.append("**42-46岁（2026-2030）**：")
md_lines.append("- 事业黄金期，可积极争取")
md_lines.append("- 2027丁未年太阴禄，财运转好，可做重大决定")
md_lines.append("- 2029-2030年财运事业双旺")
md_lines.append("")

md_lines.append("**47-51岁（2031-2035）**：")
md_lines.append("- **2031年太阴叠忌，全线防守，现金为王**")
md_lines.append("- 2033年破军禄，可大胆转型")
md_lines.append("- **2035年四化全叠，再次守成**")
md_lines.append("")

md_lines.append("### 改运要诀")
md_lines.append("")
md_lines.append("1. **以太阴化忌为戒**，凡事保守")
md_lines.append("2. **以天梁化权为药**，建立规矩")
md_lines.append("3. **以天机化禄为用**，灵活应变")
md_lines.append("4. **以紫微化科为助**，贵人提携")
md_lines.append("")

md_lines.append("---")
md_lines.append("")
md_lines.append("*本报告依据《紫微斗数精成》（大德山人著）生成*")
md_lines.append("")
md_lines.append(
    "*紫微斗数揭示命运趋势，但人生掌握在自己手中。知命者不惧，改命者不凡。*"
)
md_lines.append("")
md_lines.append("---")
md_lines.append("")
md_lines.append("**报告生成时间**：2026年")
md_lines.append("")
md_lines.append("**分析系统**：紫微斗数分析系统（全球版）")

# 写入文件
md_content = "\n".join(md_lines)
output_file = "outputs/1985_male_comprehensive_report.md"
import os

os.makedirs("outputs", exist_ok=True)
with open(output_file, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"✅ 完整分析报告已生成：{output_file}")
print(f"   包含本命分析、大限分析、流年分析、改运建议")
