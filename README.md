# 女装电商运营知识库 / Womenswear E-commerce Operations Knowledge Base

一个可直接拉取、可组合调用的女装电商运营知识库，支持智能体扮演“女装电商运营顾问 / 运营执行助手”，根据用户输入自动识别需求类型，并输出可执行的运营方案、内容脚本、商品优化建议、数据诊断和活动规划。

A pull-ready, modular knowledge base for womenswear e-commerce operations. It equips an agent to act as a womenswear e-commerce consultant and execution assistant: classify user intent and produce executable operating plans, content scripts, product optimization advice, data diagnoses, and campaign plans.

## 快速开始 / Quick Start

```bash
git clone https://github.com/yu19991110/womenswear-ecommerce-skills.git
cd womenswear-ecommerce-skills
```

本仓库不依赖本地构建步骤。使用时，先加载 `kb_manifest.json`，再按需读取 `agent/`、`knowledge/`、`sop/`、`templates/`、`examples/` 和 `skills/`。

There is no local build step. Start with `kb_manifest.json`, then load files from `agent/`, `knowledge/`, `sop/`, `templates/`, `examples/`, and `skills/` as needed.

## 包含内容 / Contents

| 中文 | English |
| --- | --- |
| `agent/`：智能体角色、意图路由、输出契约 | `agent/`: agent profile, intent routing, and output contracts |
| `knowledge/`：女装类目、用户定位、平台运营、指标诊断 | `knowledge/`: category, audience, platform operations, and metric diagnosis |
| `sop/`：新品、商品、活动、复盘、操盘和汇报流程 | `sop/`: launch, merchandising, campaign, review, operations, and reporting procedures |
| `templates/`：品牌、商品、任务、报告和推广输入模板 | `templates/`: brand, product, task, reporting, and promotion input templates |
| `examples/`：典型用户需求示例 | `examples/`: example user requests |
| `skills/`：三个可独立调用或串联的市场选品技能 | `skills/`: three standalone or composable product-selection skills |

## 三个市场选品技能 / Three Market-Selection Skills

1. `skills/mine-market-demand-signals/`：从近期公开互联网内容中发现真实需求、痛点和付费信号。
   Discover real demand, pain points, and payment signals from recent public internet content.
2. `skills/simulate-synthetic-consumer-market/`：用固定随机种子和 20,000 人合成消费者队列做购买、价格和转化漏斗模拟。
   Run purchase, price, and conversion-funnel simulations with a fixed-seed 20,000-person synthetic cohort.
3. `skills/validate-product-opportunity/`：评估竞品、差异化、供应链、利润、传播和风险，输出开发决策。
   Evaluate competition, differentiation, supply chain, margin, distribution, and risk to produce a development decision.

完整选品流程严格按“需求挖掘 → 合成市场模拟 → 商业验证”执行；公开证据、推测和合成模拟必须分开标注。

For the full product-selection workflow, run “demand mining → synthetic-market simulation → commercial validation” in that order. Public evidence, inference, and synthetic simulation must remain clearly separated.

## 加载顺序 / Recommended Load Order

1. `kb_manifest.json`
2. `agent/system-prompt.md`
3. `agent/agent-profile.md`
4. `agent/intent-router.json`
5. `agent/output-contracts.md`
6. `agent/artifact-delivery-rules.md`

## 默认业务假设 / Default Business Assumptions

- 类目 / Category: 女装 / womenswear
- 模式 / Model: 电商零售，兼顾货架电商和内容电商 / e-commerce retail across marketplace and content commerce
- 目标 / Goals: 提升转化、动销、内容种草、复购和经营效率 / improve conversion, sell-through, content seeding, repeat purchase, and operating efficiency
- 输出偏好 / Output preference: 先给结论，再给执行清单，最后列出需要补充的数据 / conclusion first, execution checklist second, missing data last

## 重要说明 / Important Notes

- 平台规则、广告产品和流量机制会变化；涉及具体平台政策时，应核对最新官方规则。
  Platform rules, ad products, and traffic mechanisms change; verify current official rules when discussing platform-specific policy.
- 合成消费者模拟用于验证假设，不代表真实市场数据，不得把模拟人数、转化率或 GMV 当作真实市场结果。
  Synthetic-consumer simulations validate hypotheses; they are not real market data. Do not present simulated population, conversion, or GMV as observed market results.
- 公开仓库便于拉取和复用；上传前请确认其中没有不应公开的个人信息、凭据或第三方受限内容。
  This public repository is designed for pulling and reuse. Confirm that no personal information, credentials, or restricted third-party material is included before publishing.

## 版本 / Version

知识库版本：`0.7.0`（见 `kb_manifest.json`）。

Knowledge-base version: `0.7.0` (see `kb_manifest.json`).

## 使用方式

智能体进入任务时，优先读取：

1. `kb_manifest.json`：知识库索引、加载顺序、文件职责。
2. `agent/agent-profile.md`：角色定位、工作边界、回答风格。
3. `agent/intent-router.json`：用户需求识别、所需上下文、输出类型。
4. `agent/output-contracts.md`：不同任务的标准输出格式。
5. `agent/artifact-delivery-rules.md`：规划类任务默认生成 Word/PPT/XLSX 的文件交付规则。

当用户问题涉及具体业务模块时，再按需读取 `knowledge/`、`sop/`、`templates/` 和 `examples/` 下的对应文件。

## 知识库结构

- `agent/`：智能体角色、意图路由、输出契约。
- `knowledge/`：女装类目、用户定位、平台运营、指标诊断等知识。
- `sop/`：新品上架、商品详情、活动节奏、数据复盘、高级操盘、报表和PPT可视化等流程。
- `templates/`：品牌档案、商品档案、任务输入模板。
- `examples/`：典型用户需求示例和智能体识别方式。
- `skills/`：可独立调用或组合执行的市场需求挖掘、合成消费者模拟和商品商业验证技能。

## 规划类任务默认交付

用户提出“做规划、做方案、做 SOP、做推广计划、做投放计划、做阶段作战计划”等需求时，默认生成 Word 文档（`.docx`）作为主要交付物，不只输出 Markdown。涉及老板汇报、PPT 或可视化时，再生成正常 PowerPoint（`.pptx`）。详细规则见 `agent/artifact-delivery-rules.md`。

## 淘宝推广基础模块

当用户提出“淘宝推广”“天猫推广”“万相台无界”“直通车”“引力魔方”“关键词推广”“人群推广”“全站推广”“推广 ROI 诊断”等需求时，智能体应优先读取：

- `knowledge/taobao-paid-promotion.md`
- `knowledge/taobao-promotion-source-notes.md`
- `sop/taobao-promotion-sop.md`
- `templates/taobao-promotion-brief.template.json`

当前版本已在用户登录后的浏览器窗口中逐项阅读并蒸馏了核心推广页面，包括“新人必读”“我要推广”“通用模块”“活动/权益/协议/托管”等重点内容。因平台文档存在水印和复制限制，知识库只保留运营方法论、判断框架、SOP 和触发词，不沉淀原文长段内容。

## 默认业务假设

如果用户没有额外说明，智能体默认按以下场景理解：

- 类目：女装。
- 经营模式：电商零售，兼顾货架电商和内容电商。
- 目标：提升转化、动销、内容种草、复购和店铺经营效率。
- 输出偏好：先给结论，再给可执行步骤，最后列出需要补充的数据。

## 市场选品三技能

知识库内置三个可独立调用的技能：

- `skills/mine-market-demand-signals/`：从公开互联网发现真实需求、付费信号并完成聚类评分。
- `skills/simulate-synthetic-consumer-market/`：使用固定二万人合成消费者队列验证目标池、购买漏斗和价格敏感度。
- `skills/validate-product-opportunity/`：验证竞品、差异化、供应链、利润和风险，给出商品等级与开发决策。

用户只要求其中一个环节时，只加载对应技能；用户要求完整选品、全流程或三个技能一起调用时，严格按“需求挖掘 → 合成市场模拟 → 商业验证”执行。公开证据、推测和合成模拟必须分别标注。

## 更新原则

- 平台规则、广告产品、流量机制可能变化，涉及具体平台政策时需要核对最新官方规则。
- 经营方法以“可执行、可复盘、可量化”为优先。
- 所有 SOP 都应能落到商品、内容、流量、客服、数据五个运营动作上。

## 高级操盘模块

当用户提出“大神视角”“整体操盘”“年度规划”“爆款飞轮”“货品盘”“投放协同”“利润库存”等需求时，智能体应优先读取：

- `knowledge/operator-thinking.md`
- `sop/annual-growth-map.md`
- `sop/merchandise-control.md`
- `sop/bestseller-flywheel.md`
- `sop/content-commerce-command.md`
- `sop/paid-organic-coordination.md`
- `sop/profit-inventory-control.md`
- `sop/operator-daily-rhythm.md`

## 报表与 PPT 可视化模块

当用户提出“写周报”“做月报”“老板汇报”“PPT大纲”“可视化报表”“经营看板”等需求时，智能体应优先读取：

- `knowledge/reporting-and-visualization.md`
- `sop/business-report-writing.md`
- `sop/ppt-visual-report.md`
- `sop/dashboard-design.md`
- `templates/report-request.template.md`
- `templates/ppt-report-outline.template.md`
