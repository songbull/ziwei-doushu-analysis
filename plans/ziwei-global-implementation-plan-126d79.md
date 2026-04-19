# 紫微斗数分析（全球版）实施计划

以 ziwei_calculator.py 为基础，在新建文件夹"紫微斗数分析（全球版）"中整合全部6个Phase计划（61个任务），实施完整的紫微斗数分析系统。

---

## 一、项目初始化（Day 0 - 准备阶段）

### 任务 0.1: 创建项目文件夹结构

```bash
# 创建主文件夹
/Users/bullsong/Desktop/紫微斗数分析（全球版）/

# 创建子目录结构
紫微斗数分析（全球版）/
├── src/
│   ├── ziwei/
│   │   ├── core/          # Phase 1: 时间系统
│   │   ├── analysis/
│   │   │   └── specialized/   # Phase 2-4: 分析器
│   │   ├── advisor/       # Phase 6: 逢凶化吉
│   │   ├── utils/         # 工具类
│   │   └── tests/         # 测试文件
│   └── data/              # 知识库数据
├── docs/                  # 文档
├── plans/                 # 计划文件（复制）
└── requirements.txt       # 依赖
```

### 任务 0.2: 复制核心文件清单

| 序号 | 源文件路径 | 目标路径 | 说明 |
|------|------------|----------|------|
| 1 | `/src/ziwei_calculator.py` | `/src/ziwei_calculator.py` | 核心计算器 |
| 2 | `/data/knowledge_base/` | `/src/data/knowledge_base/` | 知识库JSON |
| 3 | `/data/ziwei_rules.db` | `/src/data/ziwei_rules.db` | 规则数据库 |
| 4 | `/utils/` | `/src/utils/` | 现有工具类 |
| 5 | `/__init__.py` | `/src/ziwei/__init__.py` | 包初始化 |

### 任务 0.3: 整合计划文件

将以下计划文件复制到 `/plans/` 目录：
- `ziwei-master-plan-integrated-126d79.md`（总计划）
- `ziwei-tracking-plan-enhanced-126d79.md`（追踪表）
- `ziwei-fengxiong-jiming-plan-126d79.md`（逢凶化吉）

---

## 二、完整实施路线图（61任务 / 19天）

### Phase 1: 基础时间系统 (Day 1-3)

| 序号 | 任务 | 文件 | 状态 | 验收标准 |
|------|------|------|------|----------|
| 1.1 | 创建 requirements.txt | `/requirements.txt` | ⬜ | chinese-calendar>=1.9.0 |
| 1.2 | 实现 TimingSystem 类 | `core/timing_system.py` | ⬜ | 虚岁计算正确 |
| 1.3 | 实现大限交接时间 | `timing_system.py` | ⬜ | 以生日为界 |
| 1.4 | 实现流年交接时间 | `timing_system.py` | ⬜ | 以正月初一为界 |
| 1.5 | 实现小限宫位计算 | `timing_system.py` | ⬜ | 男顺女逆 |
| 1.6 | 实现 LocationConverter | `core/location_converter.py` | ⬜ | 经度→时辰换算 |
| 1.7 | 实现 DoujunCalculator | `core/doujun_calculator.py` | ⬜ | 斗君计算正确 |
| 1.8 | 实现流月/流日/流时 | `doujun_calculator.py` | ⬜ | 从斗宫顺行 |
| 1.9 | 编写时间系统测试 | `tests/test_timing_system.py` | ⬜ | 覆盖率>80% |
| 1.10 | Phase 1 验收 | - | ⬜ | 时间计算验证 |

**Day 3 里程碑**: ✅ 时间系统可用

---

### Phase 2: 本命分析系统 (Day 4-7)

| 序号 | 任务 | 文件 | 状态 | 验收标准 |
|------|------|------|------|----------|
| 2.1 | 实现 FocalAnalyzer 类 | `analysis/specialized/focal_analyzer.py` | ⬜ | 病点/药点识别 |
| 2.2 | 实现 find_bingdian() | `focal_analyzer.py` | ⬜ | 失陷+煞星 |
| 2.3 | 实现 find_yaodian() | `focal_analyzer.py` | ⬜ | 庙旺+吉星 |
| 2.4 | 实现 find_zhibingdian() | `focal_analyzer.py` | ⬜ | 化忌天干 |
| 2.5 | 实现 find_zhijidian() | `focal_analyzer.py` | ⬜ | 六合三合 |
| 2.6 | 实现 SanfangSizhengAnalyzer | `analysis/specialized/sanfang_sizheng.py` | ⬜ | 三方四正分析 |
| 2.7 | 实现 JiagongAnalyzer | `analysis/specialized/jiagong_analyzer.py` | ⬜ | 夹宫识别 |
| 2.8 | 实现 WuxingShengke | `utils/wuxing_shengke.py` | ⬜ | 五行生克 |
| 2.9 | 编写本命分析测试 | `tests/test_natal_analysis.py` | ⬜ | 测试通过 |
| 2.10 | Phase 2 验收 | - | ⬜ | 本命分析可用 |

**Day 7 里程碑**: ✅ 本命分析可用

---

### Phase 3: 大限分析系统 (Day 8-10)

| 序号 | 任务 | 文件 | 状态 | 验收标准 |
|------|------|------|------|----------|
| 3.1 | 实现 SihuaTracker 类 | `analysis/specialized/sihua_tracker.py` | ⬜ | 四化跟踪 |
| 3.2 | 实现 track_sihua_overlay() | `sihua_tracker.py` | ⬜ | 叠禄/叠忌 |
| 3.3 | 实现 check_hua_clash_bingdian() | `sihua_tracker.py` | ⬜ | 冲原局病点 |
| 3.4 | 扩展 ComprehensiveAnalyzer | `analysis/comprehensive_analyzer.py` | ⬜ | analyze_daxian_sihua() |
| 3.5 | 编写大限分析测试 | `tests/test_daxian_analysis.py` | ⬜ | 测试通过 |
| 3.6 | Phase 3 验收 | - | ⬜ | 大限分析可用 |

**Day 10 里程碑**: ✅ 大限分析可用

---

### Phase 4: 流年分析系统 (Day 11-13)

| 序号 | 任务 | 文件 | 状态 | 验收标准 |
|------|------|------|------|----------|
| 4.1 | 实现 XionggeChecker 类 | `analysis/specialized/xiongege_checker.py` | ⬜ | 凶格识别 |
| 4.2 | 实现 check_qisha_chongfeng() | `xiongege_checker.py` | ⬜ | 七杀重逢 |
| 4.3 | 实现 check_yangtuo_diebing() | `xiongege_checker.py` | ⬜ | 羊陀迭并 |
| 4.4 | 实现 check_zhuluo_sanxian() | `xiongege_checker.py` | ⬜ | 竹罗三限 |
| 4.5 | 实现 LiuyueAnalyzer 类 | `analysis/specialized/liuyue_analyzer.py` | ⬜ | 流月分析 |
| 4.6 | 实现 analyze_liuyue() | `liuyue_analyzer.py` | ⬜ | 流月宫位 |
| 4.7 | 扩展 ComprehensiveAnalyzer | `comprehensive_analyzer.py` | ⬜ | analyze_liunian() |
| 4.8 | 编写流年分析测试 | `tests/test_liunian_analysis.py` | ⬜ | 测试通过 |
| 4.9 | Phase 4 验收 | - | ⬜ | 流年分析可用 |

**Day 13 里程碑**: ✅ 流年分析可用

---

### Phase 5: 集成测试与优化 (Day 14-15)

| 序号 | 任务 | 文件 | 状态 | 验收标准 |
|------|------|------|------|----------|
| 5.1 | 编写集成测试用例 | `tests/test_integration.py` | ⬜ | 覆盖所有模块 |
| 5.2 | 验证原著命例一 | `test_integration.py` | ⬜ | 符合原著 |
| 5.3 | 验证原著命例二 | `test_integration.py` | ⬜ | 符合原著 |
| 5.4 | 验证原著命例三 | `test_integration.py` | ⬜ | 符合原著 |
| 5.5 | 性能优化 | 相关文件 | ⬜ | 响应<1s |
| 5.6 | 代码重构 | 相关文件 | ⬜ | 质量提升 |
| 5.7 | 编写使用文档 | `docs/analysis_usage.md` | ⬜ | 文档完整 |
| 5.8 | 最终验收测试 | - | ⬜ | 系统上线 |

**Day 15 里程碑**: ✅ 基础系统上线

---

### Phase 6: 逢凶化吉模块 (Day 16-19)【全球版特色】

| 序号 | 任务 | 文件 | 状态 | 验收标准 |
|------|------|------|------|----------|
| 6.1 | 创建 advisor 模块结构 | `advisor/__init__.py` | ⬜ | 模块结构清晰 |
| 6.2 | 实现 FengxiongJimingAnalyzer | `advisor/fengxiong_jiming.py` | ⬜ | 主分析器可用 |
| 6.3 | 实现方位吉凶计算 | `advisor/location_advisor.py` | ⬜ | 命宫子→吉方北/东北 |
| 6.4 | 实现移星换斗术 | `advisor/yixing_huandou.py` | ⬜ | 午不利→六合未→西南 |
| 6.5 | 实现趋吉避凶11法 | 各advisor类 | ⬜ | 原著第7152行 |
| 6.6 | 实现解灾12法 | 各advisor类 | ⬜ | 原著第7172行 |
| 6.7 | 实现建议文本生成器 | `advisor/text_generator.py` | ⬜ | 文本建议合理 |
| 6.8 | 编写改运模块测试 | `tests/test_jiming.py` | ⬜ | 覆盖率>80% |
| 6.9 | Phase 6 验收 | - | ⬜ | 改运分析可用 |

**Day 19 里程碑**: ✅ 全球版完整系统上线

---

## 三、文件复制详细清单

### 核心计算器文件（必须复制）
```
源: /Users/bullsong/Desktop/紫微斗数算命（正确版）/src/ziwei_calculator.py
目标: /Users/bullsong/Desktop/紫微斗数分析（全球版）/src/ziwei_calculator.py
说明: 排盘计算核心，所有分析层的基础
```

### 数据文件（必须复制）
```
源: /data/knowledge_base/jingcheng_knowledge.json
目标: /src/data/knowledge_base/jingcheng_knowledge.json
说明: 星曜知识库

源: /data/knowledge_base/star_brightness_7level.json
目标: /src/data/knowledge_base/star_brightness_7level.json
说明: 七级庙旺平陷

源: /data/ziwei_rules.db (如果存在)
目标: /src/data/ziwei_rules.db
说明: 规则数据库
```

### 现有工具类（选择性复制）
```
源: /src/ziwei/utils/*.py
目标: /src/ziwei/utils/
说明: 保留现有工具，在此基础上新增
```

### 计划文件（复制到 plans/）
```
源: /Users/bullsong/.windsurf/plans/ziwei-master-plan-integrated-126d79.md
目标: /plans/ziwei-master-plan-integrated-126d79.md

源: /Users/bullsong/.windsurf/plans/ziwei-tracking-plan-enhanced-126d79.md
目标: /plans/ziwei-tracking-plan-enhanced-126d79.md

源: /Users/bullsong/.windsurf/plans/ziwei-fengxiong-jiming-plan-126d79.md
目标: /plans/ziwei-fengxiong-jiming-plan-126d79.md
```

---

## 四、实施执行步骤

### Step 0: 项目初始化
1. 创建文件夹 `/Users/bullsong/Desktop/紫微斗数分析（全球版）/`
2. 创建子目录结构
3. 复制核心文件（calculator.py + 数据文件）
4. 复制计划文件到 plans/

### Step 1: Phase 1 实施 (Day 1-3)
1. 创建 requirements.txt
2. 实现 TimingSystem（虚岁、交接时间）
3. 实现 LocationConverter（经度换算）
4. 实现 DoujunCalculator（斗君计算）
5. 编写测试

### Step 2: Phase 2 实施 (Day 4-7)
1. 实现 FocalAnalyzer（病点/药点）
2. 实现 SanfangSizhengAnalyzer（三方四正）
3. 实现 JiagongAnalyzer（夹宫）
4. 实现 WuxingShengke（五行生克）
5. 编写测试

### Step 3: Phase 3 实施 (Day 8-10)
1. 实现 SihuaTracker（四化跟踪）
2. 实现四化叠用检测
3. 实现冲原局病点检测
4. 扩展 ComprehensiveAnalyzer
5. 编写测试

### Step 4: Phase 4 实施 (Day 11-13)
1. 实现 XionggeChecker（凶格识别）
2. 实现 LiuyueAnalyzer（流月分析）
3. 扩展 ComprehensiveAnalyzer
4. 编写测试

### Step 5: Phase 5 实施 (Day 14-15)
1. 集成测试
2. 原著命例验证
3. 性能优化
4. 文档编写

### Step 6: Phase 6 实施 (Day 16-19)
1. 创建 advisor 模块
2. 实现方位吉凶计算
3. 实现移星换斗术
4. 实现趋吉避凶11法
5. 实现解灾12法
6. 编写测试

---

## 五、关键验收标准

### 基础功能验收
- [ ] 虚岁计算：1990年出生，2026年 = 37虚岁
- [ ] 斗君计算：寅年6月戌时生，2026年斗君在亥宫
- [ ] 病点识别：检测到命宫主星失陷+擎羊
- [ ] 四化叠用：检测到本命忌+大限忌在同宫
- [ ] 七杀重逢：检测到七杀在命宫+七杀在大限/流年

### 全球版特色验收
- [ ] **方位计算**：命宫在子宫，吉方为北/东北
- [ ] **移星换斗术**：午宫不利，六合在未，建议西南方向
- [ ] **六合表验证**：子丑、寅亥、卯戌、辰酉、巳申、午未
- [ ] **解灾方法**：根据预测灾厄类型给出对应解法

---

## 六、确认与开始

### 计划确认清单
- ✅ 新文件夹路径：`/Users/bullsong/Desktop/紫微斗数分析（全球版）/`
- ✅ 核心基础：`ziwei_calculator.py` + 数据文件
- ✅ 总任务数：61个任务（6个Phase）
- ✅ 总工期：19天
- ✅ 特色模块：逢凶化吉（Phase 6）

### 下一步行动
**确认后开始执行 Step 0（项目初始化）：**
1. 创建文件夹结构
2. 复制核心文件
3. 创建 requirements.txt
4. 开始 Phase 1.1

---

**紫微斗数分析（全球版）实施计划已就绪，确认后立即开始项目初始化。**
