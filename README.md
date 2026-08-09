# i-mathmodelling

数学建模交互式工作台，**自包含完整套装**。单目录复制到 opencode skills 目录即可使用。

## 衍生声明

本仓库是 [jihe520/MathModelAgent](https://github.com/jihe520/MathModelAgent) 的**独立衍生（改进）作品**，仅保留并重构了其中的 SKILLS 层，未包含其 backend / frontend 等 Web 应用代码。

- 原项目 README 声明："此 SKILL 是一个基础模板，你可以基于此构建更适合你自己的 MathModel SKILL"，本仓库正是在此基础上进行的构建。
- 原项目许可为"个人免费使用，禁止商用，商业用途请联系原作者"。本仓库（i-mathmodelling）仅在**个人学习/参赛**范围内使用，同样**禁止商用**，请遵守原项目的许可约定。
- 若原项目作者要求移除或调整衍生说明，本仓库将配合处理。
- 引用来源：[jihe520/MathModelAgent](https://github.com/jihe520/MathModelAgent)

## 特性

- **交互式工作台**：六阶段流水线（题面分析 → 建模设计 → 编码图表 → 流程图 → 论文撰写 → 验证验收），每阶段边界出"决策卡"并暂停询问
- **双模式**：INTERACT（默认，阶段间 Review / 追问 / 分支探索 / 回退）与 AUTO（一键全自动）
- **自包含**：捆绑全部阶段 skills、共享规范、Typst / LaTeX 论文模板和脚本，无需外部安装下游 skills
- **17+ 套论文模板**：国赛（CUMCM）、美赛（MCM/ICM）、华为杯、华数杯、五一杯、东三省、统计建模等中英文主流赛事，Typst 与 LaTeX 双引擎
- **面向参赛学生 / 初学者**：逐步引导、解释关键选择，允许随时切换回全自动

## 安装

```bash
# 复制整个 i-mathmodelling/ 到 opencode skills 目录
cp -r i-mathmodelling/ ~/.config/opencode/skills/
# 运行自检
python ~/.config/opencode/skills/i-mathmodelling/scripts/self_check.py
```

Windows 用户：将 `i-mathmodelling/` 复制到 `%USERPROFILE%\.config\opencode\skills\` 下，然后执行：

```bash
python %USERPROFILE%\.config\opencode\skills\i-mathmodelling\scripts\self_check.py
```

## 使用

在 opencode 对话中说 `进入交互模式` 或 `交互建模`。
每阶段边界出示决策卡并询问：`继续 / 修改 / 换分支 / 回退 / 自由指示`。

## 目录

```
i-mathmodelling/
├── SKILL.md             ← 交互外壳协议
├── stages/              ← 内嵌六阶段 skills（自包含，无需外装）
│   ├── i-1start-mathmodel/   入口规划
│   ├── i-2analysis-modeling/ 赛题分析与建模设计
│   ├── i-3coding-visual/     编程实现与图表生成
│   ├── i-4drawio/            非数据型图示绘制
│   ├── i-5writing/           论文撰写（Typst/LaTeX 模板）
│   ├── i-6verity/            验证与验收
│   └── i-typst-author/       Typst 辅助
├── scripts/self_check.py ← 自检脚本
├── assets/              ← 决策卡模板
├── shared/              ← 共享规范与模板
└── references/          ← 参考速查
```

## 自检（doctor）

```bash
python scripts/self_check.py                              # 基础检查
python scripts/self_check.py --project-root "你的项目目录"  # 含项目检查
```

- 退出码 0 就绪 / 1 缺失必须项 / 2 参数错误
- 必须项：python、numpy、pandas、matplotlib、typst 或 xelatex 至少其一、捆绑的 stages 完整

## 许可证

- 本仓库衍生自 [jihe520/MathModelAgent](https://github.com/jihe520/MathModelAgent)，**个人免费使用，禁止商用**，详情见上方"衍生声明"。
- 仓库自身代码按 Apache License 2.0 发布，见 [LICENSE](./LICENSE)。两份许可同时生效，以更严格者为准。

## 版本

见 [CHANGELOG.md](./CHANGELOG.md)，当前版本：`0.2.0`。
