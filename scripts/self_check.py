#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
i-mathmodelling 自检脚本（doctor）。

检查:
  A. Skill 外壳完整性
  B. 捆绑的阶段 skills（stages/i-*-*/SKILL.md）
  C. 环境工具
  D. Python 包
  E. 项目就绪（--project-root）
"""

from __future__ import annotations

import argparse, importlib.util, os, platform, shutil, sys
from pathlib import Path

VERSION = "0.2.0"

STAGES = [
    "i-1start-mathmodel",
    "i-2analysis-modeling",
    "i-3coding-visual",
    "i-4drawio",
    "i-5writing",
    "i-6verity",
]

TOOLS = [
    ("typst", True, ["typst"], "论文编译（Typst）"),
    ("xelatex", False, ["xelatex"], "论文编译（LaTeX）"),
    ("python", True, ["python", "python3"], "数值计算与图表"),
    ("drawio", False, ["drawio", "draw.io"], "流程图导出 PDF"),
    ("pdftoppm", False, ["pdftoppm"], "PDF 转 PNG"),
    ("mutool", False, ["mutool"], "PDF 转 PNG 备用"),
    ("magick", False, ["magick"], "PDF 转 PNG 备用"),
]

PACKAGES = [
    ("numpy", True), ("pandas", True), ("matplotlib", True),
    ("scipy", False), ("sklearn", False), ("openpyxl", False),
]

OK, MISS, WARN = "[OK]", "[MISS]", "[WARN]"


class R:
    def __init__(self): self.missed = []
    def ok(self, label, detail=""): print(f"{OK} {label} {detail}")
    def miss(self, label, detail="", req=True):
        print(f"{MISS} {label} {detail}")
        if req: self.missed.append(label)
    def warn(self, label, detail=""): print(f"{WARN} {label} {detail}")


def skill_root():
    return Path(__file__).resolve().parent.parent


def main():
    if sys.stdout.encoding.lower() in ("gbk","gb2312"):
        import io; sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="i-mathmodelling 自检")
    ap.add_argument("--project-root", default="")
    args = ap.parse_args()
    sr = skill_root()
    pr = Path(args.project_root).resolve() if args.project_root else None
    r = R()

    print("=" * 50)
    print(f"i-mathmodelling 自检 (v{VERSION})")
    print(f"  Python: {sys.version.split()[0]}")
    print(f"  Skill: {sr}")
    if pr:
        print(f"  项目: {pr}")
    print("=" * 50)

    # A
    print("== A. Skill 外壳 ==")
    for fn, req, desc in [
        ("SKILL.md", True, "主协议"),
        ("README.md", True, "说明"),
        ("assets/decision_card_template.md", True, "决策卡模板"),
        ("assets/state_template.md", True, "状态模板"),
        ("assets/decisions_template.md", True, "决策日志模板"),
    ]:
        p = sr / fn
        if p.exists(): r.ok(fn, desc)
        elif req: r.miss(fn, desc)

    # B
    print("== B. 捆绑的阶段 skills ==")
    for name in STAGES:
        sk = sr / "stages" / name / "SKILL.md"
        if sk.exists(): r.ok(name, "")
        else: r.miss(name, "SKILL.md 缺失")
    ta = sr / "stages" / "i-typst-author" / "SKILL.md"
    if ta.exists(): r.ok("i-typst-author", "Typst 辅助（可选）")

    # C
    print("== C. 环境工具 ==")
    found = {}
    for name, req, exes, desc in TOOLS:
        f = None
        for e in exes:
            p = shutil.which(e)
            if p: f = p; break
        found[name] = f
        if f: r.ok(name, f"{desc} → {f}")
        elif req: r.miss(name, desc)
        else: r.warn(name, f"{desc}（缺失，可选）")
    if not (found["typst"] or found["xelatex"]):
        r.miss("论文编译器", "typst 与 xelatex 均缺失")

    # D
    print("== D. Python 包 ==")
    for imp, req in PACKAGES:
        if importlib.util.find_spec(imp): r.ok(imp)
        elif req: r.miss(imp, "缺失")
        else: r.warn(imp, "缺失（可选）")

    # E
    print("== E. 项目就绪 ==")
    if pr and pr.is_dir():
        probe = pr / ".imath_probe"
        try: probe.mkdir(exist_ok=True); probe.rmdir(); r.ok("项目可写", str(pr))
        except OSError as e: r.miss("项目不可写", str(e))
        for d in ["reports","code","figures","paper"]:
            if (pr/d).exists(): r.ok(f"{d}/ 已存在")
    elif pr:
        r.miss("项目目录不存在", str(pr))
    else:
        r.warn("未指定 --project-root", "跳过项目检查")

    print("-" * 50)
    if r.missed:
        print(f"缺失必须项 ({len(r.missed)}):")
        for m in r.missed: print(f"  - {m}")
        return 1
    print("必须项全部就绪。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
