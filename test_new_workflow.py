#!/usr/bin/env python3
"""
测试新工作流系统

运行方式:
    cd "/Users/bullsong/Desktop/紫微斗数分析（全球版）"
    PYTHONPATH=src python3 test_new_workflow.py
"""

import sys
sys.path.insert(0, 'src')

def test_new_workflow():
    """测试新工作流"""
    print("="*60)
    print("测试新工作流系统")
    print("="*60)
    
    try:
        from ziwei.new_workflow import NewPlateWorkflow
        print("✅ NewPlateWorkflow 导入成功")
        
        # 创建工作流
        workflow = NewPlateWorkflow("test_new.db")
        print("✅ 工作流初始化成功")
        
        # 创建命盘 - 1985年8月12日 戌时 男命
        birth_data = {
            "year": 1985,
            "month": 8,
            "day": 12,
            "hour": 20,
            "is_lunar": False,
            "gender": "男"
        }
        
        print("\n  正在创建命盘...")
        plate_id = workflow.create_plate(birth_data, name="测试用户")
        print(f"✅ 命盘创建成功，ID: {plate_id[:8]}...")
        
        # 获取命盘信息
        info = workflow.get_plate_info(plate_id)
        print(f"\n【命盘信息】")
        print(f"  命宫地支: {info['ming_gong']}")
        print(f"  年柱: {info['ganzhi_year']}")
        print(f"  五行局: {info['wuxing_ju']}")
        
        # 获取完整命盘数据
        plate_data = workflow.get_plate_data(plate_id)
        print(f"\n【完整命盘数据】")
        print(f"  包含 {len(plate_data)} 个键")
        
        if '命宫' in plate_data:
            ming = plate_data['命宫']
            print(f"  命宫:")
            print(f"    地支: {ming.get('地支')}")
            print(f"    主星: {ming.get('主星')}")
            print(f"    星曜: {ming.get('星曜')}")
        
        # 本命分析
        print(f"\n【本命分析】")
        natal_result = workflow.analyze_natal(plate_id)
        print(f"  命宫: {natal_result.get('ming_gong')}")
        print(f"  主星: {natal_result.get('main_stars')}")
        print(f"  摘要: {natal_result.get('summary')}")
        
        workflow.close()
        print("\n" + "="*60)
        print("✅ 新工作流测试通过！")
        print("="*60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = test_new_workflow()
    sys.exit(0 if success else 1)
