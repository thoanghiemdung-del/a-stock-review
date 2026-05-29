"""
A股复盘调度器 — 交易日检测 + 主流程编排
"""

import sys
import os
import datetime

from .collector import collect_all, save_raw
from .parser import parse
from .analyzer import analyze
from .report import generate, save_report
from .sources import is_trading_day


def run(dt=None):
    """完整复盘流程"""
    print("=" * 60)
    print(f"A股复盘 Agent — {datetime.datetime.now().isoformat()}")
    print("=" * 60)

    if not is_trading_day(dt):
        msg = "今日非交易日，生成休市日报"
        print(msg)
        from .report import generate_holiday_report
        md = generate_holiday_report(
            dt.isoformat() if isinstance(dt, datetime.date) else str(dt or datetime.date.today())
        )
        save_report(md, dt)
        return {"status": "holiday", "report": md}

    # Step 1: 数据采集
    print("\n[Step 1/4] 数据采集...")
    raw = collect_all(api_only=True)
    save_raw(raw, dt)

    # Step 2: 数据解析
    print("\n[Step 2/4] 数据解析...")
    structured = parse(raw)

    # Step 3: 智能分析
    print("\n[Step 3/4] 智能分析...")
    analysis = analyze(structured)

    # Step 4: 日报生成
    print("\n[Step 4/4] 日报生成...")
    md = generate(structured, analysis)
    filepath = save_report(md, dt)

    print("\n" + "=" * 60)
    print(f"复盘完成！日报: {filepath}")
    print("=" * 60)

    return {
        "status": "ok",
        "raw": raw,
        "structured": structured,
        "analysis": analysis,
        "report": md,
        "report_path": filepath,
    }


if __name__ == "__main__":
    dt = None
    if len(sys.argv) > 1:
        dt = datetime.date.fromisoformat(sys.argv[1])
    result = run(dt)
    if result["status"] == "holiday":
        print(result["report"])
