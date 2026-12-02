# AGENTS

这个仓库是**一人公司（OPC）负责人的技能库 + 管理者**，工具无关：技能遵循 [Agent Skills 规范](spec/agent-skills-spec.md)，不依赖任何厂商私有的插件清单或运行时。

- 先读根目录 `SKILL.md`：它定义了这个库的定位、收录标准、metadata 规范和维护流程。
- 技能实体在 `skills/<name>/SKILL.md`，分类定义在 `catalog/taxonomy.yaml`（唯一事实来源），索引在 `catalog/index.md`。
- 下面的技能清单由 `./bin/opc build` 生成，**不要手工编辑**。
- 新增/收录技能、改分类、改任何 frontmatter 之后，必须运行 `./bin/opc build` 并让它通过校验。
- 日常先查再答：`./bin/opc search <关键词>` 找技能，`./bin/opc stats` 看分类空缺；不要凭印象说「库里有/没有」。

<skills_system priority="1">

## Available Skills

<!-- SKILLS:START -->
<available_skills>

<skill>
<name>value-proposition</name>
<description>用 6 段 JTBD 模板写清价值主张——Who / Why / What before / How / What after / Alternatives，最后收敛成 1–2 句价值主张陈述和一句定位陈述。当用户要写价值主张、想讲清客户为什么选你而不是替代方案、做定位与差异化分析、或者要一版能直接放进落地页和销售话术的主文案时使用。</description>
<category>strategy</category>
<location>project</location>
</skill>

<skill>
<name>launch</name>
<description>规划产品或功能的发布：判断够不够格发布、什么时候宣布、怎么被看见。覆盖 Product Hunt、beta 与 early access、waitlist、发布检查清单、changelog 与更新公告、发布后的持续运营。当用户要做发布计划、问「这东西能不能发了」、准备发布素材、或者要把已上线的改动变成一次公告时使用。</description>
<category>growth</category>
<location>project</location>
</skill>

<skill>
<name>create-prd</name>
<description>写一份 1–2 页、能直接拍板的 PRD，8 段结构：摘要、背景、目标与关键结果、市场细分、价值主张（6 段 JTBD）、方案、发布范围。也用来评审已有 PRD 的漏洞。当用户要写 PRD、把需求整理成规格、定义第一版范围、或者问「这个需求该不该做、先做什么」时使用。</description>
<category>product</category>
<location>project</location>
</skill>

<skill>
<name>algorithmic-art</name>
<description>Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, algorithmic art, flow fields, or particle systems. Create original algorithmic art rather than copying existing artists' work to av…</description>
<category>design</category>
<location>project</location>
</skill>

<skill>
<name>canvas-design</name>
<description>Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, design, or other static piece. Create original visual designs, never copying existing artists' work to avoid copyright violations.</description>
<category>design</category>
<location>project</location>
</skill>

<skill>
<name>frontend-design</name>
<description>Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, artifacts, posters, or applications (examples include websites, landing pages, dashboards, React components, HTML/CSS layouts, or when styling/beautif…</description>
<category>design</category>
<location>project</location>
</skill>

<skill>
<name>theme-factory</name>
<description>Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fonts that you can apply to any artifact that has been creating, or can generate a new theme on-the-fly.</description>
<category>design</category>
<location>project</location>
</skill>

<skill>
<name>ego-browser</name>
<description>需要浏览器时优先用它：打开和操作网站、填表、点按钮、截图、抽取页面数据、登录，以及其他浏览器自动化；也用于 Web 应用测试、dogfooding、QA、bug 排查和体验评审。ego-browser（ego lite）是同时面向人和 Agent 的 Chromium 浏览器，Agent 在独立的 Space 里干活，能复用用户已登录的站点与个人上下文，也不会抢占用户的标签页。依赖本机安装 ego lite 应用。</description>
<category>engineering</category>
<location>project</location>
</skill>

<skill>
<name>mcp-builder</name>
<description>Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building MCP servers to integrate external APIs or services, whether in Python (FastMCP) or Node/TypeScript (MCP SDK).</description>
<category>engineering</category>
<location>project</location>
</skill>

<skill>
<name>web-artifacts-builder</name>
<description>Suite of tools for creating elaborate, multi-component self-contained HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex artifacts requiring state management, routing, or shadcn/ui components - not for simple single-file HTML/JSX artifacts.</description>
<category>engineering</category>
<location>project</location>
</skill>

<skill>
<name>webapp-testing</name>
<description>Toolkit for interacting with and testing local web applications using Playwright. Supports verifying frontend functionality, debugging UI behavior, capturing browser screenshots, and viewing browser logs.</description>
<category>engineering</category>
<location>project</location>
</skill>

<skill>
<name>internal-comms</name>
<description>A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. The agent should use this skill whenever asked to write some sort of internal communications (status reports, leadership updates, 3P updates, company newsletters, FAQs, incident…</description>
<category>content</category>
<location>project</location>
</skill>

<skill>
<name>slack-gif-creator</name>
<description>Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request animated GIFs for Slack like "make me a GIF of X doing Y for Slack.</description>
<category>content</category>
<location>project</location>
</skill>

<skill>
<name>doc-coauthoring</name>
<description>Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs, decision docs, or similar structured content. This workflow helps users efficiently transfer context, refine content through iteration, and verify the do…</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>docx</name>
<description>Comprehensive document creation, editing, and analysis with support for tracked changes, comments, formatting preservation, and text extraction. When the agent needs to work with professional documents (.docx files) for: (1) Creating new documents, (2) Modifying or editing content, (3) Working with…</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>pdf</name>
<description>Comprehensive PDF manipulation toolkit for extracting text and tables, creating new PDFs, merging/splitting documents, and handling forms. When the agent needs to fill in a PDF form or programmatically process, generate, or analyze PDF documents at scale.</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>pptx</name>
<description>Presentation creation, editing, and analysis. When the agent needs to work with presentations (.pptx files) for: (1) Creating new presentations, (2) Modifying or editing content, (3) Working with layouts, (4) Adding comments or speaker notes, or any other presentation tasks</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>xlsx</name>
<description>Comprehensive spreadsheet creation, editing, and analysis with support for formulas, formatting, data analysis, and visualization. When the agent needs to work with spreadsheets (.xlsx, .xlsm, .csv, .tsv, etc) for: (1) Creating new spreadsheets with formulas and formatting, (2) Reading or analyzing…</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>skill-creator</name>
<description>Guide for creating effective skills. This skill should be used when users want to create a new skill (or update an existing skill) that extends the agent's capabilities with specialized knowledge, workflows, or tool integrations.</description>
<category>meta</category>
<location>project</location>
</skill>

</available_skills>
<!-- SKILLS:END -->

</skills_system>

## 硬性规则

1. 一个技能只有一个 `category`，必须是 `catalog/taxonomy.yaml` 里的 id；跨领域信息写进 `tags`。
2. `skills/<name>/` 目录名必须与 frontmatter 的 `name` 完全一致（kebab-case）。
3. 收录他人技能必须保留原许可证与署名，并填 `source: upstream | community` 与 `license`（SPDX 标识）；许可证全文归档到 `THIRD_PARTY_NOTICES.md`，或作为 `LICENSE.txt` 随技能目录保留。
4. 每个外来技能都要在 `catalog/upstream.yaml` 登记 `repo` / `ref` / `path`，并用 `./bin/opc sync --record` 建立同步基线；否则 `check` 会提醒，也查不到上游更新。
5. 技能目录里只放四类东西：`SKILL.md`、`scripts/`、`references/`、`assets/`。散在根目录的 `.md` / `.py` 会被 `check` 提示归位；自带的工具链目录（如 `ooxml/`）与 Python 包（如 `core/`）保留原名并在 SKILL.md 里说明。
4. 不手写 `catalog/index.md` 与本文件的技能清单——一律由脚本生成。
5. 技能的 description 写「做什么 + 什么时候用」，不要写营销话术。
