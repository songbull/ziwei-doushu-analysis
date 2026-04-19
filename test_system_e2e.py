#!/usr/bin/env python3
"""
端到端测试：测试完整的 ZiweiAnalysisSystem

运行方式:
    cd "/Users/bullsong/Desktop/紫微斗数分析（全球版）"
    PYTHONPATH=src python3 test_system_e2e.py
"""

import sys
sys.path.insert(0, 'src')

def test_system():
    """测试完整系统"""
    print("="*70)
    print("端到端测试：ZiweiAnalysisSystem")
    print("男命 1985年8月12日戌时")
    print("="*70)
    
    try:
        from ziwei.new_workflow import ZiweiAnalysisSystem, NatalResult
        
        # 1. 初始化系统
        print("\n【步骤1】初始化系统...")
        system = ZiweiAnalysisSystem("e2e_system.db")
        print("✅ 系统初始化成功")
        
        # 2. 创建命盘
        print("\n【步骤2】创建命盘...")
        birth_data = {
            "year": 1985,
            "month": 8,
            "day": 12,
            "hour": 20,  # 戌时
            "is_lunar": False,
            "gender": "男"
        }
        plate_id = system.create_plate(birth_data, name="男命1985")
        print(f"✅ 命盘创建成功，ID: {plate_id[:8]}...")
        
        # 3. 获取命盘信息
        print("\n【步骤3】获取命盘基本信息...")
        info = system.get_plate_info(plate_id)
        print(f"  命宫地支: {info['ming_gong']}")
        print(f"  年柱: {info['ganzhi_year']}")
        print(f"  五行局: {info['wuxing_ju']}")
        
        # 4. 获取完整命盘数据
        print("\n【步骤4】获取完整命盘数据...")
        plate_data = system.get_plate_data(plate_id)
        print(f"  命宫: {plate_data.ming_gong_dizhi}")
        print(f"  年柱: {plate_data.ganzhi_year}")
        print(f"  五行局: {plate_data.wuxing_ju}")
        print(f"  宫位数量: {len(plate_data.palaces)}")
        
        # 查看命宫详情
        if '命宫' in plate_data.palaces:
            ming = plate_data.palaces['命宫']
            print(f"\n  命宫详情:")
            print(f"    地支: {ming.dizhi}")
            print(f"    主星: {ming.main_stars}")
            print(f"    星曜: {ming.all_stars}")
            print(f"    亮度: {ming.brightness}")
        
        # 5. 本命分析
        print("\n【步骤5】执行本命分析...")
        response = system.analyze(plate_id, "natal")
        
        if response.is_success:
            print("✅ 本命分析成功")
            natal_result: NatalResult = response.data
            print(f"\n  分析结果:")
            print(f"    摘要: {natal_result.summary}")
            print(f"    风险等级: {natal_result.risk_level.value}")
            print(f"    建议: {natal_result.recommendations}")
            
            if natal_result.ming_gong:
                print(f"    命宫地支: {natal_result.ming_gong.dizhi}")
                print(f"    主星: {natal_result.ming_gong.main_stars}")
            
            if natal_result.sihua:
                print(f"    四化: {natal_result.sihua}")
        else:
            print(f"❌ 分析失败: {response.message}")
        
        # 6. 列出所有命盘
        print("\n【步骤6】列出所有命盘...")
        plates = system.list_plates(limit=10)
        print(f"  共 {len(plates)} 个命盘")
        
        system.close()
        
        print("\n" + "="*70)
        print("✅ 端到端测试完成！")
        print("="*70)
        return True
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = test_system()
    sys.exit(0 if success else 1)
