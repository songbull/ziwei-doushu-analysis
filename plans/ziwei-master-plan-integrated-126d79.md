# 紫微斗数分析层完整整合计划

整合所有现有计划的完整紫微斗数分析系统实施指南，包含原著规则、技术架构、详细任务和验收标准。

---

## 目录

1. [项目总览](#一项目总览)
2. [原著核心规则汇总](#二原著核心规则汇总)
3. [技术架构设计](#三技术架构设计)
4. [完整实施任务](#四完整实施任务)
5. [模块详细规范](#五模块详细规范)
6. [验收标准](#六验收标准)

---

## 一、项目总览

### 1.1 项目目标

构建基于《紫微斗数精成》原著的完整紫微斗数分析系统，实现本命-大限-流年的三层分析体系。

### 1.2 项目规模

| 指标 | 数值 |
|------|------|
| **计划文件** | 9个现有计划整合 |
| **新增模块** | 21个文件 |
| **修改文件** | 2个 |
| **预计工期** | 11-15天 |
| **里程碑** | 5个Phase |
| **核心依赖** | chinese-calendar>=1.9.0 |

### 1.3 核心技术栈

- **语言**: Python 3.x
- **农历库**: chinese-calendar
- **数据结构**: dataclasses + typing
- **时间计算**: datetime + chinese-calendar

---

## 二、原著核心规则汇总

### 2.1 基础时间规则（原著第237-259行）

| 概念 | 计算方式 | 交接时间 | 原著依据 |
|------|----------|----------|----------|
| **虚岁** | 目标年份 - 出生年份 + 1 | 每年春节 | 第259行 |
| **大限** | 五行局数起运 | 每年出生时间 | 第259行、327行 |
| **小限** | 生年支定起点 | 每年春节 | 第414行 |
| **流年** | 农历年干支 | 每年正月初一 | 第237行、259行 |
| **流月** | 斗君起正月 | 每月初一 | 第428行 |
| **流日** | 流月宫起初一 | 每日 | 第429行 |
| **流时** | 流日宫起子时 | 每时辰 | 第430行 |
| **移星换斗** | 六合宫化解 | 贪合忘克 | 第7180行 |
| **逢凶化吉** | 趋吉避凶11法 | 时空调整 | 第7142行 |

### 2.2 宫位关系规则

#### 重叠与冲（地支基础）

| 关系 | 定义 | 判定方法 |
|------|------|----------|
| **重叠** | 地支相同 | 本命地支 = 流年/大限地支 |
| **冲** | 地支六冲 | 子午、丑未、寅申、卯酉、辰戌、巳亥 |

#### 三方四正（第448行）

```
三方（三合局）：
- 申子辰（水局）
- 巳酉丑（金局）
- 寅午戌（火局）
- 亥卯未（木局）

四正：对冲宫（六冲）
```

#### 夹宫类型（第453行）

| 夹宫类型 | 构成 | 吉凶 |
|----------|------|------|
| 日月夹命 | 太阳+太阴夹命宫 | 大吉 |
| 六吉夹 | 左右昌曲魁钺夹 | 吉 |
| 空劫夹 | 地空+地劫夹 | 凶 |
| 羊陀夹 | 擎羊+陀罗夹 | 凶 |
| 火铃夹 | 火星+铃星夹 | 凶 |
| 伤使夹 | 天伤+天使夹 | 大凶 |
| 财荫夹印 | 禄存+天梁夹天相 | 吉 |

### 2.3 焦点问题规则（第1220-1237行）

#### 病点识别

```
条件：
1. 主星失陷（庙旺平陷为陷、不、忌）
2. 加煞星（羊陀火铃空劫）
3. 逢忌冲（本宫化忌或对宫化忌冲来）
```

#### 药点识别

```
条件：
1. 星曜庙旺（庙、旺、得）
2. 或逢吉星化吉
```

#### 致病点与致吉点

| 概念 | 定义 | 查找方法 |
|------|------|----------|
| 致病点 | 引发凶象的天干 | 化忌所临天干 |
| 致吉点 | 引发吉象的干支 | 与药点六合、三合 |

### 2.4 四化叠用规则（第4425-4426行）

| 组合 | 名称 | 效应 |
|------|------|------|
| 化禄+禄存/化禄 | 叠禄 | 吉力加倍 |
| 化忌+化忌 | 叠忌 | 凶力加倍 |
| 化权+化权 | 叠权 | 权力集中 |
| 化科+化科 | 叠科 | 名声倍增 |
| 原局禄→限年忌 | 化禄变忌 | 由好变坏 |
| 原局忌→限年禄 | 化忌变禄 | 由坏变好 |

### 2.5 特殊宫位性质（第467-469行）

| 地支 | 名称 | 性质 |
|------|------|------|
| 寅申巳亥 | 四马之地 | 辛劳、离乡、受制 |
| 辰戌丑未 | 四库之地 | 孤独、刑克、游移 |
| 子午卯酉 | 四败之地 | 风流、桃花、飘荡 |

### 2.6 庙旺平陷等级（第460-465行）

| 等级 | 数值 | 描述 |
|------|------|------|
| 庙 | +3 | 最亮，吉星最吉，凶星不凶 |
| 旺 | +2 | 次亮 |
| 地 | +1 | 中吉 |
| 利 | 0 | 小吉 |
| 平 | -1 | 无力 |
| 不得地 | -2 | 弱 |
| 陷 | -3 | 全无力 |

### 2.7 凶格识别（第4528-4531行）

| 凶格 | 构成 | 条件 |
|------|------|------|
| 七杀重逢 | 命宫+大限/流年都有七杀 | 忌羊陀重叠 |
| 羊陀迭并 | 原局羊陀+流年羊陀同宫 | - |
| 竹罗三限 | 杀破狼在命宫、大限、流年都出现 | 三星失陷且无吉则大凶 |
| 天罗地网入火蛇 | 火铃+辰戌宫 | 主星弱则凶 |

### 2.8 命无正曜处理（第696-700行）

```
条件：命宫无主星（十四正星都不在）
处理：
1. 借对宫（迁移宫）所有主星
2. 庙旺失陷以原宫（命宫）地支为准
3. 吉凶打5折（约50%影响）
4. 参看迁移宫、身宫、父母宫
```

---

## 三、技术架构设计

### 3.1 项目结构

```
src/ziwei/
├── core/                               # 核心系统
│   ├── __init__.py
│   ├── timing_system.py               # 时间系统（虚岁、交接）
│   ├── location_converter.py          # 地点换算（时辰）
│   └── doujun_calculator.py           # 斗君计算
│
├── analysis/                          # 分析系统
│   ├── __init__.py
│   ├── models.py                      # 分析数据模型
│   ├── comprehensive_analyzer.py      # 综合分析入口
│   └── specialized/                   # 专项分析器
│       ├── __init__.py
│       ├── focal_analyzer.py         # 焦点问题分析
│       ├── sihua_tracker.py          # 四化跟踪
│       ├── sanfang_sizheng.py        # 三方四正
│       ├── jiagong_analyzer.py       # 夹宫分析
│       ├── xiongege_checker.py       # 凶格识别
│       ├── liuyue_analyzer.py        # 流月分析
│       ├── shapolang_analyzer.py     # 杀破狼分析
│       ├── special_palace_analyzer.py # 四马四库四败
│       └── wuzhengyao_handler.py     # 命无正曜处理
│
├── utils/                             # 工具模块
│   ├── __init__.py
│   ├── wuxing_shengke.py             # 五行生克
│   └── star_brightness.py            # 庙旺等级
│
└── tests/                             # 测试模块
    ├── __init__.py
    ├── test_timing_system.py
    ├── test_natal_analysis.py
    ├── test_daxian_analysis.py
    ├── test_liunian_analysis.py
    └── test_integration.py
```

### 3.2 依赖配置

```txt
# requirements.txt
chinese-calendar>=1.9.0
```

### 3.3 核心类设计

#### TimingSystem 类

```python
class TimingSystem:
    """紫微斗数时间系统"""

    def __init__(self, birth_datetime: datetime, gender: str,
                 wuxing_ju: str, birth_dizhi: str):
        self.birth_datetime = birth_datetime
        self.gender = gender
        self.wuxing_ju = wuxing_ju
        self.birth_dizhi = birth_dizhi

    def calculate_xusui(self, target_year: int) -> int:
        """虚岁 = 目标年份 - 出生年份 + 1"""
        return target_year - self.birth_datetime.year + 1

    def get_daxian_transition_time(self, daxian_start_age: int) -> datetime:
        """大限交接：每年出生月日时"""
        target_year = self.birth_datetime.year + daxian_start_age - 1
        return self.birth_datetime.replace(year=target_year)

    def get_liunian_transition(self, liunian_year: int) -> tuple:
        """流年交接：农历正月初一"""
        # 使用 chinese-calendar 库
        pass

    def calculate_xiaoxian_palace(self, xusui: int) -> str:
        """小限宫位：生年支定起点，男顺女逆"""
        pass
```

#### FocalAnalyzer 类

```python
class FocalAnalyzer:
    """焦点问题分析器"""

    DIZHI_CLASH = {
        "子": "午", "午": "子",
        "丑": "未", "未": "丑",
        "寅": "申", "申": "寅",
        "卯": "酉", "酉": "卯",
        "辰": "戌", "戌": "辰",
        "巳": "亥", "亥": "巳",
    }

    def find_bingdian(self, plate_data: Dict) -> List[Dict]:
        """找病点：主星失陷 + 煞星 + 化忌"""
        pass

    def find_yaodian(self, plate_data: Dict) -> List[Dict]:
        """找药点：庙旺主星 + 吉星"""
        pass

    def find_zhibingdian(self, sick_points: List) -> List[str]:
        """找致病点：化忌天干"""
        pass

    def find_zhijidian(self, pathogenic_gans: List,
                       plate_data: Dict) -> List[Dict]:
        """找致吉点：六合、三合"""
        pass
```

#### SihuaTracker 类

```python
class SihuaTracker:
    """四化跟踪器"""

    HUA_TABLE = {
        "甲": {"化禄": "廉贞", "化权": "破军", "化科": "武曲", "化忌": "太阳"},
        "乙": {"化禄": "天机", "化权": "天梁", "化科": "紫微", "化忌": "太阴"},
        "丙": {"化禄": "天同", "化权": "天机", "化科": "文昌", "化忌": "廉贞"},
        "丁": {"化禄": "太阴", "化权": "天同", "化科": "天机", "化忌": "巨门"},
        "戊": {"化禄": "贪狼", "化权": "太阴", "化科": "右弼", "化忌": "天机"},
        "己": {"化禄": "武曲", "化权": "贪狼", "化科": "天梁", "化忌": "文曲"},
        "庚": {"化禄": "太阳", "化权": "武曲", "化科": "天同", "化忌": "太阴"},
        "辛": {"化禄": "巨门", "化权": "太阳", "化科": "文曲", "化忌": "文昌"},
        "壬": {"化禄": "天梁", "化权": "紫微", "化科": "左辅", "化忌": "武曲"},
        "癸": {"化禄": "破军", "化权": "巨门", "化科": "太阴", "化忌": "贪狼"},
    }

    def track_sihua_overlap(self, birth_hua: Dict, daxian_hua: Dict,
                           liunian_hua: Dict) -> Dict:
        """四化叠用分析：叠禄、叠忌等"""
        pass

    def check_overlap_bingdian(self, hua_ji_dizhi: str,
                                 sick_dizhis: List[str]) -> bool:
        """检查化忌是否重叠原局病点（地支相同）"""
        return hua_ji_dizhi in sick_dizhis

    def check_clash_bingdian(self, hua_ji_dizhi: str,
                             sick_dizhis: List[str]) -> bool:
        """检查化忌是否冲原局病点（地支对冲）"""
        opposite = self.DIZHI_CLASH.get(hua_ji_dizhi)
        return opposite in sick_dizhis
```

---

## 四、完整实施任务

### Phase 1: 基础时间系统 (2-3天)

| 序号 | 任务 | 文件 | 预计时间 | 依赖 |
|------|------|------|----------|------|
| 1.1 | 创建 requirements.txt | `/requirements.txt` | 0.5h | 无 |
| 1.2 | 实现 TimingSystem 类 | `core/timing_system.py` | 4h | 1.1 |
| 1.3 | 实现虚岁计算 | `timing_system.py` | 1h | 1.2 |
| 1.4 | 实现大限交接时间 | `timing_system.py` | 2h | 1.2 |
| 1.5 | 实现流年交接时间 | `timing_system.py` | 2h | 1.2 |
| 1.6 | 实现小限宫位计算 | `timing_system.py` | 2h | 1.2 |
| 1.7 | 实现 LocationConverter | `core/location_converter.py` | 3h | 无 |
| 1.8 | 实现 DoujunCalculator | `core/doujun_calculator.py` | 4h | 无 |
| 1.9 | 实现流月计算 | `doujun_calculator.py` | 2h | 1.8 |
| 1.10 | 编写时间系统测试 | `tests/test_timing_system.py` | 2h | 1.2-1.9 |
| 1.11 | Phase 1 验收 | - | 1h | 1.10 |

### Phase 2: 本命分析系统 (3-4天)

| 序号 | 任务 | 文件 | 预计时间 | 依赖 |
|------|------|------|----------|------|
| 2.1 | 实现 FocalAnalyzer | `analysis/specialized/focal_analyzer.py` | 6h | Phase 1 |
| 2.2 | 实现 find_bingdian() | `focal_analyzer.py` | 2h | 2.1 |
| 2.3 | 实现 find_yaodian() | `focal_analyzer.py` | 2h | 2.1 |
| 2.4 | 实现 find_zhibingdian() | `focal_analyzer.py` | 2h | 2.1 |
| 2.5 | 实现 find_zhijidian() | `focal_analyzer.py` | 2h | 2.1 |
| 2.6 | 实现 WuzhengyaoHandler | `specialized/wuzhengyao_handler.py` | 3h | 2.1 |
| 2.7 | 实现 SanfangSizhengAnalyzer | `specialized/sanfang_sizheng.py` | 4h | Phase 1 |
| 2.8 | 实现 JiagongAnalyzer | `specialized/jiagong_analyzer.py` | 4h | Phase 1 |
| 2.9 | 实现 SpecialPalaceAnalyzer | `specialized/special_palace_analyzer.py` | 3h | Phase 1 |
| 2.10 | 实现 ShapolangAnalyzer | `specialized/shapolang_analyzer.py` | 3h | Phase 1 |
| 2.11 | 实现 WuxingShengke | `utils/wuxing_shengke.py` | 3h | Phase 1 |
| 2.12 | 实现 StarBrightness | `utils/star_brightness.py` | 2h | Phase 1 |
| 2.13 | 编写本命分析测试 | `tests/test_natal_analysis.py` | 3h | 2.1-2.12 |
| 2.14 | Phase 2 验收 | - | 1h | 2.13 |

### Phase 3: 大限分析系统 (2-3天)

| 序号 | 任务 | 文件 | 预计时间 | 依赖 |
|------|------|------|----------|------|
| 3.1 | 实现 SihuaTracker | `analysis/specialized/sihua_tracker.py` | 5h | Phase 2 |
| 3.2 | 实现四化叠用检测 | `sihua_tracker.py` | 2h | 3.1 |
| 3.3 | 实现冲原局病点检测 | `sihua_tracker.py` | 2h | 3.1 |
| 3.4 | 实现应期预测 | `sihua_tracker.py` | 2h | 3.1 |
| 3.5 | 扩展 ComprehensiveAnalyzer | `comprehensive_analyzer.py` | 3h | 3.1 |
| 3.6 | 编写大限分析测试 | `tests/test_daxian_analysis.py` | 2h | 3.1-3.5 |
| 3.7 | Phase 3 验收 | - | 1h | 3.6 |

### Phase 4: 流年分析系统 (2-3天)

| 序号 | 任务 | 文件 | 预计时间 | 依赖 |
|------|------|------|----------|------|
| 4.1 | 实现 XionggeChecker | `analysis/specialized/xiongege_checker.py` | 5h | Phase 3 |
| 4.2 | 实现七杀重逢检测 | `xiongege_checker.py` | 2h | 4.1 |
| 4.3 | 实现羊陀迭并检测 | `xiongege_checker.py` | 2h | 4.1 |
| 4.4 | 实现竹罗三限检测 | `xiongege_checker.py` | 2h | 4.1 |
| 4.5 | 实现 LiuyueAnalyzer | `analysis/specialized/liuyue_analyzer.py` | 5h | Phase 1 |
| 4.6 | 扩展 ComprehensiveAnalyzer | `comprehensive_analyzer.py` | 3h | 4.1-4.5 |
| 4.7 | 编写流年分析测试 | `tests/test_liunian_analysis.py` | 2h | 4.1-4.6 |
| 4.8 | Phase 4 验收 | - | 1h | 4.7 |

### Phase 5: 集成测试与优化 (2天)

| 序号 | 任务 | 文件 | 预计时间 | 依赖 |
|------|------|------|----------|------|
| 5.1 | 编写集成测试 | `tests/test_integration.py` | 4h | Phase 4 |
| 5.2 | 验证原著命例 | `test_integration.py` | 6h | 5.1 |
| 5.3 | 性能优化 | 相关文件 | 3h | 5.2 |
| 5.4 | 代码重构 | 相关文件 | 2h | 5.3 |
| 5.5 | 导出模块更新 | `__init__.py` | 1h | 5.4 |
| 5.6 | 编写使用文档 | `docs/analysis_usage.md` | 2h | 5.5 |
| 5.7 | 最终验收测试 | - | 2h | 5.6 |
| 5.8 | **项目完成** | - | - | 5.7 |

### Phase 6: 逢凶化吉模块 (3-4天)

| 序号 | 任务 | 文件 | 预计时间 | 依赖 |
|------|------|------|----------|------|
| 6.1 | 创建 advisor 模块结构 | `advisor/__init__.py` | 1h | Phase 5 |
| 6.2 | 实现 FengxiongJimingAnalyzer | `advisor/fengxiong_jiming.py` | 4h | 6.1 |
| 6.3 | 实现方位吉凶计算 | `advisor/location_advisor.py` | 3h | 6.2 |
| 6.4 | 实现移星换斗术 | `advisor/yixing_huandou.py` | 4h | 6.3 |
| 6.5 | 实现趋吉避凶11法 | 各advisor类 | 8h | 6.4 |
| 6.6 | 实现解灾12法 | 各advisor类 | 8h | 6.5 |
| 6.7 | 实现建议文本生成器 | `advisor/text_generator.py` | 3h | 6.6 |
| 6.8 | 编写测试 | `tests/test_jiming.py` | 3h | 6.7 |
| 6.9 | Phase 6 验收 | - | 1h | 6.8 |

---

## 五、模块详细规范

### 5.1 数据模型规范

```python
# analysis/models.py

@dataclass
class FocalAnalysisResult:
    病点: List[Dict]
    药点: List[Dict]
    致病点: List[str]  # 天干
    致吉点: List[Dict]

@dataclass
class SihuaTrackingResult:
    本命四化: Dict[str, str]
    大限四化: Dict[str, str]
    流年四化: Dict[str, str]
    四化叠用: Dict[str, Any]
    重叠病点: List[str]
    冲病点: List[str]
    应期年份: List[int]

@dataclass
class SanfangSizhengResult:
    本宫: str
    本宫地支: str
    三方宫位: List[str]
    四正宫位: str
    吉星会照: List[str]
    煞星会照: List[str]
    综合判断: str

@dataclass
class XionggeCheckResult:
    七杀重逢: bool
    羊陀迭并: bool
    竹罗三限: bool
    天罗地网入火蛇: bool
    凶险程度: str
    化解建议: str
```

### 5.2 接口设计规范

```python
# 主分析入口
class ComprehensiveAnalyzer:
    def __init__(self, calculator: ZiweiCalculator):
        self.calculator = calculator
        self.focal_analyzer = FocalAnalyzer(calculator)
        self.sihua_tracker = SihuaTracker(calculator)
        self.sanfang_analyzer = SanfangSizhengAnalyzer(calculator)
        self.xiongge_checker = XionggeChecker(calculator)
        self.liuyue_analyzer = LiuyueAnalyzer(calculator)

    def analyze_natal(self, plate_data: Dict) -> FocalAnalysisResult:
        """分析本命焦点问题"""
        return self.focal_analyzer.analyze(plate_data)

    def analyze_daxian(self, natal_plate: Dict,
                       focal_result: FocalAnalysisResult,
                       daxian_info: Dict) -> SihuaTrackingResult:
        """分析大限四化"""
        return self.sihua_tracker.track(natal_plate, focal_result, daxian_info)

    def analyze_liunian(self, natal_plate: Dict,
                       daxian_analysis: SihuaTrackingResult,
                       liunian_year: int) -> Dict:
        """分析流年"""
        # 实现逻辑...
        pass
```

---

## 六、验收标准

### 6.1 时间系统验收

- [ ] 虚岁计算：1990年出生，2026年 = 37虚岁
- [ ] 大限交接：每年出生月日时（非春节）
- [ ] 流年交接：每年农历正月初一（非立春）
- [ ] 小限计算：寅年生人，37虚岁在辰宫（男命顺行）
- [ ] 斗君计算：寅年6月戌时生，2026年斗君在亥宫
- [ ] 时辰换算：北京116.4°E，时差-14.4分钟

### 6.2 本命分析验收

- [ ] 病点识别：检测到命宫主星失陷+擎羊
- [ ] 药点识别：检测到迁移宫紫微庙旺
- [ ] 三方四正：子午宫的三方为申辰，四正为午
- [ ] 夹宫识别：日月夹命检测到太阳+太阴夹命宫
- [ ] 命无正曜：借对宫星，吉凶打5折
- [ ] 庙旺等级：紫微在子宫=-1（平），在丑宫=+3（庙）
- [ ] 四马之地：寅宫分析出"主辛劳，离乡背井"

### 6.3 大限分析验收

- [ ] 四化叠用：检测到本命忌+大限忌在同宫（叠忌）
- [ ] 冲原局病点：检测到化忌入原局病点宫
- [ ] 应期预测：预测致病点天干年份应验

### 6.4 流年分析验收

- [ ] 七杀重逢：检测到七杀在命宫+七杀在流年
- [ ] 羊陀迭并：检测到原局羊陀+流年羊陀同宫
- [ ] 竹罗三限：检测到杀破狼在三层都出现
- [ ] 流月分析：能正确计算每个月的流月宫位

### 6.5 集成验收

- [ ] 原著命例一分析结果与原著一致
- [ ] 原著命例二分析结果与原著一致
- [ ] 分析响应时间 < 1秒
- [ ] 代码覆盖率 > 80%
- [ ] 方位吉凶计算正确：命宫在子宫，吉方为北/东北
- [ ] 移星换斗术：午宫不利，六合在未，建议西南方向
- [ ] 趋吉避凶建议生成：针对病点给出 actionable 建议
- [ ] 解灾方法推荐：根据预测灾厄类型给出对应解法

---

## 七、风险与应对

| 风险 | 可能性 | 影响 | 应对措施 |
|------|--------|------|----------|
| chinese-calendar不支持某些年份 | 中 | 高 | 准备备用农历库 |
| 原著命例验证不通过 | 中 | 高 | 增加调试日志，逐条比对原著 |
| 时辰换算精度问题 | 低 | 中 | 使用 Decimal 高精度计算 |
| 性能不达标 | 低 | 中 | 使用缓存、优化算法 |
| 斗君计算复杂度高 | 中 | 低 | 分步验证，确保逻辑正确 |
| 命无正曜处理遗漏 | 低 | 高 | 增加边界条件测试 |

---

## 八、所有计划文件汇总

| 文件名 | 内容概述 | 整合状态 |
|--------|----------|----------|
| `ziwei-analysis-plan-56badf.md` | 基础分析计划+人工手册 | ✅ 已整合 |
| `ziwei-analysis-implementation-plan-fcc95a.md` | 基于calculator的实现 | ✅ 已整合 |
| `ziwei-analysis-detailed-supplement-69b3c2.md` | 原著第十章细节 | ✅ 已整合 |
| `ziwei-analysis-more-details-69b3c2.md` | 三方四正、夹宫等 | ✅ 已整合 |
| `ziwei-analysis-revised-concepts-69b3c2.md` | 重叠冲精确定义 | ✅ 已整合 |
| `ziwei-analysis-age-and-timing-clarification-69b3c2.md` | 虚岁与交接时间 | ✅ 已整合 |
| `ziwei-analysis-final-supplement-69b3c2.md` | 命无正曜等细节 | ✅ 已整合 |
| `ziwei-complete-implementation-master-plan-126d79.md` | 完整实施计划 | ✅ 已整合 |
| `ziwei-implementation-tracking-plan-126d79.md` | 44任务追踪表 | ✅ 已整合 |
| `ziwei-fengxiong-jiming-plan-126d79.md` | 逢凶化吉与改命计划 | ✅ 已整合 |
| `ziwei-master-plan-integrated-126d79.md` | 本整合计划 | ✅ 当前文件 |

---

**总任务数：61个（含Phase 6新增9个任务）**
**预计工期：14-19天**
**整合计划已就绪，确认后开始 Phase 1.1**
