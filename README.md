# OPC Skills

一人公司负责人用的技能库，以及管理这个库的命令行工具。

一个技能就是一段可重复执行的流程，放在 `skills/<name>/SKILL.md`。格式遵循 [Agent Skills 规范](https://agentskills.io/specification)：工具只读 frontmatter 里的 `name` 和 `description` 决定要不要加载，正文按需读取。仓库根目录的 `SKILL.md` 把整库描述成一个技能，agent 读到它就知道库里有什么、哪个任务该用哪个技能、怎么加新的。

当前收录 19 个技能，分属 11 个分类中的 8 个；sales、ops、finance-legal 仍空缺。

## 快速开始

只依赖 `python3`（3.9+），没有第三方包。

```bash
git clone <repo-url> && cd skills

./bin/opc list                        # 按分类列出全部技能
./bin/opc search 发布                  # 按名称、描述、标签搜索
./bin/opc show pdf                    # 查看单个技能的元数据与路径
./bin/opc install --all --dry-run     # 预演：会把哪些技能链接到哪里
./bin/opc install --all               # 符号链接进 ~/.agents/skills
```

`bin/opc` 是 `python3 scripts/catalog.py` 的 shell 包装，不用 CLI 也可以直接跑脚本。

## 命令

| 命令 | 作用 |
| --- | --- |
| `list` | 按分类分组列出，支持 `--category` / `--source` / `--status` / `--json` |
| `search` | 在 name、description、tags、category 里搜索，多个词需同时命中；无结果时退出码 1 |
| `show` | 单个技能的全部元数据、附件目录、上游与同步基线 |
| `install` | 符号链接进 agent 技能目录（默认 `~/.agents/skills`，`--dest` 改目标，`--dry-run` 预演，已存在不覆盖） |
| `new` | 从 `template/SKILL.md` 生成骨架，校验分类与 kebab-case 命名 |
| `sources` | 列出登记的上游来源、许可证、当前基线，以及本地是否改过 |
| `sync` | `--check` 查上游有没有新提交（有更新退出码 1，可放进定时任务）；`--record` 写入新基线 |
| `check` | 校验元数据、分类与附件目录，有错退出码 1 |
| `build` | 校验后重建 `catalog/index.md` 和 `AGENTS.md` 里的技能清单，校验不通过则不写文件 |
| `stats` | 各分类数量、来源分布、空缺分类 |

## 目录结构

```
.
├── SKILL.md                  # 本库自身作为一个技能
├── README.md
├── AGENTS.md                 # agent 指令 + 脚本生成的技能清单
├── THIRD_PARTY_NOTICES.md    # 第三方许可证全文与署名
├── catalog/
│   ├── taxonomy.yaml         # 分类定义，人工维护
│   ├── upstream.yaml         # 每个外来技能的来源与许可证，人工维护
│   ├── upstream.lock.json    # 上游提交 sha + 本地内容指纹，脚本生成
│   └── index.md              # 技能索引，脚本生成
├── bin/opc                   # CLI 入口
├── scripts/catalog.py        # 校验、建索引、搜索、安装、脚手架
├── template/SKILL.md         # 新技能模板
├── skills/<name>/SKILL.md    # 技能实体，附件放在 scripts/ references/ assets/
└── 项目概述.md               # 需求与设计说明
```

## 技能格式

```yaml
---
name: kebab-case            # 必须与目录名一致
description: 做什么 + 什么时候用   # 决定 agent 是否加载
category: strategy          # taxonomy.yaml 里的 id，只能一个
tags: [pricing, proposal]   # 补充分类覆盖不到的检索词
status: draft | beta | stable | deprecated
source: self | upstream | community
license: MIT
---
```

`status: deprecated` 的技能保留文件，但不出现在索引和 AGENTS.md 清单里。

技能目录里只放四类东西：`SKILL.md`、`scripts/`（可执行）、`references/`（长文档、查表）、`assets/`（模板、字体、图片）。散在根目录的 `.md` / `.py` 会被 `check` 提示归位。自带工具链的目录（如 docx 的 `ooxml/`）保留原名，并在 SKILL.md 里说明。

## 分类

分类按负责人的工作流切分，不按技术栈切分。定义在 `catalog/taxonomy.yaml`，每个分类带 `priority`（`core` / `support` / `meta`），用于统计「核心空缺」。

| 分类 | 关注 |
| --- | --- |
| 战略与定位 `strategy` | 做什么、卖给谁、凭什么赢 |
| 获客与增长 `growth` | 让目标客户找到你 |
| 销售与客户 `sales` | 从机会到回款与复购 |
| 产品与交付 `product` | 需求到范围、排期与验收 |
| 设计与交互 `design` | 界面、视觉与交互的第一版 |
| 工程与全栈 `engineering` | 把东西做出来并跑得动 |
| 运维与自动化 `ops` | 线上稳定与重复劳动自动化 |
| 内容与品牌 `content` | 对外的表达与素材复用 |
| 财务与法务 `finance-legal` | 现金、税务、合同、合规 |
| 知识与文档 `knowledge` | 文档、表格、演示、PDF 与经验沉淀 |
| 元技能 `meta` | 创建与评审技能、维护本库 |

## 收录一个外部技能

1. 完整读一遍它的 `SKILL.md` 与脚本，确认没有可疑的联网或上传行为。
2. 打分（满分 10，低于 4 分不收）：相关性 3、可执行 2、可验证 2、复用性 2、成本 1。
3. `./bin/opc new <分类> <名字>` 建骨架，把内容并进去。
4. 填 `source: upstream|community` 与 `license`，保留原署名，许可证全文归档到 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)。
5. 在 `catalog/upstream.yaml` 登记 `repo` / `ref` / `path` / `license`，跑 `./bin/opc sync --record` 建立基线。
6. `./bin/opc build`。

无许可证、脚本可疑、需要密钥却不说来源的技能不收。外来技能的正文保留原文（现有技能为英文），这样 `sync --check` 的 diff 才有意义；改造只发生在 frontmatter 和少量平台绑定处。

## 跟踪上游更新

`catalog/upstream.yaml` 声明每个外来技能来自哪个仓库的哪个路径，`catalog/upstream.lock.json` 记录上次同步时的上游提交、本地内容指纹和时间。

```bash
./bin/opc sources         # 看登记表与基线，标出本地改动过的技能
./bin/opc sync --check    # 查上游有没有新提交
./bin/opc sync --record   # 手工同步内容后，更新基线
```

`sync` 只报告不覆盖：外来技能经过本地改造，自动拉取会丢掉这些改动。

## 装进其他 agent 工具

技能是标准的 `SKILL.md`，仓库不提供任何厂商专用的插件清单或市场文件。工具差异只在「链接到哪个目录」：

```bash
./bin/opc install --all --dry-run
./bin/opc install --all --dest /path/to/your/tool/skills
```

支持该规范的工具可以直接指向仓库根目录（把整库当一个技能），或指向 `skills/<name>`（只装一个）。`category`、`status`、`source` 只服务于本库的索引和统计，不影响规范要求的 `name` / `description`。

## 维护

- 改完任何技能或分类后跑 `build`。
- 同步外来技能内容后跑 `sync --record`，否则下次检查仍会报同一个更新。
- 每月跑一次 `sync --check`；三个月没被加载过的 `stable` 技能，降级或删除。
- `stats` 会列出 `priority: core` 但数量为 0 的分类，这是下一步优先补的地方。

## 许可证与来源

本库原创部分（`bin/opc`、`scripts/catalog.py`、`catalog/`、根 `SKILL.md`、`AGENTS.md` 与各文档）以 MIT 许可，见 [`LICENSE`](./LICENSE)。

`skills/` 下 19 个技能全部来自外部，登记在 [`catalog/upstream.yaml`](./catalog/upstream.yaml)：

- **anthropics/skills**（15 个）：10 个 Apache 2.0，全文见 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md#apache-license-20)。docx / pdf / pptx / xlsx 为 Anthropic 专有许可证，条款见各自 `LICENSE.txt`，再分发受原条款限制。doc-coauthoring 上游未附许可证。
- **phuryn/pm-skills**（2 个：`value-proposition`、`create-prd`）、**coreyhaines31/marketingskills**（1 个：`launch`）、**citrolabs/ego-lite**（1 个：`ego-browser`）：MIT，署名与全文见 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md#mit-license--收录的外部技能)。

收录外部技能时必须保留原始许可证与署名。自建技能目前为 0。
