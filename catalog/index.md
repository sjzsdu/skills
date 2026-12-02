# 技能索引

> 由 `python3 scripts/catalog.py build` 生成，请勿手工编辑。

共 **19** 个技能 · 11 个分类 · 生成于 2026-12-01

## 目录

- [战略与定位](#strategy) · 1
- [获客与增长](#growth) · 1
- [销售与客户](#sales) · 0 （空缺）
- [产品与交付](#product) · 1
- [设计与交互](#design) · 4
- [工程与全栈](#engineering) · 4
- [运维与自动化](#ops) · 0 （空缺）
- [内容与品牌](#content) · 2
- [财务与法务](#finance-legal) · 0 （空缺）
- [知识与文档](#knowledge) · 5
- [元技能](#meta) · 1

<a id="strategy"></a>

## 战略与定位 · `strategy`

**关注**：决定做什么、卖给谁、凭什么赢

**适用**：商业模式、市场与竞品、定位与差异化、定价策略、季度/年度规划、接不接某个客户或项目

| 技能 | 一句话 | 状态 | 来源 |
| --- | --- | --- | --- |
| [`value-proposition`](../skills/value-proposition/SKILL.md) | 用 6 段 JTBD 模板写清价值主张——Who / Why / What before / How / What after / Alternatives，最后收敛成 1–2 句价值主张陈述和一句定位陈述。当用户要写价值主张、想讲清客户为什么选你而不是替代方案、做定位与差异化分析、或者要一版能直接放进落地页和销售话术的主文案时使用。 | draft | community |

<a id="growth"></a>

## 获客与增长 · `growth`

**关注**：让目标客户主动找到你

**适用**：内容获客、SEO、冷启动与发布、投放、私域与社群、转介绍与渠道合作、增长实验

| 技能 | 一句话 | 状态 | 来源 |
| --- | --- | --- | --- |
| [`launch`](../skills/launch/SKILL.md) | 规划产品或功能的发布：判断够不够格发布、什么时候宣布、怎么被看见。覆盖 Product Hunt、beta 与 early access、waitlist、发布检查清单、changelog 与更新公告、发布后的持续运营。当用户要做发布计划、问「这东西能不能发了」、准备发布素材、或者要把已上线的改动变成一次公告时使用。 | draft | community |

<a id="sales"></a>

## 销售与客户 · `sales`

**关注**：把机会变成回款，把客户变成复购

**适用**：提案与报价、销售话术与异议处理、客户成功与续约、跟进节奏、CRM 与复盘

_空缺。这是下一步最该补的分类。_

<a id="product"></a>

## 产品与交付 · `product`

**关注**：把需求变成可交付的范围、排期与验收标准

**适用**：需求拆解与 PRD、MVP 与范围控制、排期与里程碑、SOP 与质检、外包与供应商管理、上线验收

| 技能 | 一句话 | 状态 | 来源 |
| --- | --- | --- | --- |
| [`create-prd`](../skills/create-prd/SKILL.md) | 写一份 1–2 页、能直接拍板的 PRD，8 段结构：摘要、背景、目标与关键结果、市场细分、价值主张（6 段 JTBD）、方案、发布范围。也用来评审已有 PRD 的漏洞。当用户要写 PRD、把需求整理成规格、定义第一版范围、或者问「这个需求该不该做、先做什么」时使用。 | draft | community |

<a id="design"></a>

## 设计与交互 · `design`

**关注**：界面、视觉与交互体验的第一版

**适用**：页面与组件设计、视觉风格与主题、海报与静态图、品牌规范、交互流程与原型、可用性走查

| 技能 | 一句话 | 状态 | 来源 |
| --- | --- | --- | --- |
| [`algorithmic-art`](../skills/algorithmic-art/SKILL.md) | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, algorithmic art, flow fields, o… | stable | upstream |
| [`canvas-design`](../skills/canvas-design/SKILL.md) | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, design, or other static piece. Create or… | stable | upstream |
| [`frontend-design`](../skills/frontend-design/SKILL.md) | Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, artifacts, posters, or applications (examples incl… | stable | upstream |
| [`theme-factory`](../skills/theme-factory/SKILL.md) | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fonts that you can apply to any artifact … | stable | upstream |

<a id="engineering"></a>

## 工程与全栈 · `engineering`

**关注**：一个人把东西真的做出来，并且跑得动

**适用**：前后端实现、技术选型与架构、API 与数据模型、MCP/Agent 集成、测试与调试、性能优化

| 技能 | 一句话 | 状态 | 来源 |
| --- | --- | --- | --- |
| [`ego-browser`](../skills/ego-browser/SKILL.md) | 需要浏览器时优先用它：打开和操作网站、填表、点按钮、截图、抽取页面数据、登录，以及其他浏览器自动化；也用于 Web 应用测试、dogfooding、QA、bug 排查和体验评审。ego-browser（ego lite）是同时面向人和 Agent 的 Chromium 浏览器，Agent 在独立的 Space 里干活，能复用用户已登录的站点与个人上下文，也不会抢占用户的标签页。依赖本机安装 eg… | draft | community |
| [`mcp-builder`](../skills/mcp-builder/SKILL.md) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building MCP servers to integrate extern… | stable | upstream |
| [`web-artifacts-builder`](../skills/web-artifacts-builder/SKILL.md) | Suite of tools for creating elaborate, multi-component self-contained HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex artifacts requiring state… | stable | upstream |
| [`webapp-testing`](../skills/webapp-testing/SKILL.md) | Toolkit for interacting with and testing local web applications using Playwright. Supports verifying frontend functionality, debugging UI behavior, capturing browser screenshots, and viewing browser … | stable | upstream |

<a id="ops"></a>

## 运维与自动化 · `ops`

**关注**：让线上跑得稳，让重复劳动消失

**适用**：部署与发布、监控告警与日志、备份与恢复、域名与证书、成本控制、脚本与定时任务、流程自动化

_空缺。这是下一步最该补的分类。_

<a id="content"></a>

## 内容与品牌 · `content`

**关注**：你本人和公司的对外表达

**适用**：长文与短文、视频与播客脚本、社媒与 newsletter、公告与内部沟通、已有素材的二次利用

| 技能 | 一句话 | 状态 | 来源 |
| --- | --- | --- | --- |
| [`internal-comms`](../skills/internal-comms/SKILL.md) | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. The agent should use this skill whenever asked to write some sort of internal… | stable | upstream |
| [`slack-gif-creator`](../skills/slack-gif-creator/SKILL.md) | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request animated GIFs for Slack like "make me a … | stable | upstream |

<a id="finance-legal"></a>

## 财务与法务 · `finance-legal`

**关注**：现金、税务、合同、合规这些不能出错的事

**适用**：报价与发票、现金流与预算、税务申报、合同与条款、隐私政策与合规、版权与许可

_空缺。这是下一步最该补的分类。_

<a id="knowledge"></a>

## 知识与文档 · `knowledge`

**关注**：把一次性的经验沉淀成可复用资产

**适用**：文档/表格/演示/PDF 处理、研究与调研、会议纪要与复盘、SOP 库与第二大脑、资料归档

| 技能 | 一句话 | 状态 | 来源 |
| --- | --- | --- | --- |
| [`doc-coauthoring`](../skills/doc-coauthoring/SKILL.md) | Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs, decision docs, or similar structured content. This wo… | stable | upstream |
| [`docx`](../skills/docx/SKILL.md) | Comprehensive document creation, editing, and analysis with support for tracked changes, comments, formatting preservation, and text extraction. When the agent needs to work with professional documen… | stable | upstream |
| [`pdf`](../skills/pdf/SKILL.md) | Comprehensive PDF manipulation toolkit for extracting text and tables, creating new PDFs, merging/splitting documents, and handling forms. When the agent needs to fill in a PDF form or programmatical… | stable | upstream |
| [`pptx`](../skills/pptx/SKILL.md) | Presentation creation, editing, and analysis. When the agent needs to work with presentations (.pptx files) for: (1) Creating new presentations, (2) Modifying or editing content, (3) Working with lay… | stable | upstream |
| [`xlsx`](../skills/xlsx/SKILL.md) | Comprehensive spreadsheet creation, editing, and analysis with support for formulas, formatting, data analysis, and visualization. When the agent needs to work with spreadsheets (.xlsx, .xlsm, .csv, … | stable | upstream |

<a id="meta"></a>

## 元技能 · `meta`

**关注**：让技能本身更好用

**适用**：创建与打磨技能、评审技能质量、设计可复用工作流、提示词与评测、技能库维护

| 技能 | 一句话 | 状态 | 来源 |
| --- | --- | --- | --- |
| [`skill-creator`](../skills/skill-creator/SKILL.md) | Guide for creating effective skills. This skill should be used when users want to create a new skill (or update an existing skill) that extends the agent's capabilities with specialized knowledge, wo… | stable | upstream |

## 收录标准

相关性 3 · 可执行 2 · 可验证 2 · 复用性 2 · 成本 1，满分 10，≥4 收录。
判断细则见根目录 `SKILL.md`。
