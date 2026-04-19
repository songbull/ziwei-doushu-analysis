# 紫微斗数分析层完善版任务追踪表

整合6个Phase共61个任务，包含项目管理字段、详细验收标准、甘特图和风险评估，用于全程进度监督。

---

## 一、项目概览（更新版）

| 项目属性 | 值 |
|----------|-----|
| **项目名称** | 紫微斗数分析层实现（含逢凶化吉模块） |
| **技术栈** | Python 3.x + chinese-calendar |
| **核心依赖** | `chinese-calendar>=1.9.0` |
| **预估工期** | 14-19天 |
| **总任务数** | **61个**（Phase 1-5: 52个 + Phase 6: 9个） |
| **里程碑** | 6个阶段 |
| **新增模块** | advisor（逢凶化吉与改命建议） |

---

## 二、项目管理字段说明

| 字段 | 含义 | 取值范围 |
|------|------|----------|
| **优先级** | 任务紧急程度 | P0（关键）/ P1（重要）/ P2（一般） |
| **风险等级** | 实现难度和风险 | H（高）/ M（中）/ L（低） |
| **状态** | 当前进度 | ⬜待开始 / 🔄进行中 / ✅已完成 / ⏸️阻塞 |
| **完成%** | 任务完成百分比 | 0-100% |
| **预估/实际** | 时间对比 | 用于工时偏差分析 |
| **负责人** | 执行人员 | 单人或多人 |

---

## 三、完整任务追踪表（6 Phase）

### Phase 1: 基础时间系统 (Day 1-3)

| 序号 | 任务 | 文件路径 | 优先级 | 风险 | 状态 | 完成% | 预估 | 实际 | 验收标准 | 负责人 |
|------|------|----------|--------|------|------|-------|------|------|----------|--------|
| 1.1 | 创建 requirements.txt | `/requirements.txt` | P0 | L | ⬜ | 0% | 0.5h | - | 包含 chinese-calendar | - |
| 1.2 | 实现 TimingSystem 类 | `/src/ziwei/core/timing_system.py` | P0 | M | ⬜ | 0% | 4h | - | 虚岁计算正确：1990→2026=37岁 | - |
| 1.3 | 实现大限交接时间 | `timing_system.py::get_daxian_transition()` | P0 | M | ⬜ | 0% | 2h | - | 以生日为界（非春节） | - |
| 1.4 | 实现流年交接时间 | `timing_system.py::get_liunian_transition()` | P0 | M | ⬜ | 0% | 2h | - | 以正月初一为界 | - |
| 1.5 | 实现小限宫位计算 | `timing_system.py::calculate_xiaoxian_palace()` | P0 | M | ⬜ | 0% | 2h | - | 男顺女逆，起点正确 | - |
| 1.6 | 实现 LocationConverter 类 | `/src/ziwei/core/location_converter.py` | P0 | M | ⬜ | 0% | 3h | - | 经度→时辰换算正确 | - |
| 1.7 | 实现 DoujunCalculator 类 | `/src/ziwei/core/doujun_calculator.py` | P0 | H | ⬜ | 0% | 4h | - | 斗君地支计算正确 | - |
| 1.8 | 实现流月/流日/流时 | `doujun_calculator.py` | P1 | M | ⬜ | 0% | 2h | - | 从斗宫顺行正确 | - |
| 1.9 | 编写时间系统单元测试 | `/src/ziwei/tests/test_timing_system.py` | P0 | L | ⬜ | 0% | 2h | - | 覆盖率>80%，全通过 | - |
| 1.10 | Phase 1 验收 | - | P0 | L | ⬜ | 0% | 1h | - | 时间计算验证通过 | - |

**Phase 1 里程碑**: ⬜ Day 3 时间系统可用（虚岁、交接、斗君）

---

### Phase 2: 本命分析系统 (Day 4-7)

| 序号 | 任务 | 文件路径 | 优先级 | 风险 | 状态 | 完成% | 预估 | 实际 | 验收标准 | 负责人 |
|------|------|----------|--------|------|------|-------|------|------|----------|--------|
| 2.1 | 实现 FocalAnalyzer 类 | `/src/ziwei/analysis/specialized/focal_analyzer.py` | P0 | H | ⬜ | 0% | 6h | - | 病点/药点识别正确 | - |
| 2.2 | 实现 find_bingdian() 方法 | `focal_analyzer.py` | P0 | M | ⬜ | 0% | 2h | - | 识别失陷+煞星 | - |
| 2.3 | 实现 find_yaodian() 方法 | `focal_analyzer.py` | P0 | M | ⬜ | 0% | 2h | - | 识别庙旺+吉星 | - |
| 2.4 | 实现 find_zhibingdian() 方法 | `focal_analyzer.py` | P0 | M | ⬜ | 0% | 2h | - | 识别化忌天干 | - |
| 2.5 | 实现 find_zhijidian() 方法 | `focal_analyzer.py` | P0 | M | ⬜ | 0% | 2h | - | 识别六合三合 | - |
| 2.6 | 实现 SanfangSizhengAnalyzer | `/src/ziwei/analysis/specialized/sanfang_sizheng.py` | P0 | M | ⬜ | 0% | 4h | - | 三方四正分析正确 | - |
| 2.7 | 实现 JiagongAnalyzer 类 | `/src/ziwei/analysis/specialized/jiagong_analyzer.py` | P1 | M | ⬜ | 0% | 4h | - | 夹宫识别正确 | - |
| 2.8 | 实现 WuxingShengke 工具 | `/src/ziwei/utils/wuxing_shengke.py` | P1 | L | ⬜ | 0% | 3h | - | 五行生克判断正确 | - |
| 2.9 | 编写本命分析单元测试 | `/src/ziwei/tests/test_natal_analysis.py` | P0 | L | ⬜ | 0% | 3h | - | 所有测试通过 | - |
| 2.10 | Phase 2 验收 | - | P0 | L | ⬜ | 0% | 1h | - | 本命焦点分析可用 | - |

**Phase 2 里程碑**: ⬜ Day 7 本命分析可用（焦点、三方四正、夹宫）

---

### Phase 3: 大限分析系统 (Day 8-10)

| 序号 | 任务 | 文件路径 | 优先级 | 风险 | 状态 | 完成% | 预估 | 实际 | 验收标准 | 负责人 |
|------|------|----------|--------|------|------|-------|------|------|----------|--------|
| 3.1 | 实现 SihuaTracker 类 | `/src/ziwei/analysis/specialized/sihua_tracker.py` | P0 | H | ⬜ | 0% | 5h | - | 四化跟踪正确 | - |
| 3.2 | 实现 track_sihua_overlay() 方法 | `sihua_tracker.py` | P0 | M | ⬜ | 0% | 2h | - | 叠禄/叠忌识别 | - |
| 3.3 | 实现 check_hua_clash_bingdian() 方法 | `sihua_tracker.py` | P0 | M | ⬜ | 0% | 2h | - | 冲原局病点检测 | - |
| 3.4 | 扩展 ComprehensiveAnalyzer | `/src/ziwei/analysis/comprehensive_analyzer.py` | P0 | M | ⬜ | 0% | 3h | - | analyze_daxian_sihua() | - |
| 3.5 | 编写大限分析单元测试 | `/src/ziwei/tests/test_daxian_analysis.py` | P0 | L | ⬜ | 0% | 2h | - | 所有测试通过 | - |
| 3.6 | Phase 3 验收 | - | P0 | L | ⬜ | 0% | 1h | - | 大限四化分析可用 | - |

**Phase 3 里程碑**: ⬜ Day 10 大限分析可用（四化跟踪、应期预测）

---

### Phase 4: 流年分析系统 (Day 11-13)

| 序号 | 任务 | 文件路径 | 优先级 | 风险 | 状态 | 完成% | 预估 | 实际 | 验收标准 | 负责人 |
|------|------|----------|--------|------|------|-------|------|------|----------|--------|
| 4.1 | 实现 XionggeChecker 类 | `/src/ziwei/analysis/specialized/xiongege_checker.py` | P0 | H | ⬜ | 0% | 5h | - | 凶格识别正确 | - |
| 4.2 | 实现 check_qisha_chongfeng() 方法 | `xiongege_checker.py` | P0 | M | ⬜ | 0% | 2h | - | 七杀重逢检测 | - |
| 4.3 | 实现 check_yangtuo_diebing() 方法 | `xiongege_checker.py` | P0 | M | ⬜ | 0% | 2h | - | 羊陀迭并检测 | - |
| 4.4 | 实现 check_zhuluo_sanxian() 方法 | `xiongege_checker.py` | P0 | M | ⬜ | 0% | 2h | - | 竹罗三限检测 | - |
| 4.5 | 实现 LiuyueAnalyzer 类 | `/src/ziwei/analysis/specialized/liuyue_analyzer.py` | P1 | M | ⬜ | 0% | 5h | - | 流月分析正确 | - |
| 4.6 | 实现 analyze_liuyue() 方法 | `liuyue_analyzer.py` | P1 | M | ⬜ | 0% | 2h | - | 流月宫位计算 | - |
| 4.7 | 扩展 ComprehensiveAnalyzer | `comprehensive_analyzer.py` | P0 | M | ⬜ | 0% | 3h | - | analyze_liunian() | - |
| 4.8 | 编写流年分析单元测试 | `/src/ziwei/tests/test_liunian_analysis.py` | P0 | L | ⬜ | 0% | 2h | - | 所有测试通过 | - |
| 4.9 | Phase 4 验收 | - | P0 | L | ⬜ | 0% | 1h | - | 流年分析可用 | - |

**Phase 4 里程碑**: ⬜ Day 13 流年分析可用（凶格识别、流月分析）

---

### Phase 5: 集成测试与优化 (Day 14-15)

| 序号 | 任务 | 文件路径 | 优先级 | 风险 | 状态 | 完成% | 预估 | 实际 | 验收标准 | 负责人 |
|------|------|----------|--------|------|------|-------|------|------|----------|--------|
| 5.1 | 编写集成测试用例 | `/src/ziwei/tests/test_integration.py` | P0 | M | ⬜ | 0% | 4h | - | 覆盖所有模块 | - |
| 5.2 | 验证原著命例一 | `test_integration.py` | P0 | H | ⬜ | 0% | 2h | - | 分析结果符合原著 | - |
| 5.3 | 验证原著命例二 | `test_integration.py` | P0 | H | ⬜ | 0% | 2h | - | 分析结果符合原著 | - |
| 5.4 | 验证原著命例三 | `test_integration.py` | P0 | H | ⬜ | 0% | 2h | - | 分析结果符合原著 | - |
| 5.5 | 性能优化 | 相关文件 | P1 | M | ⬜ | 0% | 3h | - | 响应时间 < 1s | - |
| 5.6 | 代码重构 | 相关文件 | P2 | L | ⬜ | 0% | 2h | - | 代码质量提升 | - |
| 5.7 | 编写使用文档 | `/docs/analysis_usage.md` | P1 | L | ⬜ | 0% | 2h | - | 文档完整 | - |
| 5.8 | 最终验收测试 | - | P0 | M | ⬜ | 0% | 2h | - | 所有功能可用 | - |
| 5.9 | **基础系统完成** | - | P0 | L | ⬜ | 0% | - | - | 系统上线 | - |

**Phase 5 里程碑**: ⬜ Day 15 基础系统上线（通过所有测试、原著验证）

---

### Phase 6: 逢凶化吉模块 (Day 16-19)【新增】

| 序号 | 任务 | 文件路径 | 优先级 | 风险 | 状态 | 完成% | 预估 | 实际 | 验收标准 | 负责人 |
|------|------|----------|--------|------|------|-------|------|------|----------|--------|
| 6.1 | 创建 advisor 模块结构 | `/src/ziwei/advisor/__init__.py` | P0 | L | ⬜ | 0% | 1h | - | 模块结构清晰 | - |
| 6.2 | 实现 FengxiongJimingAnalyzer | `/src/ziwei/advisor/fengxiong_jiming.py` | P0 | H | ⬜ | 0% | 4h | - | 主分析器可用 | - |
| 6.3 | 实现方位吉凶计算 | `/src/ziwei/advisor/location_advisor.py` | P0 | M | ⬜ | 0% | 3h | - | 命宫子→吉方北/东北 | - |
| 6.4 | 实现移星换斗术 | `/src/ziwei/advisor/yixing_huandou.py` | P0 | H | ⬜ | 0% | 4h | - | 午不利→六合未→西南 | - |
| 6.5 | 实现趋吉避凶11法 | 各advisor类 | P0 | M | ⬜ | 0% | 8h | - | 覆盖原著第7152行 | - |
| 6.6 | 实现解灾12法 | 各advisor类 | P0 | M | ⬜ | 0% | 8h | - | 覆盖原著第7172行 | - |
| 6.7 | 实现建议文本生成器 | `/src/ziwei/advisor/text_generator.py` | P1 | M | ⬜ | 0% | 3h | - | 文本建议合理 | - |
| 6.8 | 编写改运模块测试 | `/src/ziwei/tests/test_jiming.py` | P0 | L | ⬜ | 0% | 3h | - | 覆盖率>80% | - |
| 6.9 | Phase 6 验收 | - | P0 | L | ⬜ | 0% | 1h | - | 改运分析可用 | - |

**Phase 6 里程碑**: ⬜ Day 19 逢凶化吉模块上线（方位计算、移星换斗、趋吉避凶）

---

## 四、更新版甘特图时间线（19天）

```
任务                Day 1  Day 4  Day 7  Day 10 Day 13 Day 16 Day 19
                  ├──────────────────────────────────────────────────┤
Phase 1 时间系统   ████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
 ├─ requirements   ██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
 ├─ TimingSystem     ░░████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
 ├─ LocationConv      ░░░░███░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
 ├─ DoujunCalc         ░░░░░███░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
 └─ 测试                ░░░░░░░░██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░

Phase 2 本命分析    ░░░░░░░░░░████████████░░░░░░░░░░░░░░░░░░░░░░░░░
 ├─ FocalAnalyzer    ░░░░░░░░░░████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
 ├─ SanfangSizheng    ░░░░░░░░░░░░░░███░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
 ├─ Jiagong            ░░░░░░░░░░░░░░░░███░░░░░░░░░░░░░░░░░░░░░░░░░░░
 ├─ WuxingShengke       ░░░░░░░░░░░░░░░░░░██░░░░░░░░░░░░░░░░░░░░░░░░
 └─ 测试                 ░░░░░░░░░░░░░░░░░░░░██░░░░░░░░░░░░░░░░░░░░░

Phase 3 大限分析    ░░░░░░░░░░░░░░░░░░░░░░████████░░░░░░░░░░░░░░░░░
 ├─ SihuaTracker     ░░░░░░░░░░░░░░░░░░░░░░████░░░░░░░░░░░░░░░░░░░░
 ├─ 扩展Analyzer      ░░░░░░░░░░░░░░░░░░░░░░░░░░██░░░░░░░░░░░░░░░░░
 └─ 测试               ░░░░░░░░░░░░░░░░░░░░░░░░░░░░██░░░░░░░░░░░░░░

Phase 4 流年分析    ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████████░░░░░░░░
 ├─ XionggeChecker   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████░░░░░░░░░░░░
 ├─ LiuyueAnalyzer    ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░███░░░░░░░░
 ├─ 扩展Analyzer       ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░█░░░░░░░
 └─ 测试                ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░██░░░░

Phase 5 集成测试    ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████████
 ├─ 集成测试         ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████░░
 ├─ 原著验证          ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░██
 ├─ 性能优化           ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░█
 └─ 最终验收            ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░█

Phase 6 逢凶化吉    ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████████████
 ├─ 模块结构          ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░█░░░░░░░░░░
 ├─ 核心分析器         ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████░░░░░░
 ├─ 方位计算            ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░███░░░░
 ├─ 移星换斗术          ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████░░
 ├─ 趋吉避凶11法        ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████
 ├─ 解灾12法            ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████
 └─ 测试                 ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░██
```

---

## 五、里程碑检查点（6个）

| 里程碑 | 日期 | 交付物 | 验收标准 | 状态 |
|--------|------|--------|----------|------|
| **M1** | Day 3 | Phase 1 完成 | 时间系统可用：虚岁、交接、斗君计算正确 | ⬜ |
| **M2** | Day 7 | Phase 2 完成 | 本命分析可用：病点/药点、三方四正、夹宫 | ⬜ |
| **M3** | Day 10 | Phase 3 完成 | 大限分析可用：四化跟踪、应期预测 | ⬜ |
| **M4** | Day 13 | Phase 4 完成 | 流年分析可用：凶格识别、流月分析 | ⬜ |
| **M5** | Day 15 | Phase 5 完成 | 基础系统上线：通过所有测试、原著验证 | ⬜ |
| **M6** | Day 19 | Phase 6 完成 | **完整系统上线**：含逢凶化吉、移星换斗 | ⬜ |

---

## 六、依赖关系图（6 Phase）

```
Phase 1: 基础时间系统
├── timing_system.py (虚岁、交接时间)
├── location_converter.py (时辰换算)
└── doujun_calculator.py (斗君计算)
    ├── 被 Phase 4 依赖（流月分析）
    └── 被 Phase 6 依赖（方位计算）

Phase 2: 本命分析
├── focal_analyzer.py (病点/药点)
├── sanfang_sizheng.py (三方四正)
├── jiagong_analyzer.py (夹宫)
└── wuxing_shengke.py (五行生克)
    ├── 被 Phase 3 依赖
    └── 被 Phase 6 依赖（移星换斗）

Phase 3: 大限分析
├── sihua_tracker.py (四化跟踪)
│   ├── 依赖 focal_analyzer
│   └── 依赖 wuxing_shengke
└── comprehensive_analyzer.py 扩展
    └── 被 Phase 4 依赖

Phase 4: 流年分析
├── xiongege_checker.py (凶格识别)
│   └── 依赖 sihua_tracker
├── liuyue_analyzer.py (流月分析)
│   └── 依赖 doujun_calculator
└── comprehensive_analyzer.py 扩展
    ├── 被 Phase 5 依赖
    └── 被 Phase 6 依赖

Phase 5: 集成测试
├── test_integration.py
│   └── 依赖所有分析模块
└── docs/analysis_usage.md

Phase 6: 逢凶化吉【新增】
├── advisor/fengxiong_jiming.py (主分析器)
├── advisor/location_advisor.py (方位吉凶)
├── advisor/yixing_huandou.py (移星换斗)
├── advisor/text_generator.py (建议文本)
└── tests/test_jiming.py
    ├── 依赖 Phase 1 (方位计算)
    ├── 依赖 Phase 2 (病点/药点)
    └── 依赖 Phase 4 (综合分析)
```

---

## 七、更新版风险矩阵

| 风险 | 可能性 | 影响 | 风险等级 | 应对措施 | 相关任务 |
|------|--------|------|----------|----------|----------|
| chinese-calendar不支持某些年份 | 中 | 高 | **H** | 准备备用农历库或手动表 | 1.1, 1.7 |
| 原著命例验证不通过 | 中 | 高 | **H** | 增加调试日志，逐条比对原著 | 5.2-5.4 |
| 时辰换算精度问题 | 低 | 中 | M | 使用 Decimal 高精度计算 | 1.6 |
| 斗君计算复杂度高 | 中 | 中 | M | 分步验证，确保逻辑正确 | 1.7 |
| **移星换斗术逻辑复杂** | 高 | 中 | **H** | 详细单元测试，多case验证 | 6.4 |
| **方位吉凶边界条件多** | 中 | 低 | M | 建立方位-地支映射表 | 6.3 |
| 性能不达标 | 低 | 中 | M | 使用缓存、优化算法 | 5.5 |

---

## 八、更新版文件清单（新增advisor模块）

### 新增文件（17 + 8 = 25个）

| 序号 | 文件路径 | 类型 | 所属Phase |
|------|----------|------|-----------|
| 1 | `/requirements.txt` | 配置 | Phase 1 |
| 2 | `/src/ziwei/core/timing_system.py` | 核心 | Phase 1 |
| 3 | `/src/ziwei/core/location_converter.py` | 核心 | Phase 1 |
| 4 | `/src/ziwei/core/doujun_calculator.py` | 核心 | Phase 1 |
| 5 | `/src/ziwei/tests/test_timing_system.py` | 测试 | Phase 1 |
| 6 | `/src/ziwei/analysis/specialized/focal_analyzer.py` | 分析 | Phase 2 |
| 7 | `/src/ziwei/analysis/specialized/sanfang_sizheng.py` | 分析 | Phase 2 |
| 8 | `/src/ziwei/analysis/specialized/jiagong_analyzer.py` | 分析 | Phase 2 |
| 9 | `/src/ziwei/utils/wuxing_shengke.py` | 工具 | Phase 2 |
| 10 | `/src/ziwei/tests/test_natal_analysis.py` | 测试 | Phase 2 |
| 11 | `/src/ziwei/analysis/specialized/sihua_tracker.py` | 分析 | Phase 3 |
| 12 | `/src/ziwei/tests/test_daxian_analysis.py` | 测试 | Phase 3 |
| 13 | `/src/ziwei/analysis/specialized/xiongege_checker.py` | 分析 | Phase 4 |
| 14 | `/src/ziwei/analysis/specialized/liuyue_analyzer.py` | 分析 | Phase 4 |
| 15 | `/src/ziwei/tests/test_liunian_analysis.py` | 测试 | Phase 4 |
| 16 | `/src/ziwei/tests/test_integration.py` | 测试 | Phase 5 |
| 17 | `/docs/analysis_usage.md` | 文档 | Phase 5 |
| **18** | **`/src/ziwei/advisor/__init__.py`** | **改运** | **Phase 6** |
| **19** | **`/src/ziwei/advisor/fengxiong_jiming.py`** | **改运** | **Phase 6** |
| **20** | **`/src/ziwei/advisor/location_advisor.py`** | **改运** | **Phase 6** |
| **21** | **`/src/ziwei/advisor/yixing_huandou.py`** | **改运** | **Phase 6** |
| **22** | **`/src/ziwei/advisor/text_generator.py`** | **改运** | **Phase 6** |
| **23** | **`/src/ziwei/advisor/star_advantage.py`** | **改运** | **Phase 6** |
| **24** | **`/src/ziwei/advisor/career_advisor.py`** | **改运** | **Phase 6** |
| **25** | **`/src/ziwei/tests/test_jiming.py`** | **测试** | **Phase 6** |

### 修改文件（2个）

| 序号 | 文件路径 | 修改内容 | 所属Phase |
|------|----------|----------|-----------|
| 1 | `/src/ziwei/analysis/comprehensive_analyzer.py` | 扩展大限、流年、改运接口 | Phase 3, 4, 6 |
| 2 | `/src/ziwei/__init__.py` | 导出新增模块 | Phase 5 |

---

## 九、详细验收标准汇总

### 时间系统验收
- [ ] 虚岁计算：1990年出生，2026年 = 37虚岁
- [ ] 大限交接：每年出生月日时（非春节）
- [ ] 流年交接：每年农历正月初一（非立春）
- [ ] 小限计算：寅年生人，37虚岁在辰宫
- [ ] 斗君计算：寅年6月戌时生，2026年斗君在亥宫

### 本命分析验收
- [ ] 病点识别：检测到命宫主星失陷+擎羊
- [ ] 药点识别：检测到迁移宫紫微庙旺
- [ ] 三方四正：子午宫的三方为申辰，四正为午
- [ ] 夹宫识别：日月夹命检测到太阳+太阴夹命宫

### 大限分析验收
- [ ] 四化叠用：检测到本命忌+大限忌在同宫
- [ ] 冲原局病点：检测到化忌入原局病点宫

### 流年分析验收
- [ ] 七杀重逢：检测到七杀在命宫+七杀在大限/流年
- [ ] 羊陀迭并：检测到原局羊陀+流年羊陀同宫
- [ ] 竹罗三限：检测到杀破狼在三层都出现
- [ ] 流月分析：能正确计算每个月的流月宫位

### 逢凶化吉验收【新增】
- [ ] **方位计算**：命宫在子宫，吉方为北/东北
- [ ] **移星换斗术**：午宫不利，六合在未，建议西南方向
- [ ] **趋吉避凶建议**：针对病点给出 actionable 建议
- [ ] **解灾方法推荐**：根据预测灾厄类型给出对应解法
- [ ] **六合表验证**：子丑、寅亥、卯戌、辰酉、巳申、午未

---

## 十、每日进度更新模板

```markdown
## 日期：2026-04-XX

### 今日完成 ✅
- [x] 任务 1.2 (TimingSystem类) - 100%
- [x] 任务 1.3 (大限交接) - 100%

### 进行中 🔄
- [ ] 任务 1.4 (流年交接) - 50%

### 阻塞 ⏸️
- 无

### 明日计划 📋
- 完成 1.4、1.5、1.6

### 工时统计 ⏱️
| Phase | 预估 | 实际 | 偏差 |
|-------|------|------|------|
| Phase 1 | 18.5h | 16h | -2.5h |

### 风险更新 ⚠️
- 无新增风险
```

---

## 十一、关键路径分析

```
关键路径（影响总工期的最长路径）：

Phase 1: 1.1 → 1.2 → 1.7 → 1.9 → 1.10 (Day 1-3)
    ↓
Phase 2: 2.1 → 2.6 → 2.9 → 2.10 (Day 4-7)
    ↓
Phase 3: 3.1 → 3.4 → 3.5 → 3.6 (Day 8-10)
    ↓
Phase 4: 4.1 → 4.7 → 4.8 → 4.9 (Day 11-13)
    ↓
Phase 5: 5.1 → 5.2-5.4 → 5.8 → 5.9 (Day 14-15)
    ↓
Phase 6: 6.2 → 6.4 → 6.5-6.6 → 6.8 → 6.9 (Day 16-19)

关键路径总时长：19天
并行任务：
- 1.6 (LocationConverter) 可与 1.2 并行
- 2.7-2.8 可与 2.1 并行
- 4.5-4.6 可与 4.1 并行
- 6.3 可与 6.2 并行
- 6.5-6.6 可部分并行
```

---

## 十二、完整系统架构图

```
ziwei/
├── core/                      # 基础时间系统 (Phase 1)
│   ├── timing_system.py
│   ├── location_converter.py
│   └── doujun_calculator.py
├── analysis/
│   ├── specialized/           # 专项分析器 (Phase 2-4)
│   │   ├── focal_analyzer.py        # Phase 2
│   │   ├── sanfang_sizheng.py     # Phase 2
│   │   ├── jiagong_analyzer.py      # Phase 2
│   │   ├── sihua_tracker.py         # Phase 3
│   │   ├── xiongege_checker.py      # Phase 4
│   │   └── liuyue_analyzer.py       # Phase 4
│   └── comprehensive_analyzer.py  # Phase 3, 4, 6
├── advisor/                   # 【新增】逢凶化吉 (Phase 6)
│   ├── __init__.py
│   ├── fengxiong_jiming.py    # 主分析器
│   ├── location_advisor.py    # 方位吉凶
│   ├── yixing_huandou.py      # 移星换斗
│   ├── text_generator.py      # 文本生成
│   ├── star_advantage.py      # 星曜利弊
│   └── career_advisor.py      # 职业建议
├── utils/                     # 工具类 (Phase 2)
│   └── wuxing_shengke.py
└── tests/                     # 测试 (Phase 1-6)
    ├── test_timing_system.py
    ├── test_natal_analysis.py
    ├── test_daxian_analysis.py
    ├── test_liunian_analysis.py
    ├── test_integration.py
    └── test_jiming.py         # 【新增】Phase 6
```

---

## 十三、确认与开始

### 计划摘要
- ✅ 61个任务（含Phase 6新增的9个）
- ✅ 6个Phase，19天工期
- ✅ 项目管理字段完整（优先级、风险、状态、工时）
- ✅ 甘特图时间线更新
- ✅ 6个里程碑检查点
- ✅ 依赖关系图（含Phase 6）
- ✅ 风险矩阵更新
- ✅ 25个新增文件清单
- ✅ 详细验收标准
- ✅ 每日进度模板
- ✅ 关键路径分析
- ✅ 完整系统架构图

### 下一步行动
**确认此完善版任务追踪表后，即可开始 Phase 1.1（创建 requirements.txt）**

---

**完善版任务追踪表已就绪，包含Phase 6逢凶化吉模块、项目管理字段、甘特图和完整验收标准。**
