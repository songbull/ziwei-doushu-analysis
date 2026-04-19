# 紫微斗数逢凶化吉与改命计划

基于《紫微斗数精成》第十六章，构建完整的趋吉避凶与解灾改运分析模块。

---

## 一、原著核心内容

### 1.1 第十六章结构（第7141-7255行）

| 章节 | 内容 | 行号 |
|------|------|------|
| 第一节 | 改运及趋吉避凶 | 7142-7166 |
| 第二节 | 略谈解灾 | 7167-7184 |
| 附录二 | 了凡的故事 | 7196-7255 |

### 1.2 核心原则

> **"改运、趋吉避凶，是圣人制易的主要目的。人的命运是固有规律，是不易改变的，但是，我们可在知命的前提下，充分利用有利的因素，避开不利因素，利用不同的时空点和外部环境来改变宇宙影响力，从而达到趋吉避凶的目的。"**（第7143行）

---

## 二、趋吉避凶11法（第7152-7164行）

### 方法1：星曜利弊转化
- **原理**：善用星曜有利方面，避开不利方面
- **示例**：空劫不利投资，但利创作、开发新产品
- **实现**：`StarAdvantageConverter` 类

### 方法2：职业选择优化
- **原理**：根据命盘选择适合职业
- **实现**：`CareerRecommendation` 类

### 方法3：配偶选择
- **原理**：夫妻宫与事业宫成一线，互相影响
- **建议**：晚婚、先公证、分床、离婚再寻
- **实现**：`MarriageAdvisor` 类

### 方法4：居住地选择
- **原理**：选择命盘中最吉宫位方位居住
- **优先顺序**：命宫、身宫、紫微星落宫、五行局所属宫位
- **实现**：`LocationAdvisor` 类

### 方法5：遵纪守法
- **适用**：命里有牢狱官灾者
- **实现**：`LegalRiskAdvisor` 类

### 方法6：姓名五行配合
- **原理**：名字五行配合命宫五行局
- **实现**：`NameWuxingAdvisor` 类

### 方法7：子女化解
- **原理**：克子女者可认义父义母、寄养、分离
- **实现**：`ChildrenRelationAdvisor` 类

### 方法8：宫度发展策略
- **原理**：利用命局或运限中最好的宫度发展
- **实现**：`PalaceDevelopmentAdvisor` 类

### 方法9：杀破狼限运应对
- **原理**：杀破狼限运宜开创、读书、学技艺
- **实现**：`ShapolangStrategy` 类

### 方法10：限运进退策略
- **好运时**：把握机遇，创造更好成效
- **坏运时**：以退为守，不要妄动
- **实现**：`TimingStrategy` 类

### 方法11：身心修炼
- **原理**：体内阴阳五行常趋平衡
- **方法**：皈依佛道、念准提咒、忏悔改过
- **实现**：`SpiritualPracticeGuide` 类

---

## 三、解灾12法（第7172-7184行）

### 解灾1：方位规避
- **方法**：不到命局、大小限均凶的方位活动
- **吉方选择**：命宫三方四正、紫微星、天喜星宫位
- **实现**：`AvoidanceAdvisor` 类

### 解灾2：凶星避忌
- **依据**：第九章凶星避忌规则
- **实现**：`EvilStarAvoidance` 类

### 解灾3：起居方位调整
- **方法**：床位、办公位、旅游方位选择吉宫
- **实现**：`DailyPositionAdvisor` 类

### 解灾4：守势策略
- **方法**：有灾年月不动不干，采取守势
- **特殊**：牢灾官司者遵纪守法
- **血光灾**：捐血化解
- **实现**：`ConservativeStrategy` 类

### 解灾5：交友谨慎
- **适用**：奴仆宫凶煞星多者
- **方法**：不乱交朋友，不合伙
- **实现**：`SocialRelationAdvisor` 类

### 解灾6：言语谨慎
- **适用**：口舌是非预测
- **方法**：不妄言，不争执
- **实现**：`SpeechAdvisor` 类

### 解灾7：破财解灾
- **方法**：不做大生意、转移钱财、购置不动产、施舍捐赠
- **原理**：舍财救命
- **实现**：`WealthDispersionAdvisor` 类

### 解灾8：移星换斗术
- **原理**：利用六合宫化解凶宫
- **方法**：到相合之宫避难、请相合属相人帮助、安放相合属相物品
- **条件**：相合宫必须吉而无破
- **实现**：`YixingHuandou` 类（核心算法）

### 解灾9：风水布局
- **方法**：吉方开坑埋吉星之物、挂八卦镜
- **实现**：`FengshuiAdvisor` 类

### 解灾10：放生解灾
- **时间**：有灾年前一年底或生日当天
- **地点**：吉方
- **对象**：龟、鳖等
- **实现**：`ReleaseAdvisor` 类

### 解灾11：医疗预防
- **方法**：提前体检、积极治疗
- **医生选择**：流月/日化科所在宫方位、该宫属相医生
- **实现**：`MedicalAdvisor` 类

### 解灾12：随机预测验证
- **方法**：用日历年月日时起紫微盘验证近运
- **配合**：六爻、奇门遁甲
- **实现**：`RandomPrediction` 类

---

## 四、移星换斗术详解（第7180行）

### 核心原理
> **"命盘或岁限某宫对我不利，就利用与该宫相合（六合）的宫或与岁限天干相合之宫进行化解，贪合忘克之意。"**

### 六合表
| 地支 | 六合 |
|------|------|
| 子 | 丑 |
| 寅 | 亥 |
| 卯 | 戌 |
| 辰 | 酉 |
| 巳 | 申 |
| 午 | 未 |

### 化解方法
1. **方位化解**：到相合之宫方位避难
2. **人际化解**：请相合之宫属相的人帮助
3. **物品化解**：在居室相合方位安床、挂该宫属相动物图画
4. **随身化解**：佩戴相合宫属相动物玩具

### 注意事项
- 相合之宫必须吉而无破
- 若六合宫不吉，可选用三合宫
- 实施前需验证宫位吉凶

---

## 五、了凡四训改命哲学（第7196-7255行）

### 核心教义
1. **命由我造，福由我求**
2. **积善之家，必有余庆**
3. **改过之法**：发羞耻心、畏惧心、勇猛心
4. **积善之方**：与人为善、爱敬存心、成人之美等十法

### 系统应用
- `LifeImprovementGuide`：生成改命指导文本
- `MeritCalculator`：计算积德行善建议
- `SelfReflectionPrompt`：自我反省提示

---

## 六、技术实现规划

### 6.1 新增模块结构

```
src/ziwei/advisor/                    # 改运建议系统
├── __init__.py
├── fengxiong_jiming.py               # 主入口：逢凶化吉分析器
├── star_advantage.py                 # 星曜利弊转化
├── career_advisor.py                 # 职业选择建议
├── marriage_advisor.py               # 配偶选择建议
├── location_advisor.py               # 居住方位建议
├── name_wuxing.py                    # 姓名五行建议
├── children_relation.py              # 子女关系化解
├── palace_development.py             # 宫度发展策略
├── shapolang_strategy.py             # 杀破狼应对
├── timing_strategy.py                # 限运进退策略
├── avoidance_advisor.py              # 方位规避
├── wealth_dispersion.py               # 破财解灾
├── yixing_huandou.py                 # 移星换斗术
├── fengshui_advisor.py               # 风水布局
├── release_advisor.py                # 放生建议
├── medical_advisor.py                 # 医疗预防
├── legal_risk.py                     # 法律风险
├── speech_advisor.py                 # 言语谨慎
├── social_relation.py                # 社交关系
├── spiritual_guide.py                # 身心修炼指导
└── text_generator.py                 # 建议文本生成器
```

### 6.2 核心类设计

```python
# advisor/fengxiong_jiming.py

class FengxiongJimingAnalyzer:
    """逢凶化吉与改命分析器"""
    
    def __init__(self, calculator: ZiweiCalculator):
        self.calc = calculator
        self.focal_analyzer = FocalAnalyzer(calculator)
        self.timing_system = TimingSystem()
        
    def analyze(self, 
                natal_plate: Dict,
                current_age: int,
                focus_issues: List[str]) -> JimingResult:
        """
        分析逢凶化吉策略
        
        Returns:
            JimingResult 包含：
            - 当前运势评估
            - 趋吉避凶建议列表
            - 解灾方法列表
            - 方位选择建议
            - 行动指南
        """
        pass
    
    def get_lucky_directions(self, 
                               natal_plate: Dict,
                               current_daxian: Dict) -> List[Dict]:
        """获取吉利方位"""
        pass
    
    def get_avoid_directions(self,
                             natal_plate: Dict,
                             current_daxian: Dict,
                             liunian_year: int) -> List[Dict]:
        """获取需要规避的方位"""
        pass
    
    def yixing_huandou(self,
                       unlucky_palace: str,
                       natal_plate: Dict) -> Dict:
        """
        移星换斗术
        
        返回：{
            "六合宫": str,
            "六合方位": str,
            "六合属相": str,
            "化解方法": List[str],
            "验证六合宫吉凶": Dict
        }
        """
        pass
```

### 6.3 数据库扩展

```python
# 六合表
LIUHE = {
    "子": "丑", "丑": "子",
    "寅": "亥", "亥": "寅",
    "卯": "戌", "戌": "卯",
    "辰": "酉", "酉": "辰",
    "巳": "申", "申": "巳",
    "午": "未", "未": "午"
}

# 方位表
DIRECTIONS = {
    "子": "北", "丑": "东北", "寅": "东北",
    "卯": "东", "辰": "东南", "巳": "东南",
    "午": "南", "未": "西南", "申": "西南",
    "酉": "西", "戌": "西北", "亥": "西北"
}

# 生肖表
ZODIAC = {
    "子": "鼠", "丑": "牛", "寅": "虎", "卯": "兔",
    "辰": "龙", "巳": "蛇", "午": "马", "未": "羊",
    "申": "猴", "酉": "鸡", "戌": "狗", "亥": "猪"
}
```

---

## 七、实施任务

### Phase 6: 逢凶化吉模块（3-4天）

| 序号 | 任务 | 文件 | 预计时间 | 依赖 |
|------|------|------|----------|------|
| 6.1 | 创建 advisor 模块结构 | `advisor/__init__.py` | 1h | Phase 5 |
| 6.2 | 实现 FengxiongJimingAnalyzer | `fengxiong_jiming.py` | 4h | 6.1 |
| 6.3 | 实现方位吉凶计算 | `location_advisor.py` | 3h | 6.2 |
| 6.4 | 实现移星换斗术 | `yixing_huandou.py` | 4h | 6.3 |
| 6.5 | 实现趋吉避凶11法 | 各advisor类 | 8h | 6.4 |
| 6.6 | 实现解灾12法 | 各advisor类 | 8h | 6.5 |
| 6.7 | 实现建议文本生成器 | `text_generator.py` | 3h | 6.6 |
| 6.8 | 编写测试 | `tests/test_jiming.py` | 3h | 6.7 |
| 6.9 | Phase 6 验收 | - | 1h | 6.8 |

---

## 八、整合到主计划

### 8.1 ComprehensiveAnalyzer 扩展

```python
class ComprehensiveAnalyzer:
    def __init__(self, calculator: ZiweiCalculator):
        # 原有分析器
        self.focal_analyzer = FocalAnalyzer(calculator)
        self.sihua_tracker = SihuaTracker(calculator)
        # ... 其他分析器
        
        # 新增改运分析器
        self.jiming_analyzer = FengxiongJimingAnalyzer(calculator)
    
    def get_jiming_advice(self,
                         natal_plate: Dict,
                         current_age: int) -> JimingResult:
        """获取逢凶化吉建议"""
        return self.jiming_analyzer.analyze(
            natal_plate, current_age
        )
```

### 8.2 报告生成扩展

```python
# 报告新增章节
REPORT_SECTIONS = [
    "本命焦点问题分析",
    "大限四化跟踪",
    "流年重叠冲分析",
    "岁限凶格预警",
    "【逢凶化吉与改运建议】",  # 新增
    "   - 当前运势评估",
    "   - 趋吉避凶方法",
    "   - 解灾建议",
    "   - 方位选择",
    "   - 移星换斗术",
    "   - 长期改运策略",
]
```

---

## 九、验收标准

- [ ] 方位吉凶计算正确：命宫在子宫，吉方为北/东北
- [ ] 移星换斗术：午宫不利，六合在未，建议西南方向
- [ ] 趋吉避凶建议生成：针对病点给出 actionable 建议
- [ ] 解灾方法推荐：根据预测灾厄类型给出对应解法
- [ ] 了凡四训文本生成：提供改过积善指导
- [ ] 整合报告：主计划报告包含改运章节

---

## 十、主计划更新

### 10.1 总任务数更新
- 原52个任务 + 新增9个任务 = **61个任务**
- 预计工期：11-15天 + 3-4天 = **14-19天**

### 10.2 Phase 列表更新
1. Phase 1: 基础时间系统 (2-3天)
2. Phase 2: 本命分析系统 (3-4天)
3. Phase 3: 大限分析系统 (2-3天)
4. Phase 4: 流年分析系统 (2-3天)
5. Phase 5: 集成测试与优化 (2天)
6. **Phase 6: 逢凶化吉模块 (3-4天)** ← 新增

---

**本计划已完整，确认后开始整合到主计划文件。**
