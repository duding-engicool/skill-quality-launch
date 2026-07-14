#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
新产线/新工厂质量启动计划报告生成器
读入结构化结果 JSON，生成 MD 文档 + 网页版 HTML（双版）。主色 #C8102E。

用法：
  python build_report.py --input result.json --md-out report.md --html-out report.html
  python build_report.py --demo            # 使用内置小样本

输入 JSON 结构：
{
  "title":"XX 新产线质量启动计划",
  "plant":"新工厂A",
  "product":"车载传感器",
  "capacity":"待企业补充",
  "launch_date":"2026-09-01",
  "quality_goals":[{"name":"客户PPM","target":"待企业补充","owner":"质量部"}],
  "deliverables":[
    {"name":"PFMEA","status":"已完成","owner":"待企业补充","due":"2026-07-30"}
  ],
  "gates":[
    {"phase":"M1 试产","criteria":"交付物完成≥90%，重大问题闭环","status":"未开始"}
  ],
  "rampup":{"yield_target":"待企业补充","containment":"Safe Launch 遏制预案","kpi":["一次合格率","Cpk"]}
}
"""
import argparse
import json
import sys
import html
from datetime import datetime

PRIMARY = "#C8102E"

STATUS_COLOR = {
    "已完成": "#16a34a",
    "进行中": "#2563eb",
    "未开始": "#64748b",
    "风险": "#C8102E",
}


def esc(s):
    return html.escape(str(s), quote=True)


def load_result(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def build_md(r):
    L = []
    L.append(f"# {r.get('title','质量启动计划')}\n")
    L.append("## 一、投产概况\n")
    L.append(f"- 工厂/产线：{r.get('plant','') or '待企业补充'}")
    L.append(f"- 产品：{r.get('product','') or '待企业补充'}")
    L.append(f"- 产能：{r.get('capacity','') or '待企业补充'}")
    L.append(f"- 投产日期：{r.get('launch_date','') or '待企业补充'}")
    L.append("")
    L.append("## 二、质量目标\n")
    L.append("| 目标 | 目标值 | 责任方 |")
    L.append("|------|--------|--------|")
    for g in r.get("quality_goals", []) or []:
        L.append(f"| {g.get('name','')} | {g.get('target','待企业补充')} | {g.get('owner','待企业补充')} |")
    L.append("")
    L.append("## 三、先期质量交付物\n")
    L.append("| 交付物 | 状态 | 责任方 | 计划时间 |")
    L.append("|--------|------|--------|----------|")
    for d in r.get("deliverables", []) or []:
        L.append(f"| {d.get('name','')} | {d.get('status','待企业补充')} | {d.get('owner','待企业补充')} | {d.get('due','待企业补充')} |")
    L.append("")
    L.append("## 四、阶段质量门（Quality Gate）\n")
    L.append("| 阶段 | 门准则 | 状态 |")
    L.append("|------|--------|------|")
    for g in r.get("gates", []) or []:
        L.append(f"| {g.get('phase','')} | {g.get('criteria','待企业补充')} | {g.get('status','待企业补充')} |")
    L.append("")
    ru = r.get("rampup", {}) or {}
    L.append("## 五、爬坡与 KPI\n")
    L.append(f"- 爬坡良率目标：{ru.get('yield_target','待企业补充')}")
    L.append(f"- 遏制预案：{ru.get('containment','待企业补充')}")
    L.append(f"- 监控 KPI：{', '.join(ru.get('kpi',[]) or []) or '待企业补充'}")
    L.append("")
    L.append(f"> 报告生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')} ｜ 主色 {PRIMARY}")
    return "\n".join(L)


CSS = """
:root{--primary:#C8102E;--bg:#f8fafc;--card:#ffffff;--ink:#1e293b;--muted:#64748b;--line:#e2e8f0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--ink);line-height:1.7;padding:32px}
.wrap{max-width:1080px;margin:0 auto}
header{text-align:center;padding:28px 0 18px;border-bottom:3px solid var(--primary);margin-bottom:28px}
header h1{font-size:26px;letter-spacing:1px;color:var(--primary)}
header .meta{color:var(--muted);font-size:14px;margin-top:10px}
.sec{background:var(--card);border-radius:14px;padding:24px;box-shadow:0 4px 16px rgba(0,0,0,.06);margin-bottom:28px}
.sec h2{font-size:21px;margin-bottom:16px;border-left:5px solid var(--primary);padding-left:12px}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
th{background:#fef2f2;color:var(--primary)}
.badge{display:inline-block;color:#fff;border-radius:6px;padding:1px 8px;font-size:12px;font-weight:700}
.kpi{font-size:15px;margin:6px 0}
footer{text-align:center;color:var(--muted);font-size:12px;margin-top:20px}
"""


def build_html(r):
    g_rows = []
    for g in r.get("quality_goals", []) or []:
        g_rows.append(f"<tr><td>{esc(g.get('name',''))}</td><td>{esc(g.get('target','待企业补充'))}</td><td>{esc(g.get('owner','待企业补充'))}</td></tr>")
    if not g_rows:
        g_rows.append('<tr><td colspan="3" style="color:#64748b">（暂无质量目标，待企业补充）</td></tr>')
    goals_html = "<table><tr><th>目标</th><th>目标值</th><th>责任方</th></tr>" + "".join(g_rows) + "</table>"

    d_rows = []
    for d in r.get("deliverables", []) or []:
        st = d.get("status", "待企业补充")
        color = STATUS_COLOR.get(st, "#64748b")
        badge = f'<span class="badge" style="background:{color}">{esc(st)}</span>'
        d_rows.append(f"<tr><td>{esc(d.get('name',''))}</td><td>{badge}</td><td>{esc(d.get('owner','待企业补充'))}</td><td>{esc(d.get('due','待企业补充'))}</td></tr>")
    if not d_rows:
        d_rows.append('<tr><td colspan="4" style="color:#64748b">（暂无交付物，待企业补充）</td></tr>')
    deliv_html = "<table><tr><th>交付物</th><th>状态</th><th>责任方</th><th>计划时间</th></tr>" + "".join(d_rows) + "</table>"

    gt_rows = []
    for g in r.get("gates", []) or []:
        st = g.get("status", "待企业补充")
        color = STATUS_COLOR.get(st, "#64748b")
        badge = f'<span class="badge" style="background:{color}">{esc(st)}</span>'
        gt_rows.append(f"<tr><td>{esc(g.get('phase',''))}</td><td>{esc(g.get('criteria','待企业补充'))}</td><td>{badge}</td></tr>")
    if not gt_rows:
        gt_rows.append('<tr><td colspan="3" style="color:#64748b">（暂无质量门，待企业补充）</td></tr>')
    gates_html = "<table><tr><th>阶段</th><th>门准则</th><th>状态</th></tr>" + "".join(gt_rows) + "</table>"

    ru = r.get("rampup", {}) or {}
    kpi = "".join(f'<div class="kpi">• {esc(k)}</div>' for k in ru.get("kpi", []) or []) or '<div class="kpi">待企业补充</div>'

    return (
        "<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        f"<title>{esc(r.get('title','质量启动计划'))}</title>"
        f"<style>{CSS}</style></head><body><div class='wrap'>"
        f"<header><h1>{esc(r.get('title','质量启动计划'))}</h1>"
        f"<div class='meta'>工厂/产线：{esc(r.get('plant','') or '待企业补充')} ｜ 产品：{esc(r.get('product','') or '待企业补充')} ｜ "
        f"产能：{esc(r.get('capacity','') or '待企业补充')} ｜ 投产：{esc(r.get('launch_date','') or '待企业补充')}</div></header>"
        "<section class='sec'><h2>质量目标</h2>" + goals_html + "</section>"
        "<section class='sec'><h2>先期质量交付物</h2>" + deliv_html + "</section>"
        "<section class='sec'><h2>阶段质量门（Quality Gate）</h2>" + gates_html + "</section>"
        f"<section class='sec'><h2>爬坡与 KPI</h2>"
        f"<div class='kpi'><b>爬坡良率目标：</b>{esc(ru.get('yield_target','待企业补充'))}</div>"
        f"<div class='kpi'><b>遏制预案：</b>{esc(ru.get('containment','待企业补充'))}</div>"
        f"<div class='kpi'><b>监控 KPI：</b></div>{kpi}</section>"
        f"<footer>本报告由 新产线/新工厂质量启动策划 生成 · {datetime.now().strftime('%Y-%m-%d %H:%M')} · 主色 {PRIMARY}</footer>"
        "</div></body></html>"
    )


SAMPLE = {
    "title": "XX 车载传感器新产线质量启动计划（演示样本）",
    "plant": "新工厂A",
    "product": "车载传感器",
    "capacity": "待企业补充（如 10 万/月）",
    "launch_date": "2026-09-01",
    "quality_goals": [
        {"name": "客户 PPM", "target": "待企业补充（如 ≤ 50 PPM）", "owner": "质量部"},
        {"name": "一次合格率 FTY", "target": "待企业补充（如 ≥ 98%）", "owner": "制造质量"},
        {"name": "量产初期客户抱怨", "target": "0 起（Safe Launch 期间）", "owner": "质量部"}
    ],
    "deliverables": [
        {"name": "PFMEA", "status": "已完成", "owner": "待企业补充", "due": "2026-07-30"},
        {"name": "控制计划 CP", "status": "进行中", "owner": "待企业补充", "due": "2026-08-10"},
        {"name": "MSA 测量系统分析", "status": "未开始", "owner": "计量室", "due": "2026-08-20"},
        {"name": "SPC 初始能力研究", "status": "未开始", "owner": "质量工程", "due": "2026-08-25"},
        {"name": "检验指导书 SIP", "status": "进行中", "owner": "质量部", "due": "2026-08-15"},
        {"name": "人员质量培训", "status": "未开始", "owner": "培训组", "due": "2026-08-28"},
        {"name": "量具/检具校准", "status": "已完成", "owner": "计量室", "due": "2026-07-25"}
    ],
    "gates": [
        {"phase": "M0 启动策划", "criteria": "质量目标与启动计划批准", "status": "已完成"},
        {"phase": "M1 试产", "criteria": "交付物完成≥90%，重大问题闭环", "status": "未开始"},
        {"phase": "M2 爬坡", "criteria": "Cpk 达标，FTY 达爬坡目标", "status": "未开始"},
        {"phase": "M4 量产放行", "criteria": "Safe Launch 退出准则达成", "status": "未开始"}
    ],
    "rampup": {
        "yield_target": "待企业补充（如 M2 ≥90%，M3 ≥96%，M4 ≥98%）",
        "containment": "达标后转入 Safe Launch 遏制（100% 检验 + 每日质量例会），具体见 Safe Launch 安全投产技能",
        "kpi": ["一次合格率 FTY", "过程能力 Cpk", "客户 PPM", "遏制问题数"]
    }
}


def main():
    ap = argparse.ArgumentParser(description="质量启动计划报告生成器")
    ap.add_argument("--input", help="结构化结果 JSON 路径")
    ap.add_argument("--md-out", default="demo_launch.md", help="输出 MD 路径")
    ap.add_argument("--html-out", default="demo_launch.html", help="输出 HTML 路径")
    ap.add_argument("--demo", action="store_true", help="使用内置小样本生成演示报告")
    args = ap.parse_args()

    if args.demo:
        r = SAMPLE
    elif args.input:
        try:
            r = load_result(args.input)
        except Exception as e:
            sys.stderr.write(f"读取输入失败：{e}\n")
            sys.exit(1)
    else:
        sys.stderr.write("请使用 --input <json> 或 --demo。\n")
        sys.exit(1)

    with open(args.md_out, "w", encoding="utf-8") as f:
        f.write(build_md(r))
    sys.stderr.write(f"MD 已生成：{args.md_out}\n")
    with open(args.html_out, "w", encoding="utf-8") as f:
        f.write(build_html(r))
    sys.stderr.write(f"HTML 已生成：{args.html_out}\n")


if __name__ == "__main__":
    main()
