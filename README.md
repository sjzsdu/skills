# OPC Skills

> 一人公司（OPC, One-Person Company）负责人的技能库：**收集**别人做得好的，**自建**自己反复要用的，**分类**管理，**复用到每一个真实任务里**。

一个人开公司，意味着同时是 CEO、销售、交付、财务、法务、市场。真正稀缺的不是模型能力，而是「这件事我上次已经有一套做法」。这个仓库就是那套做法的仓库——每个技能是一段被验证过、可以重复执行的流程。

这个仓库**本身也是一个技能**：根目录的 `SKILL.md` 让 agent 知道库里有什么、遇到什么任务该加载哪个、以及怎么往里加新东西。

## 核心设计

1. **按工作流分类，不按技术栈分类。** 找技能的人问的是「我要做报价单」，不是「我要用 python」。
2. **元数据即索引，索引由脚本生成。** 分类写在 `catalog/taxonomy.yaml`，技能自述写在各自 frontmatter，`index.md` 与 AGENTS.md 清单都由脚本产出，永远不会有"文档过期"的问题。
3. **技能扁平存放。** `skills/<name>/SKILL.md` 保持与任意遵循 Agent Skills 规范的工具兼容，分类靠元数据而不是靠目录层级。
4. **先有标准，再有数量。** 收录标准见下方，低于 4 分不进库。

## 分类体系

| 分类 | 关注 | 典型场景 |
| --- | --- | --- |
| 战略与定位 `strategy` | 决定做什么、卖给谁、凭什么赢 | 商业模式、定位、竞品、定价、年度规划 |
| 获客与增长 `growth` | 让目标客户主动找到你 | 内容获客、SEO、冷启动、投放、私域 |
| 销售与客户 `sales` | 把机会变成回款 | 提案报价、话术与异议、客户成功、续约 |
| 产品与交付 `product` | 把需求变成范围、排期与验收 | 需求拆解、PRD、MVP、SOP、外包管理、上线验收 |
| 设计与交互 `design` | 界面与体验的第一版 | 页面与组件、视觉风格与主题、海报、品牌规范、交互与原型 |
| 工程与全栈 `engineering` | 一个人把东西做出来并跑得动 | 前后端实现、技术选型、API、MCP/Agent 集成、测试调试 |
| 运维与自动化 `ops` | 让线上跑得稳、让重复劳动消失 | 部署发布、监控日志、备份、域名证书、脚本与定时任务 |
| 内容与品牌 `content` | 你本人和公司的表达 | 长短文、脚本、社媒与 newsletter、公告、素材复用 |
| 财务与法务 `finance-legal` | 不能出错的那些事 | 发票、现金流、税务、合同、合规 |
| 知识与文档 `knowledge` | 把经验沉淀成资产 | 文档/表格/演示/PDF、研究、纪要、SOP 库 |
| 元技能 `meta` | 让技能本身更好用 | 创建与评审技能、工作流设计、库维护 |

完整定义（含每个分类的 `when` 触发描述）在 [`catalog/taxonomy.yaml`](./catalog/taxonomy.yaml)。

## 目录结构

```
.
├── SKILL.md                  # 本库自身作为技能（元技能入口）
├── README.md
├── AGENTS.md                 # agent 指令 + 自动生成的技能清单
├── catalog/
│   ├── taxonomy.yaml         # 分类定义（人工维护，唯一事实来源）
│   └── index.md              # 技能索引（脚本生成）
├── bin/opc                   # CLI 入口（等价于 python3 scripts/catalog.py）
├── scripts/catalog.py        # 校验 / 建索引 / 搜索 / 安装 / 脚手架
├── template/SKILL.md         # 新技能模板
├── skills/<name>/SKILL.md    # 技能实体（+ scripts/ references/ assets/）
├── spec/                     # Agent Skills 规范外链
└── 项目概述.md               # 需求与设计说明
```

## 用 CLI 管理（`bin/opc`）

所有日常动作都从一个入口走，不需要记目录结构：

```bash
./bin/opc list                       # 按分类列出全部技能
./bin/opc list --category design     # 只看「设计与交互」
./bin/opc search 部署                 # 按名称/描述/标签搜索（多个词同时命中）
./bin/opc show frontend-design       # 看一个技能的元数据、附件与路径
./bin/opc stats                      # 各分类数量、来源分布、空缺分类
./bin/opc install --all --dry-run    # 预演把技能链接进 agent 技能目录（默认 ~/.agents/skills）
./bin/opc install frontend-design    # 只装一个（符号链接，不复制）
./bin/opc new sales proposal-generator   # 建骨架，再用编辑器填内容
./bin/opc build                      # 校验 + 重建索引 / AGENTS.md 清单
./bin/opc check                      # 只校验，有错退出码 1
```

| 命令 | 做什么 |
| --- | --- |
| `list` | 按分类分组列出，支持 `--category/--source/--status/--json` |
| `search` | 在 name、description、tags、category 里全文搜 |
| `show` | 单个技能的全部元数据、附件目录与路径 |
| `install` | 符号链接进 agent 技能目录（默认 `~/.agents/skills`，`--dest` 改目标，`--dry-run` 预演，已存在不覆盖） |
| `new` | 从 `template/SKILL.md` 生成骨架，校验分类与 kebab-case |
| `check` / `build` / `stats` | 校验、生成、盘点（含「核心空缺」） |

`build` 会同时更新两处：`catalog/index.md` 与 `AGENTS.md` 里的技能清单。校验不通过时不会写入任何文件。

`bin/opc` 只是一个 POSIX shell 包装，实质是 `python3 scripts/catalog.py`——不想用 CLI 时直接跑脚本也可以。

## 装进任意 agent 工具

技能就是 `skills/<name>/SKILL.md`，格式遵循 [Agent Skills 规范](https://agentskills.io/specification)：工具只读 frontmatter 的 `name` + `description` 来决定是否加载，正文按需读取。所以本库不提供任何厂商专用的插件清单或市场文件，工具差异只体现在「链接到哪个目录」这一步：

```bash
./bin/opc install --all --dry-run                          # 先看会把什么放到哪
./bin/opc install --all --dest /path/to/your/tool/skills   # 符号链接，不复制
```

任何支持该规范的工具（openskills、Cursor、Codex 等）都可以直接指向仓库根目录（把整库当作一个技能），或指向 `skills/<name>`（只装单个技能）。不适配任何一家厂商的私有字段——我们的 `category`、`status`、`source` 只服务于本库自己的索引与统计，不影响规范要求的 `name` / `description`。

## 收录一个外部技能

1. 完整读一遍它的 `SKILL.md` 与脚本，确认没有可疑的联网/上传行为。
2. 打分（满分 10，≥4 才收）：相关性 3 · 可执行 2 · 可验证 2 · 复用性 2 · 成本 1。
3. `./bin/opc new <分类> <名字>` 建骨架，把内容并进去。
4. 补 `source: upstream|community` 与 `license`，保留原署名；许可证全文归档到 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)。
5. `./bin/opc build`。

无许可证、有可疑脚本、需要密钥却不说来源的技能，一律不收。

## 元数据规范

```yaml
---
name: kebab-case            # 必须与目录名一致
description: 做什么 + 什么时候用   # 决定 agent 是否会加载它
category: strategy          # taxonomy.yaml 里的 id，只能一个
tags: [pricing, proposal]   # 补充分类覆盖不到的检索词
status: draft | beta | stable | deprecated
source: self | upstream | community
license: MIT
---
```

`status: deprecated` 的技能保留文件，但不会出现在 AGENTS.md 清单与索引里。

## 维护节奏

- 每次改动后 `build`。
- 每月：三个月没被加载过的 `stable` 技能，降级或删除。
- 每季：`stats` 会列出「核心空缺」——`priority: core` 但数量为 0 的分类，这是下一步最该补的地方。

## 来源与许可证

本库**原创部分**（`bin/opc`、`scripts/catalog.py`、`catalog/`、根 `SKILL.md`、`AGENTS.md` 与各文档）以 MIT 许可，见 [`LICENSE`](./LICENSE)。

`skills/` 下 15 个技能全部来自 [anthropics/skills](https://github.com/anthropics/skills)：其中 10 个为 Apache 2.0，全文归档在 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md#apache-license-20)，各自 frontmatter 标 `license: Apache-2.0`；docx / pdf / pptx / xlsx 为 Anthropic 专有许可证，条款见各自 `LICENSE.txt`，其再分发受原条款限制。

收录外部技能时**必须**保留其原始许可证与署名。

自建技能目前为 0：这是当前最大的短板，`opc stats` 会把它算进核心空缺。
