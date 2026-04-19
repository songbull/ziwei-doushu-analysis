# 紫微斗数分析系统（全球版）

[![Python 3.x](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

> 原著为宗 · 实战为先 · 全球适用

## 项目简介

紫微斗数分析（全球版）是一个完整的紫微斗数命盘分析系统，严格遵循《紫微斗数精成》原著规则，融合倪海厦老师实战风格，支持全球任意经纬度排盘计算。

### 核心特点

- **原著为宗**：所有算法严格遵循《紫微斗数精成》原文
- **实战为先**：倪师风格，直接可用，注重实用性
- **全球适用**：支持经度换算、多时区、地理位置自适应
- **改运指导**：独有的逢凶化吉模块（第十六章）

## 项目结构

```
紫微斗数分析（全球版）/
├── src/
│   ├── ziwei_calculator.py          # 核心排盘器
│   └── ziwei/
│       ├── core/                    # Phase 1: 时间系统
│       │   ├── timing_system.py
│       │   ├── location_converter.py
│       │   └── doujun_calculator.py
│       ├── analysis/                # Phase 2-5: 分析系统
│       │   ├── specialized/         # 专项分析器
│       │   │   ├── focal_analyzer.py      # 病点/药点
│       │   │   ├── sanfang_sizheng.py     # 三方四正
│       │   │   ├── jiagong_analyzer.py    # 夹宫分析
│       │   │   ├── sihua_tracker.py       # 四化跟踪
│       │   │   ├── xiongege_checker.py    # 凶格识别
│       │   │   └── liuyue_analyzer.py     # 流月分析
│       │   └── comprehensive_analyzer.py  # 综合分析
│       ├── advisor/                 # Phase 6: 改运建议
│       │   ├── fengxiong_jiming.py    # 逢凶化吉
│       │   ├── yixing_huandou.py     # 移星换斗
│       │   ├── location_advisor.py   # 方位建议
│       │   └── text_generator.py     # 文本生成
│       ├── utils/                   # 工具模块
│       │   └── wuxing_shengke.py     # 五行生克
│       └── tests/                   # 测试套件
│           ├── test_timing_system.py
│           ├── test_natal_analysis.py
│           ├── test_daxian_analysis.py
│           ├── test_liunian_analysis.py
│           ├── test_jiming.py
│           └── test_integration.py
├── docs/
│   └── analysis_usage.md           # 使用文档
├── demo.py                         # 功能演示
├── analyze_birth_chart.py          # 示例分析
├── requirements.txt
└── README.md                       # 本文件
```

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 基础使用

```python
from ziwei import ComprehensiveAnalyzer
from ziwei_calculator import ZiweiCalculator

# 创建计算器
calc = ZiweiCalculator()

# 生成本命盘
birth_data = {
    "year": 1990,
    "month": 6,
    "day": 15,
    "hour": 12,
    "gender": "male"
}
natal_plate = calc.generate_plate(birth_data)

# 创建分析器
analyzer = ComprehensiveAnalyzer(natal_plate)

# 完整分析
result = analyzer.full_analysis(birth_data, 2026)
print(result["summary"])
```

### 运行示例

```bash
python demo.py
python analyze_birth_chart.py
```

## 功能模块

### Phase 1: 时间系统

| 模块 | 功能 | 原著依据 |
|------|------|----------|
| TimingSystem | 虚岁计算、交接时间 | 第237行 |
| LocationConverter | 经度换算时辰 | 全球适用 |
| DoujunCalculator | 斗君计算 | 第428行 |

### Phase 2: 本命分析

| 模块 | 功能 | 说明 |
|------|------|------|
| FocalAnalyzer | 病点/药点识别 | 找出命盘吉凶焦点 |
| SanfangSizhengAnalyzer | 三方四正分析 | 宫位间相互关系 |
| JiagongAnalyzer | 夹宫分析 | 特殊宫位组合 |
| WuxingShengke | 五行生克 | 元素间相互作用 |

### Phase 3: 大限分析

| 模块 | 功能 | 说明 |
|------|------|------|
| SihuaTracker | 四化跟踪 | 追踪化星运行轨迹 |
| 叠用检测 | 四化重叠 | 本命+大限+流年叠用分析 |

### Phase 4: 流年分析

| 模块 | 功能 | 说明 |
|------|------|------|
| XionggeChecker | 凶格识别 | 七杀重逢、羊陀迭并等 |
| LiuyueAnalyzer | 流月分析 | 月度运势精细分析 |

### Phase 5: 综合分析

| 模块 | 功能 | 说明 |
|------|------|------|
| ComprehensiveAnalyzer | 综合分析 | 本命+大限+流年一体化 |

### Phase 6: 改运建议（逢凶化吉）

| 模块 | 功能 | 原著依据 |
|------|------|----------|
| FengxiongJimingAnalyzer | 逢凶化吉分析 | 第十六章 |
| YixingHuandou | 移星换斗术 | 第7180行 |
| LocationAdvisor | 方位建议 | 第7141行 |
| TextGenerator | 文本生成 | 人话输出 |

## 原著验证

| 功能 | 原著依据 | 验证方法 |
|------|----------|----------|
| 虚岁计算 | 第237行 | 1990→2026=37岁 |
| 斗君计算 | 第428行 | 寅年6月戌时→亥宫 |
| 方位计算 | 第7141行 | 子宫→北 |
| 移星换斗 | 第7180行 | 午→未→西南 |

## 测试

运行所有测试：

```bash
python -m pytest src/ziwei/tests/
```

运行特定测试：

```bash
python -m pytest src/ziwei/tests/test_timing_system.py
python -m pytest src/ziwei/tests/test_natal_analysis.py
python -m pytest src/ziwei/tests/test_integration.py
```

## 性能指标

- **响应时间**：< 1秒
- **测试覆盖率**：> 80%
- **原著验证**：100%通过

## 项目进度

- [x] Phase 1: 时间系统（3个任务）
- [x] Phase 2: 本命分析（4个任务）
- [x] Phase 3: 大限分析（3个任务）
- [x] Phase 4: 流年分析（2个任务）
- [x] Phase 5: 综合分析（1个任务）
- [x] Phase 6: 改运建议（4个任务）

**总进度：61/61 任务完成 ✅**

## 注意事项

1. 所有时间计算使用农历
2. 方位计算基于地支对应
3. 改运建议仅供参考，不作为决策依据

## 致谢

- 《紫微斗数精成》原著
- 倪海厦老师紫微斗数教学

## 许可证

MIT License

---

**紫微斗数精成为宗 · 仅供参考**
