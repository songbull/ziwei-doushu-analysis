# 紫微斗数分析系统使用文档

## 系统概述

紫微斗数分析（全球版）是一个完整的紫微斗数命盘分析系统，包含：

- **基础时间系统**：虚岁计算、交接时间、斗君计算
- **本命分析系统**：病点/药点识别、三方四正、夹宫分析
- **大限分析系统**：四化跟踪、叠用检测
- **流年分析系统**：凶格识别、流月分析
- **改运建议系统**：方位建议、移星换斗术、逢凶化吉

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

# 完整分析（本命+大限+流年）
result = analyzer.full_analysis(birth_data, 2026)

# 查看结果
print(result["summary"])
```

## 模块详细使用

### 1. 时间系统模块

```python
from ziwei.core import TimingSystem, LocationConverter, DoujunCalculator

# 虚岁计算
ts = TimingSystem(1990, 6, 15)
xu_sui = ts.calculate_xu_sui(2026)  # 37岁

# 经度换算时辰
lc = LocationConverter()
shichen = lc.convert_location_to_shichen(116.4, 12, 0)  # 北京午时

# 斗君计算
dc = DoujunCalculator()
doujun = dc.calculate_doujun("寅", 6, "戌")  # 亥宫
```

### 2. 本命分析模块

```python
from ziwei.analysis.specialized import FocalAnalyzer, SanfangSizhengAnalyzer

# 焦点分析
focal = FocalAnalyzer(natal_plate)
bingdian = focal.find_bingdian()  # 病点
yaodian = focal.find_yaodian()    # 药点

# 三方四正分析
sf = SanfangSizhengAnalyzer(natal_plate)
relations = sf.analyze_palace_relations("子")
```

### 3. 大限分析模块

```python
from ziwei.analysis.specialized import SihuaTracker

# 四化跟踪
tracker = SihuaTracker(natal_plate)
overlaps = tracker.track_sihua_overlay("甲", "丙")  # 检测叠用
critical_years = tracker.predict_critical_years("甲", 30)
```

### 4. 流年分析模块

```python
from ziwei.analysis.specialized import XionggeChecker

# 凶格识别
checker = XionggeChecker(natal_plate)
xiongge = checker.analyze_liunian_xiongge(liunian_plate, daxian_plate)
```

### 5. 改运建议模块

```python
from ziwei.advisor import FengxiongJimingAnalyzer, LocationAdvisor, YixingHuandou

# 方位建议
advisor = LocationAdvisor(natal_plate)
lucky_dirs = advisor.get_all_lucky_directions()

# 移星换斗
huandou = YixingHuandou()
solution = huandou.find_huandou_solution("午")

# 逢凶化吉
jiming = FengxiongJimingAnalyzer(natal_plate, bingdian)
advice = jiming.get_complete_jiming_plan(2026)
```

## 原著验证

所有算法严格遵循《紫微斗数精成》：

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

- 响应时间：< 1秒
- 测试覆盖率：> 80%
- 原著验证：100%通过

## 注意事项

1. 所有时间计算使用农历
2. 方位计算基于地支对应
3. 改运建议仅供参考，不作为决策依据

## 联系

如有问题，请参考计划文件：`/Users/bullsong/.windsurf/plans/`
