"""
命令行交互式工具

提供命令行界面进行命盘分析
"""

from ziwei.workflow.plate_workflow import PlateWorkflowManager


def interactive_mode():
    """
    交互式命盘分析模式

    命令行提示用户输入出生信息，执行完整分析流程
    """
    print("=" * 60)
    print("      紫微斗数命盘分析系统")
    print("=" * 60)
    print()

    # 创建工作流管理器
    workflow = PlateWorkflowManager()

    try:
        # 输入出生信息
        print("请输入出生信息:")
        print("-" * 60)

        year = int(input("出生年份 (如: 1985): "))
        month = int(input("出生月份 (1-12): "))
        day = int(input("出生日期 (1-31): "))
        hour = int(input("出生时辰 (0-23, 如戌时=20): "))

        is_lunar_input = input("是否为农历? (y/n, 默认n): ").strip().lower()
        is_lunar = is_lunar_input in ["y", "yes", "是", "1"]

        gender = input("性别 (男/女): ").strip()
        name = input("姓名 (可选): ").strip()

        print()
        print("=" * 60)
        print("正在生成命盘...")
        print("=" * 60)

        # 构建 birth_data
        birth_data = {
            "year": year,
            "month": month,
            "day": day,
            "hour": hour,
            "is_lunar": is_lunar,
            "gender": gender,
        }

        # Step 1: 创建并保存命盘
        plate_id = workflow.create_and_save_plate(birth_data, name=name or "")
        plate_info = workflow.get_plate_info()

        print(f"\n✅ 命盘创建成功!")
        print(f"   ID: {plate_id}")
        print(f"   命宫: {plate_info['ming_gong']}")
        print(f"   年柱: {plate_info['ganzhi_year']}")
        print(f"   五行局: {plate_info['wuxing_ju']}")

        # Step 2: 执行分析
        print()
        print("=" * 60)
        print("正在进行分析...")
        print("=" * 60)

        import datetime

        current_year = datetime.datetime.now().year

        results = workflow.run_analysis(
            analysis_types=["natal", "daxian", "liunian", "jiming"],
            target_year=current_year,
            save_results=True,
        )

        # 显示结果
        print()
        print("=" * 60)
        print("           分析结果")
        print("=" * 60)

        if "natal" in results:
            natal = results["natal"]
            summary = natal.get("summary", "")
            print(f"\n【本命分析】")
            print(f"{summary[:200]}..." if len(summary) > 200 else summary)

        if "daxian" in results:
            daxian = results["daxian"]
            current = daxian.get("current_daxian", {})
            if current:
                print(f"\n【大限分析 ({current_year}年)】")
                print(
                    f"当前大限: {current.get('起始年龄', '')}-{current.get('结束年龄', '')}岁"
                )
                print(f"大限宫位: {current.get('地支', '')}宫")

        if "liunian" in results:
            liunian = results["liunian"]
            print(f"\n【流年分析 ({current_year}年)】")
            print(f"流年干支: {liunian.get('liunian_ganzhi', '')}")

        if "jiming" in results:
            jiming = results["jiming"]
            print(f"\n【改运建议】")
            print(f"共生成 {len(jiming)} 条建议")
            for i, advice in enumerate(jiming[:3], 1):
                title = advice.get("title", "未命名")
                priority = advice.get("priority", "未设置")
                print(f"  {i}. [{priority}] {title}")

        # Step 3: 生成报告
        print()
        print("=" * 60)
        print("正在生成报告...")
        print("=" * 60)

        report = workflow.generate_report(report_type="full", output_format="markdown")

        # 保存报告
        report_filename = f"report_{plate_id[:8]}.md"
        with open(report_filename, "w", encoding="utf-8") as f:
            f.write(report)

        print(f"\n✅ 报告已保存: {report_filename}")

        print()
        print("=" * 60)
        print("      分析完成!")
        print("=" * 60)

    except ValueError as e:
        print(f"\n❌ 输入错误: {e}")
        print("请确保输入正确的数字格式")
    except Exception as e:
        print(f"\n❌ 分析过程中出现错误: {e}")
        import traceback

        traceback.print_exc()


def quick_analysis(birth_data: dict, name: str = "") -> dict:
    """
    快速分析函数

    无需交互，直接返回分析结果

    Args:
        birth_data: 出生数据字典
        name: 姓名标识

    Returns:
        分析结果字典
    """
    workflow = PlateWorkflowManager()

    # 创建命盘
    plate_id = workflow.create_and_save_plate(birth_data, name=name)

    # 执行分析
    import datetime

    current_year = datetime.datetime.now().year

    results = workflow.run_analysis(
        analysis_types=["natal", "jiming"], target_year=current_year, save_results=True
    )

    return {
        "plate_id": plate_id,
        "plate_info": workflow.get_plate_info(),
        "results": results,
    }


if __name__ == "__main__":
    interactive_mode()
