#!/usr/bin/env python3
"""
工作流分步调试脚本

运行方式:
    cd "/Users/bullsong/Desktop/紫微斗数分析（全球版）"
    PYTHONPATH=src python3 test_workflow_step_by_step.py
"""

import sys
sys.path.insert(0, 'src')

def test_step_1():
    """Step 1: 测试基础导入"""
    print('='*60)
    print('Step 1: 测试基础导入')
    print('='*60)
    
    errors = []
    
    try:
        from ziwei_calculator import ZiweiCalculator
        print('✅ ZiweiCalculator 导入成功')
    except Exception as e:
        print(f'❌ ZiweiCalculator 导入失败: {e}')
        errors.append(('ZiweiCalculator', e))
    
    try:
        from ziwei.core.context import PlateContextManager
        print('✅ PlateContextManager 导入成功')
    except Exception as e:
        print(f'❌ PlateContextManager 导入失败: {e}')
        errors.append(('PlateContextManager', e))
    
    try:
        from ziwei.batch_analysis.database import PlateDatabase
        print('✅ PlateDatabase 导入成功')
    except Exception as e:
        print(f'❌ PlateDatabase 导入失败: {e}')
        errors.append(('PlateDatabase', e))
    
    return len(errors) == 0

def test_step_2():
    """Step 2: 测试排盘功能"""
    print()
    print('='*60)
    print('Step 2: 测试排盘功能')
    print('='*60)
    
    try:
        from ziwei_calculator import ZiweiCalculator
        
        calc = ZiweiCalculator()
        print('✅ ZiweiCalculator 初始化成功')
        
        plate = calc.generate_plate(1985, 8, 12, 20, is_lunar=False)
        print('✅ generate_plate 执行成功')
        
        print(f'\nChartData 属性:')
        print(f'  ming_gong = {repr(plate.ming_gong)}')
        print(f'  shen_gong = {repr(plate.shen_gong)}')
        print(f'  ganzhi_year = {repr(plate.ganzhi_year)}')
        
        if hasattr(plate, 'raw_plate_data'):
            keys = list(plate.raw_plate_data.keys())
            print(f'  raw_plate_data keys: {keys}')
            
            # 检查命宫
            if '命宫' in plate.raw_plate_data:
                ming = plate.raw_plate_data['命宫']
                print(f'  命宫: {ming}')
            
            return True
        else:
            print('❌ raw_plate_data 不存在')
            return False
            
    except Exception as e:
        print(f'❌ 排盘测试失败: {e}')
        import traceback
        traceback.print_exc()
        return False

def test_step_3():
    """Step 3: 测试数据库"""
    print()
    print('='*60)
    print('Step 3: 测试数据库')
    print('='*60)
    
    try:
        from ziwei.batch_analysis.database import PlateDatabase
        
        db = PlateDatabase('test_debug.db')
        print('✅ PlateDatabase 初始化成功')
        
        stats = db.get_statistics()
        print(f'✅ get_statistics 成功: {stats}')
        
        db.close()
        print('✅ 数据库连接关闭成功')
        return True
        
    except Exception as e:
        print(f'❌ 数据库错误: {e}')
        import traceback
        traceback.print_exc()
        return False

def test_step_4():
    """Step 4: 测试上下文管理器"""
    print()
    print('='*60)
    print('Step 4: 测试上下文管理器')
    print('='*60)
    
    try:
        from ziwei_calculator import ZiweiCalculator
        from ziwei.core.context import PlateContextManager
        
        calc = ZiweiCalculator()
        context = PlateContextManager.initialize(calc, {
            "year": 1985, "month": 8, "day": 12, "hour": 20
        })
        print('✅ PlateContextManager.initialize 成功')
        
        ming_gong = context.get_ming_gong()
        print(f'✅ get_ming_gong() = {repr(ming_gong)}')
        
        return True
        
    except Exception as e:
        print(f'❌ 上下文测试失败: {e}')
        import traceback
        traceback.print_exc()
        return False

def test_step_5():
    """Step 5: 测试完整工作流"""
    print()
    print('='*60)
    print('Step 5: 测试完整工作流')
    print('='*60)
    
    try:
        from ziwei.workflow import PlateWorkflowManager
        
        workflow = PlateWorkflowManager('test_workflow.db')
        print('✅ PlateWorkflowManager 初始化成功')
        
        birth_data = {
            "year": 1985, "month": 8, "day": 12, "hour": 20,
            "gender": "男", "is_lunar": False
        }
        
        print('  正在创建命盘...')
        plate_id = workflow.create_and_save_plate(birth_data, name="测试")
        print(f'✅ create_and_save_plate 成功: {plate_id[:8]}...')
        
        plate_info = workflow.get_plate_info()
        print(f'✅ get_plate_info 成功:')
        print(f'    ming_gong: {plate_info["ming_gong"]}')
        print(f'    ganzhi_year: {plate_info["ganzhi_year"]}')
        
        print('  正在执行分析...')
        results = workflow.run_analysis(
            analysis_types=["natal"],
            target_year=2026,
            save_results=True
        )
        print(f'✅ run_analysis 成功: {len(results)} 项结果')
        
        print('  正在生成报告...')
        report = workflow.generate_report()
        print(f'✅ generate_report 成功: {len(report)} 字符')
        
        return True
        
    except Exception as e:
        print(f'❌ 工作流测试失败: {e}')
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    print("开始分步调试...")
    print()
    
    results = []
    results.append(("Step 1: 基础导入", test_step_1()))
    results.append(("Step 2: 排盘功能", test_step_2()))
    results.append(("Step 3: 数据库", test_step_3()))
    results.append(("Step 4: 上下文管理器", test_step_4()))
    results.append(("Step 5: 完整工作流", test_step_5()))
    
    print()
    print('='*60)
    print('测试总结')
    print('='*60)
    
    for name, passed in results:
        status = '✅ PASS' if passed else '❌ FAIL'
        print(f'{status}: {name}')
    
    all_passed = all(r[1] for r in results)
    print()
    if all_passed:
        print('🎉 所有测试通过！')
    else:
        print('⚠️ 部分测试失败，请检查上述错误信息')
