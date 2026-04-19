#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成完整Markdown格式命盘（含星曜分类和亮度）
男命 | 阳历：1985年8月12日戌时 | 阴历：乙丑年六月廿六日戌时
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

# 星曜分类定义（按照紫微斗数标准分类）
STAR_CATEGORIES = {
    "十四主星": [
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
    ],
    "六吉星": ["文昌", "文曲", "左辅", "右弼", "天魁", "天钺"],
    "六煞星": ["擎羊", "陀罗", "火星", "铃星", "地空", "地劫"],
    "禄存天马": ["禄存", "天马"],
    "四化星": ["化禄", "化权", "化科", "化忌"],
    "月系星": ["天刑", "天姚", "阴煞"],
    "年干系": ["天官", "天福"],
    "时系星": ["台辅", "封诰"],
    "年支系": ["红鸾", "天喜", "天巫", "天月"],
    "长生十二神": [
        "长生",
        "沐浴",
        "冠带",
        "临官",
        "帝旺",
        "衰",
        "病",
        "死",
        "墓",
        "绝",
        "胎",
        "养",
    ],
    "博士十二神": [
        "博士",
        "力士",
        "青龙",
        "小耗",
        "将军",
        "奏书",
        "飞廉",
        "喜神",
        "病符",
        "大耗",
        "伏兵",
        "官符",
    ],
    "岁前十二神": [
        "岁建(流)",
        "晦气(流)",
        "丧门(流)",
        "贯索(流)",
        "官符(流)",
        "小耗(流)",
        "大耗(流)",
        "岁破(流)",
        "龙德(流)",
        "白虎(流)",
        "天德(流)",
        "吊客(流)",
        "病符(流)",
    ],
    "将前十二神": [
        "将星(流)",
        "攀鞍(流)",
        "岁驿(流)",
        "息神(流)",
        "华盖(流)",
        "劫煞(流)",
        "灾煞(流)",
        "天煞(流)",
        "指背(流)",
        "咸池(流)",
        "月煞(流)",
        "亡神(流)",
    ],
    "杂曜": [],
}


def classify_star(star_name):
    """对星曜进行分类"""
    for category, stars in STAR_CATEGORIES.items():
        if star_name in stars:
            return category
    return "杂曜"


def get_brightness_emoji(brightness):
    """根据亮度返回表情符号"""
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


def format_star_with_brightness(star_name, brightness, palace_dizhi):
    """格式化星曜显示（含亮度）"""
    emoji = get_brightness_emoji(brightness)
    return f"{star_name}【{brightness}】{emoji}"


# 生成Markdown
md_lines = []

# 标题
md_lines.append("# 紫微斗数完整命盘")
md_lines.append("")
md_lines.append("> **男命** | 阳历：1985年8月12日戌时 | 阴历：乙丑年六月廿六日戌时")
md_lines.append("")
md_lines.append("---")
md_lines.append("")

# 基本信息
md_lines.append("## 一、命盘基本信息")
md_lines.append("")
md_lines.append("| 项目 | 内容 |")
md_lines.append("|------|------|")
md_lines.append(f"| 公历 | {result['birth_info']['公历']} |")
md_lines.append(
    f"| 农历 | {result['birth_info']['农历']} {result['birth_info']['时辰']} |"
)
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
md_lines.append("")

# 本命四化
md_lines.append("## 二、本命四化（乙年生人）")
md_lines.append("")
md_lines.append("| 四化 | 星曜 | 含义 |")
md_lines.append("|------|------|------|")
sihua_meanings = {
    "天机": "智慧、变动、机会、机智",
    "天梁": "权威、管理、支柱、正直",
    "紫微": "科甲、名声、贵人、领导",
    "太阴": "感情、财务、阴柔波动 ⚠️",
}
for star, hua_type in result["hua"].items():
    meaning = sihua_meanings.get(star, "")
    md_lines.append(f"| **{hua_type}** | {star} | {meaning} |")
md_lines.append("")

# 亮度说明
md_lines.append("### 星曜亮度说明")
md_lines.append("")
md_lines.append("| 亮度等级 | 符号 | 含义 | 分数 |")
md_lines.append("|----------|------|------|------|")
md_lines.append("| 庙 | ★★★ | 最亮，吉星最吉，凶星不凶 | +3 |")
md_lines.append("| 旺 | ★★☆ | 很亮，吉星吉，凶星力量减弱 | +2 |")
md_lines.append("| 得地 | ★☆☆ | 明亮，吉星吉，凶星有制 | +1 |")
md_lines.append("| 利益 | ◇ | 尚明，吉凶平平 | 0 |")
md_lines.append("| 平和 | ○ | 微明，吉凶力量不明显 | -1 |")
md_lines.append("| 不得地 | △ | 较暗，吉星力量减弱，凶星渐凶 | -2 |")
md_lines.append("| 陷 | ▼ | 最暗，吉星不吉，凶星最凶 | -3 |")
md_lines.append("")

# 十二宫位详细分析
md_lines.append("## 三、十二宫位星曜详解")
md_lines.append("")

# 宫位顺序（按传统命盘排列）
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
    palace_dizhi = info["地支"]
    tiangan = info["天干"]

    md_lines.append(f"### {tiangan}{palace_dizhi} {palace_name}")
    md_lines.append("")

    # 统计各类星曜
    main_stars = []  # 十四主星
    lucky_stars = []  # 六吉星
    sha_stars = []  # 六煞星
    lu_ma = []  # 禄存天马
    yuexi = []  # 月系
    nianzhi = []  # 年支系
    changsheng = []  # 长生十二神
    boshi = []  # 博士十二神
    suiqian = []  # 岁前十二神
    jiangqian = []  # 将前十二神
    zayao = []  # 杂曜

    # 为每个星曜获取亮度并分类
    for star in info["星曜"]:
        brightness = "未知"
        try:
            brightness = calc.get_star_brightness(star, palace_dizhi)
        except:
            pass

        category = classify_star(star)
        star_info = {"name": star, "brightness": brightness}

        if star in STAR_CATEGORIES["十四主星"]:
            main_stars.append(star_info)
        elif star in STAR_CATEGORIES["六吉星"]:
            lucky_stars.append(star_info)
        elif star in STAR_CATEGORIES["六煞星"]:
            sha_stars.append(star_info)
        elif star in STAR_CATEGORIES["禄存天马"]:
            lu_ma.append(star_info)
        elif star in STAR_CATEGORIES["月系星"]:
            yuexi.append(star_info)
        elif star in STAR_CATEGORIES["年支系"]:
            nianzhi.append(star_info)
        elif star in STAR_CATEGORIES["长生十二神"]:
            changsheng.append(star_info)
        elif star in STAR_CATEGORIES["博士十二神"]:
            boshi.append(star_info)
        elif star in STAR_CATEGORIES["岁前十二神"]:
            suiqian.append(star_info)
        elif star in STAR_CATEGORIES["将前十二神"]:
            jiangqian.append(star_info)
        else:
            zayao.append(star_info)

    # 输出各分类星曜
    if main_stars:
        md_lines.append("**【十四主星】**")
        for s in main_stars:
            emoji = get_brightness_emoji(s["brightness"])
            md_lines.append(f"- **{s['name']}**（{s['brightness']}）{emoji}")
        md_lines.append("")

    if lu_ma:
        md_lines.append("**【禄存天马】**")
        for s in lu_ma:
            emoji = get_brightness_emoji(s["brightness"])
            md_lines.append(f"- **{s['name']}**（{s['brightness']}）{emoji}")
        md_lines.append("")

    if lucky_stars:
        md_lines.append("**【六吉星】**")
        for s in lucky_stars:
            emoji = get_brightness_emoji(s["brightness"])
            md_lines.append(f"- {s['name']}（{s['brightness']}）{emoji}")
        md_lines.append("")

    if sha_stars:
        md_lines.append("**【六煞星】** ⚠️")
        for s in sha_stars:
            emoji = get_brightness_emoji(s["brightness"])
            md_lines.append(f"- **{s['name']}**（{s['brightness']}）{emoji}")
        md_lines.append("")

    if yuexi:
        md_lines.append("**【月系星】**")
        for s in yuexi:
            emoji = get_brightness_emoji(s["brightness"])
            md_lines.append(f"- {s['name']}（{s['brightness']}）{emoji}")
        md_lines.append("")

    if nianzhi:
        md_lines.append("**【年支系】**")
        for s in nianzhi:
            emoji = get_brightness_emoji(s["brightness"])
            md_lines.append(f"- {s['name']}（{s['brightness']}）{emoji}")
        md_lines.append("")

    if changsheng:
        md_lines.append("**【长生十二神】**")
        names = [s["name"] for s in changsheng]
        md_lines.append(f"- {', '.join(names)}")
        md_lines.append("")

    if boshi:
        md_lines.append("**【博士十二神】**")
        names = [s["name"] for s in boshi]
        md_lines.append(f"- {', '.join(names)}")
        md_lines.append("")

    if zayao:
        md_lines.append("**【杂曜】**")
        for s in zayao:
            if s["brightness"] != "未知":
                emoji = get_brightness_emoji(s["brightness"])
                md_lines.append(f"- {s['name']}（{s['brightness']}）{emoji}")
            else:
                md_lines.append(f"- {s['name']}")
        md_lines.append("")

    if suiqian:
        md_lines.append("**【岁前十二神·流年】**")
        names = [s["name"] for s in suiqian]
        md_lines.append(f"- {', '.join(names)}")
        md_lines.append("")

    if jiangqian:
        md_lines.append("**【将前十二神·流年】**")
        names = [s["name"] for s in jiangqian]
        md_lines.append(f"- {', '.join(names)}")
        md_lines.append("")

# 大限信息
md_lines.append("---")
md_lines.append("")
md_lines.append("## 四、大限运势")
md_lines.append("")

daxian = result["大限"]
md_lines.append(f"- **运行方向**：{daxian['运行方向']}")
md_lines.append(f"- **起限年龄**：{daxian['起限年龄']}岁")
md_lines.append(f"- **性别年干组合**：{daxian['性别年干组合']}")
md_lines.append("")

md_lines.append("### 大限分布表")
md_lines.append("")
md_lines.append("| 序号 | 年龄区间 | 大限宫位 | 大限四化 |")
md_lines.append("|------|----------|----------|----------|")

for dx in daxian["大限分布"]:
    hua_list = [f"{k}{v}" for k, v in dx["大限四化"].items()]
    hua_str = "、".join(hua_list)
    md_lines.append(
        f"| {dx['序号']} | {dx['年龄区间']} | {dx['大限天干']}{dx['地支']}（{dx['宫位']}）| {hua_str} |"
    )

md_lines.append("")

# 当前大限提示
current_age = 42  # 2026年虚岁42
md_lines.append(f"### 当前大限提示（2026年，虚岁{current_age}岁）")
md_lines.append("")
md_lines.append(f"> 当前运行在**辛巳财帛宫**（32-41岁已过，42-51岁进行中）")
md_lines.append("")
md_lines.append("**大限四化：** 巨门化禄、太阳化权、文曲化科、文昌化忌")
md_lines.append("")
md_lines.append("- **巨门化禄**：以口求财，利于律师、销售、咨询行业")
md_lines.append("- **太阳化权**：男性掌权，事业有发展机会")
md_lines.append("- **文昌化忌**：文书合同需特别注意，考试求职可能波折")
md_lines.append("")

# 命盘特点总结
md_lines.append("---")
md_lines.append("")
md_lines.append("## 五、命盘特点分析")
md_lines.append("")

md_lines.append("### 1. 命宫格局 - 天同坐命（酉宫）")
md_lines.append("")
md_lines.append("- **天同**：主福德、享受、温和、善良")
md_lines.append("- **左辅**：增强助力与协调能力，为人助益多")
md_lines.append("- **地劫**：有破财、幻想之虑，需脚踏实地")
md_lines.append("")

md_lines.append("### 2. 乙年生人四化特点")
md_lines.append("")
md_lines.append("| 四化 | 影响领域 | 建议 |")
md_lines.append("|------|----------|------|")
md_lines.append("| 天机化禄 | 智慧、思维、变动 | 发挥机智，适合策划、技术行业 |")
md_lines.append("| 天梁化权 | 权威、管理、支柱 | 可掌权柄，建立规矩 |")
md_lines.append("| 紫微化科 | 名声、贵人、科甲 | 重视信用，结交年长贵人 |")
md_lines.append(
    "| **太阴化忌** ⚠️ | **感情、财务、母亲** | **一生需谨慎，防投资失误** |"
)
md_lines.append("")

md_lines.append("### 3. 重点宫位提示")
md_lines.append("")
md_lines.append("- **迁移宫（己卯）**：太阴+禄存，外出有财利但太阴化忌需防感情是非")
md_lines.append("- **财帛宫（辛巳）**：巨门，以口求财，适合律师、销售、咨询")
md_lines.append("- **夫妻宫（癸未）**：天梁，配偶年长或成熟稳重")
md_lines.append("- **奴仆宫（戊寅）**：紫微天府同宫，贵人运强，易得助力")
md_lines.append("")

# 页脚
md_lines.append("---")
md_lines.append("")
md_lines.append("*命盘生成依据《紫微斗数精成》（大德山人著）*")
md_lines.append("*仅供参考，命运掌握在自己手中*")

# 写入文件
md_content = "\n".join(md_lines)
output_file = "outputs/1985_male_full_plate_with_brightness.md"
import os

os.makedirs("outputs", exist_ok=True)
with open(output_file, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"✅ 完整Markdown命盘已生成：{output_file}")
print(f"   包含星曜分类和七级亮度信息（庙旺得失利平不陷）")
