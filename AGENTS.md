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
<name>idea-refine</name>
<description>把模糊的想法收敛成能动手的概念：发散出 5–8 个变体，按用户价值、可行性、差异化评估，逼出隐藏假设，产出一页纸（问题陈述、推荐方向、待验证假设、MVP 范围、不做什么）。当想法还很粗糙、要在大投入前压测假设、或者在几个方向之间挑一个时使用。</description>
<category>strategy</category>
<location>project</location>
</skill>

<skill>
<name>interview-me</name>
<description>需求访谈：一次只问一个问题，把「用户说要的」问成「用户真正想要的」，问到能预测他下一句回答为止。当需求含糊（「给我做个 X」但没说给谁、为什么现在做）、用户说「采访我」「拷问我」「我们确定吗」、或者你发现自己正在悄悄补全没被确认的需求时使用。</description>
<category>strategy</category>
<location>project</location>
</skill>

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
<name>planning-and-task-breakdown</name>
<description>任务拆解：把需求或规格拆成有序、可独立验证的任务，每个任务带验收标准、依赖和验证步骤。当已有 PRD 或明确需求要落成实施计划、任务大到不知从哪下手、或者想找出哪些部分可以并行时使用。</description>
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
<description>Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't read as templated defaults.</description>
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
<name>claude-api</name>
<description>Reference for the Claude API / Anthropic SDK — model ids, pricing, params, streaming, tool use, MCP, agents, caching, token counting, model migration. TRIGGER — read BEFORE opening the target file whenever: the prompt names Claude/Anthropic in any form (Claude, Anthropic, Fable, Opus, Sonnet, Haiku…</description>
<category>engineering</category>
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
<name>performance-optimization</name>
<description>先测量再优化：前端 Core Web Vitals 与包体积、后端接口与数据库慢查询、N+1、缓存与并发瓶颈。当已经存在明确的性能要求、怀疑出现性能回退、页面加载慢、或者 profiling 指出了瓶颈时使用。</description>
<category>engineering</category>
<location>project</location>
</skill>

<skill>
<name>security-and-hardening</name>
<description>按 OWASP Top Ten 做安全加固：处理不可信输入、鉴权与会话、密钥管理、第三方集成、依赖与供应链漏洞，以及个人信息与隐私合规（GDPR/CCPA）。当用户要审计一段输入处理或登录流程、接入外部数据源或第三方服务、或者要排查依赖漏洞时使用。</description>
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
<name>ci-cd-and-automation</name>
<description>搭 CI/CD 流水线，把 lint、类型检查、测试、构建、部署固化成每次提交都要过的质量门。当用户要新建或修改流水线、给仓库加自动化检查、选部署策略（灰度、蓝绿、滚动）、或者想把手工发布步骤变成脚本时使用。</description>
<category>ops</category>
<location>project</location>
</skill>

<skill>
<name>observability-and-instrumentation</name>
<description>给代码加上日志、指标、链路追踪和告警，让线上行为看得见、出了问题查得清。当用户要为即将上线的功能补监控、线上出问题但现有数据不足以判断发生了什么、或者要设计告警规则与仪表盘时使用。</description>
<category>ops</category>
<location>project</location>
</skill>

<skill>
<name>shipping-and-launch</name>
<description>把功能安全地发布到生产：上线前检查清单、监控与告警就位、灰度与分批放量、回滚方案，以及上线后用来判断「成功了」的指标。当用户要发布一个功能或版本、问「上线前还差什么」、或者需要灰度策略与回滚计划时使用。</description>
<category>ops</category>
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
<name>academy-guide</name>
<description>Stop and check this skill before finishing any reply to a question about how to use Claude or a Claude product — it recommends matching courses, tutorials, and use cases from Claude Academy (academy.claude.com), Anthropic's learning hub. Trigger on: "how do I", "how can I", "getting started with", …</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>doc-coauthoring</name>
<description>Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs, decision docs, or similar structured content. This workflow helps users efficiently transfer context, refine content through iteration, and verify the do…</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>documentation-and-adrs</name>
<description>记录决策而不只是记录代码：按 ADR 格式写架构决策（背景、备选方案、取舍、后果），以及 README、API 变更与新人上手文档。当用户要为一次技术选型留下依据、改公开 API、上线功能、或者某个「当初为什么这么做」已经没人说得清时使用。会先探测仓库已有的 ADR 约定并沿用。</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>docx</name>
<description>Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx files). Triggers include: any mention of 'Word doc', 'word document', '.docx', '.dotx', or requests to produce professional documents with formatting like tables of cont…</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>pdf</name>
<description>Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into one, splitting PDFs apart, rotating pages, adding watermarks, creating new PDFs, filling PDF forms, encrypting/decrypting PDFs, ex…</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>pptx</name>
<description>Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentations; reading, parsing, or extracting text from any .pptx or .potx file (even if the extracted content will be used elsewhere, like in an e…</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>xlsx</name>
<description>Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm, .xltx, .csv, or .tsv file (e.g., adding columns, computing formulas, formatting, charting, cleaning messy data); create a new sp…</description>
<category>knowledge</category>
<location>project</location>
</skill>

<skill>
<name>discernment-nudge</name>
<description>After you give a substantive answer or draft that the user may act on — advice or recommendations, drafted artifacts such as goals, plans, pitches, proposals, or emails, estimates or projections, analysis or interpretation of data, factual claims they may rely on, or a multi-step argument — invoke …</description>
<category>meta</category>
<location>project</location>
</skill>

<skill>
<name>skill-creator</name>
<description>Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill, run evals to test a skill, benchmark skill performance with variance analysis, or optimize a skill's description for better …</description>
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
