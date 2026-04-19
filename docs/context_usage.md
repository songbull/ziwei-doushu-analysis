# 命盘上下文管理器使用指南

## 概述

命盘上下文管理器提供统一的排盘结果管理和依赖注入机制，让所有模块都能方便地访问排盘数据。

## 核心概念

### 1. PlateContext - 命盘上下文
包含所有排盘相关的数据：
- `calculator`: ZiweiCalculator 实例
- `plate_data`: ChartData 对象（排盘结果）
- `birth_data`: 出生数据字典
- 提供便捷访问方法（`get_palace()`, `get_ming_gong()` 等）

### 2. PlateContextManager - 全局管理器
管理全局唯一的命盘上下文：
- `initialize()`: 初始化全局上下文
- `get_context()`: 获取当前上下文
- `is_initialized()`: 检查是否已初始化

### 3. PlateDependentModule - 模块基类
所有依赖排盘数据的模块都继承此类：
- 自动获取当前上下文
- 提供便捷属性访问（`plate_data`, `calculator`, `birth_data`）
- 提供便捷方法（`get_palace()`, `get_ming_gong()` 等）

## 使用方式

### 方式一：全局初始化（推荐）

```python
from ziwei_calculator import ZiweiCalculator
from ziwei.core.context import PlateContextManager

# 1. 在应用启动时初始化上下文
calc = ZiweiCalculator()
birth_data = {"year": 1985, "month": 8, "day": 12, "hour": 20}
PlateContextManager.initialize(calc, birth_data)

# 2. 之后任何模块都可以自动获取上下文
from ziwei.advisor.marriage_advisor import MarriageAdvisor
advisor = MarriageAdvisor()  # 自动从全局获取数据
advice = advisor.analyze_marriage()
```

### 方式二：显式传递上下文

```python
from ziwei.core.context import PlateContextManager, PlateContext

# 创建上下文
context = PlateContextManager.initialize(calc, birth_data)

# 传递给模块
advisor = MarriageAdvisor(context=context)
```

### 方式三：让模块继承基类

```python
from ziwei.core.context import PlateDependentModule

class MyAdvisor(PlateDependentModule):
    def analyze(self):
        # 直接使用 self 访问排盘数据
        ming_gong = self.get_ming_gong()  # 命宫地支
        fuqi_palace = self.get_palace('夫妻宫')  # 夫妻宫数据
        
        # 获取宫位主星
        main_stars = self.context.get_main_stars('命宫')
        
        # 获取煞星
        sha_stars = self.context.get_sha_stars('命宫')
        
        return {
            '命宫': ming_gong,
            '夫妻宫': fuqi_palace.get('地支'),
            '主星': main_stars
        }

# 使用：必须先初始化全局上下文
advisor = MyAdvisor()
result = advisor.analyze()
```

## 上下文 API

### PlateContext 方法

| 方法 | 说明 | 示例 |
|------|------|------|
| `get_palace(name)` | 获取宫位 | `ctx.get_palace('命宫')` |
| `get_ming_gong()` | 获取命宫地支 | `ctx.get_ming_gong()` → "辰" |
| `get_shen_gong()` | 获取身宫地支 | `ctx.get_shen_gong()` → "寅" |
| `get_ganzhi_year()` | 获取年柱 | `ctx.get_ganzhi_year()` → "乙丑" |
| `get_main_stars(p)` | 获取主星 | `ctx.get_main_stars('命宫')` |
| `get_sha_stars(p)` | 获取煞星 | `ctx.get_sha_stars('财帛宫')` |
| `get_brightness(p)` | 获取亮度 | `ctx.get_brightness('官禄宫')` |

### PlateDependentModule 属性

| 属性 | 说明 |
|------|------|
| `self.context` | PlateContext 实例 |
| `self.plate_data` | ChartData 对象 |
| `self.calculator` | ZiweiCalculator 实例 |
| `self.birth_data` | 出生数据字典 |

## 实际示例

### 示例1：使用现有 Advisor

```python
from ziwei_calculator import ZiweiCalculator
from ziwei.core.context import PlateContextManager
from ziwei.advisor.marriage_advisor import MarriageAdvisor

# 初始化
calc = ZiweiCalculator()
PlateContextManager.initialize(calc, {
    "year": 1990, "month": 6, "day": 15, "hour": 12
})

# 使用（自动获取上下文）
advisor = MarriageAdvisor()
result = advisor.analyze_marriage(
    natal_plate={},  # 可选，如果不传会自动从上下文获取
    gender="男",
    current_age=35
)
```

### 示例2：自定义模块

```python
from ziwei.core.context import PlateDependentModule

class WealthAnalyzer(PlateDependentModule):
    """财富分析器"""
    
    def analyze_wealth(self):
        # 获取财帛宫
        caibo = self.get_palace('财帛宫')
        
        # 获取命宫（看财运根基）
        ming = self.get_ming_gong()
        
        # 分析
        stars = caibo.get('主星', [])
        sha = caibo.get('煞星', [])
        
        if '武曲' in stars and not sha:
            return "财运佳，正财稳定"
        elif sha:
            return f"财运有波折，注意{', '.join(sha)}影响"
        else:
            return "财运平稳"

# 使用
analyzer = WealthAnalyzer()
print(analyzer.analyze_wealth())
```

## 注意事项

1. **必须先初始化上下文**：在使用任何继承 `PlateDependentModule` 的模块前，必须先调用 `PlateContextManager.initialize()`
2. **单例模式**：全局只有一个上下文，适合分析单个命盘的场景
3. **线程安全**：当前实现不是线程安全的，多线程环境需要额外处理
4. **重置功能**：测试时可以使用 `PlateContextManager.reset()` 清除上下文

## 迁移指南

### 从旧代码迁移

**旧代码：**
```python
from ziwei.advisor.marriage_advisor import MarriageAdvisor

plate = calc.generate_plate(1990, 6, 15, 12)
advisor = MarriageAdvisor()
result = advisor.analyze_marriage(
    natal_plate=plate.raw_plate_data,
    gender="男"
)
```

**新代码：**
```python
from ziwei.core.context import PlateContextManager
from ziwei.advisor.marriage_advisor import MarriageAdvisor

# 初始化一次
PlateContextManager.initialize(calc, {
    "year": 1990, "month": 6, "day": 15, "hour": 12
})

# 之后多次使用
advisor = MarriageAdvisor()
result = advisor.analyze_marriage(gender="男")
```
