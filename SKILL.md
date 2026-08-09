---
name: i-mathmodelling
description: "数学建模交互式工作台。自包含完整套装：在六阶段流水线的每个阶段边界插入"决策卡+暂停询问"，支持阶段间 Review、随时追问、分支探索与回退。面向参赛学生/初学者。保留一键全自动模式。本 skill 已捆绑全部阶段 skills（i-1start-mathmodel 至 i-6verity）、共享规范、模板和脚本，单目录部署即可使用。"
allowed-tools: Bash(*), Read, Write, Edit, Grep, Glob, Agent, WebSearch, WebFetch
---

# i-mathmodelling — 数学建模交互式工作台（自包含完整套装）

本 Skill 是**交互外壳**。它是自包含的完整套装 — 六阶段建模流程（从题面分析到论文验收）全部内嵌，单目录复制到 `~/.config/opencode/skills/` 即可使用，无需额外安装下游 skills。

> 面向参赛学生/初学者：逐步引导、解释关键选择，允许随时切换回全自动。

## 强制协议

1. 首次进度更新回显：已激活 `i-mathmodelling`、`PROJECT_ROOT`、当前模式（交互/自动）、目标竞赛与届次、将执行的阶段。
2. 每阶段开始前实际读取对应阶段 `stages/i-*-*/SKILL.md`，按其中的工作流与产出门禁执行。交互外壳**不绕过**阶段门禁。
3. 每阶段边界必须停留并询问（AUTO 模式除外）。
4. 任何决策记录到 `interactions/decisions.md`，进度同步到 `interactions/state.md` 与 `todo.md`。
5. 分支探索放入 `experiments/<tag>/`，不污染主线。
6. 回退后标记下游产物为"待复验"，门禁通过前不得声称完成。
7. 面向初学者：提问只问关键问题并附解释；候选方向给依据与权衡；允许用户选择"我自己说"。

## 根目录契约

- `SKILL_ROOT`：本 Skill 所在目录（只读）。各阶段 SKILL.md 在 `stages/` 子目录中，共享规范在 `shared/` 中。
- `PROJECT_ROOT`：用户赛题项目所在目录，所有新产物只写入这里。
- 输入附件只读；确需改动先复制到 `PROJECT_ROOT`。

## 自包含结构

```
i-mathmodelling/
├── SKILL.md             ← 你正在读的文件（交互外壳）
├── scripts/self_check.py    ← 自检脚本
├── assets/              ← 决策卡模板
├── stages/              ← 内嵌的六阶段 skills（自包含，无需外装）
│   ├── i-1start-mathmodel/SKILL.md
│   ├── i-2analysis-modeling/SKILL.md
│   ├── i-3coding-visual/SKILL.md
│   ├── i-4drawio/SKILL.md
│   ├── i-5writing/SKILL.md + templates/
│   ├── i-6verity/SKILL.md + scripts/
│   └── i-typst-author/SKILL.md   （Typst 辅助）
├── shared/              ← 共享规范与资源
│   └── _references/math_modeling_norms.md
└── references/README.md
```

## 阶段流水线（均内嵌于 stages/，委托执行）

| 1 | i-1start-mathmodel | `stages/i-1start-mathmodel/SKILL.md` | 生成 plan.md / todo.md，询问用户偏好
| 2 | i-2analysis-modeling | `stages/i-2analysis-modeling/SKILL.md` | 赛题分析与建模设计
| 3 | i-3coding-visual | `stages/i-3coding-visual/SKILL.md` | 编程实现和图表生成
| 4 | i-4drawio | `stages/i-4drawio/SKILL.md` | 流程图绘制
| 5 | i-5writing | `stages/i-5writing/SKILL.md` | 论文撰写（Typst/LaTeX）
| 6 | i-6verity | `stages/i-6verity/SKILL.md` | 验证和验收

## 双模式

| 模式 | 触发 | 行为 |
| --- | --- | --- |
| INTERACT（默认推荐） | `进入交互模式` / `交互建模` | 每阶段边界出决策卡并暂停询问 |
| AUTO | `一键全自动` / `自动跑完` | 各阶段顺序执行不暂停（等价旧版 1start-mathmodel） |
| 动态切换 | `这阶段自动跑完` / `暂停让我看` | 段内切换，边界恢复规则 |

## 交互协议（INTERACT 模式）

### Step 1 启动
- 读取/核对 `plan.md`、`todo.md`；缺失则按 `stages/i-1start-mathmodel/SKILL.md` 的偏好询问生成。
- 初始化：`interactions/state.md`、`interactions/decisions.md`、`interactions/cards/`。

### Step 2 阶段执行
- 依次读取 `stages/i-*-*/SKILL.md` 并执行全部产出约定与门禁。
- 顺序：`i-2analysis-modeling` → `i-3coding-visual` → `i-4drawio` → `i-5writing` → `i-6verity`。

### Step 3 阶段边界：决策卡 + 暂停询问
- 阶段产出完成后，生成决策卡 `interactions/cards/decision_N.md`（模板见 `assets/decision_card_template.md`）。
- 用 `question` 工具询问，候选固定为：`继续` / `修改` / `换分支` / `回退` / `自由指示`。

### Step 4 记录与推进
- 决策写入 `interactions/decisions.md`；更新 `interactions/state.md` 与 `todo.md`。
- 修改/换分支/回退时标记受影响下游产物"待复验"。

### Step 5 随时追问
- 用户任意时刻可打断（`追问 X` / `暂停让我看` / `为什么这样`）。
- 依据 `interactions/state.md`、`reports/*.md`、`results/`、`code/` 真实产物回答，不臆造。

## 分支探索协议
- 选分支后在 `experiments/<tag>/` 下开独立工作区。
- 结果对比后交用户决定是否并入主线。

## 回退协议
- `回退到第 N 阶段`：回到指定阶段重做，重验下游。
- 同步更新 `state.md`、`todo.md`。

## 完成判定
- 所有阶段通过各自门禁（AUTO）或经用户确认（INTERACT）。
- 决策日志完整，`interactions/state.md` 与 `todo.md` 反映最终状态。
- 产物均在 `PROJECT_ROOT`。

## 渐进式加载
- 委托阶段前，读取对应 `stages/i-*-*/SKILL.md`。
- 决策卡模板：`assets/decision_card_template.md`。
- 领域规范：`shared/_references/math_modeling_norms.md`。
- 论文模板（5writing）：`stages/i-5writing/templates/`。

## 自检（doctor）
```bash
python scripts/self_check.py                              # 基础检查
python scripts/self_check.py --project-root "你的项目目录"  # 含项目检查
```
- 退出码 0 就绪 / 1 缺失必须项 / 2 参数错误。
- 只检查不安装。
- 必须项：python、numpy、pandas、matplotlib、typst 或 xelatex 至少其一、捆绑的 stages 完整。
