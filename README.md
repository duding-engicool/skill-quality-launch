# 新产线/新工厂质量启动策划（quality-launch）

> 面向新产线/新工厂质量负责人的混合式双版技能。系统策划投产质量启动（目标、交付物、质量门、爬坡与 KPI），区别于安全投产遏制，输出质量启动计划（Markdown + HTML 双版）。

## 适用角色

- 新产线 / 新工厂质量负责人（Launch Quality Manager）
- 项目质量、制造质量工程师

## 核心能力

1. 设定并分解**质量目标**（PPM / 一次合格率 / 客户抱怨）。
2. 列出**先期质量交付物**清单与就绪排期（PFMEA / CP / MSA / SPC / SIP / 培训 / 量具）。
3. 划分阶段并定义**质量门（Quality Gate）**准则。
4. 编制**爬坡（Ramp-up）**控制与 KPI 监控、安全投产衔接。
5. 一键产出双版本：`质量启动计划.md` 与 `质量启动计划.html`（主色 #C8102E）。

## 目录结构

```
quality-launch/
├── SKILL.md
├── README.md
├── references/
└── scripts/
    └── build_report.py     # 双版报告生成器（含内置小样本）
```

## 快速使用

```bash
python scripts/build_report.py --demo
python scripts/build_report.py --input result.json \
    --md-out 质量启动计划.md --html-out 质量启动计划.html
```

## 与安全投产的区别

- 本技能：**投产质量启动策划**（想清楚、写明白怎么管质量）。
- `Safe Launch安全投产`：**量产初期遏制与围堵**（100% 检验、问题围堵）。
- 两者前后衔接：启动策划达标后，可转入 Safe Launch 遏制阶段。

## 防幻觉声明

- 不编造质量目标、良率、时间点；缺失标注「待企业补充」。
- 阶段阈值以企业程序文件为准。
