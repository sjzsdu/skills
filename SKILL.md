---
name: opc-skills-manager
description: 一人公司（OPC）负责人的技能库管理器。用于两类任务：(1) 为当前任务从本库挑出并启用合适的技能；(2) 维护技能库本身——新建技能、收录别人的技能、给技能分类打标、评审技能质量、重建索引与 marketplace。当用户提到「技能库 / skills / 给这个 skill 分类 / 收录这个 skill / 把这个流程做成技能 / 库里有什么」时使用。
category: meta
tags: [skills, curation, taxonomy, library, manager]
status: stable
source: self
license: MIT
---

# OPC Skills Manager

这个仓库本身就是一个技能：它知道库里有什么、遇到什么任务该加载哪个、以及怎么往里加新东西。技能的实体在 `skills/<name>/SKILL.md`，分类定义在 `catalog/taxonomy.yaml`，索引在 `catalog/index.md`。

## 设计原则

1. **只服务一个角色**：一人公司负责人。他是 CEO + 销售 + 交付 + 财务。技能要么替掉他一件重复的事，要么替掉他一个不擅长的判断。做不到这两点的技能不进库。
2. **少而精**：库的价值在于「一眼能选对」，不在于数量。同类技能超过 3 个就该合并，而不是并列。
3. **可执行**：技能的产出必须是能直接用的东西（文档、脚本、清单、报价单、文案），不是"建议你去思考一下"。
4. **可验证**：每个技能都要有检查清单，让使用者能判断这次用得对不对。

## 一、为任务挑选技能

1. 先定位工作流：这件事属于哪个分类？对照 `catalog/taxonomy.yaml` 的 `when` 字段。
2. 用 `./bin/opc search <关键词>` 或 `catalog/index.md` 里该分类的条目，按 description 匹配具体场景；`opc stats` 看分类空缺。
3. 一次最多启用 2–3 个技能。宁可少加载，也不要为了"更全面"塞满上下文。
4. 技能之间冲突时（如两套文案风格），选更具体、更贴近本次交付物的那个，并在回复里说明取舍。
5. 没有合适的技能：直接干活，然后按下面流程把它沉淀成新技能（这是这个库增长的主要方式）。

## 二、收录别人的技能

收到一个外部技能（zip、仓库、单文件 SKILL.md）时按序执行：

1. **读**：完整读一遍 SKILL.md 和它的脚本，确认没有可疑的联网/上传行为。
2. **判**：用下面的「收录标准」打分，低于 4 分不收录，直接说明理由。
3. **改**：不合本库规范的先改造——中文化关键说明、补齐 frontmatter、删掉与本库无关的平台绑定。
4. **落**：`./bin/opc new <category> <name>` 建骨架，再把内容并进去（保持原有 license 与来源声明）。
5. **记**：frontmatter 里 `source: upstream`（他人）/ `community`（社区），`license` 必须填。许可证不明确的技能不收录。
6. **登**：在 `catalog/upstream.yaml` 记一条（`repo` / `ref` / `path` / `license`），再跑 `./bin/opc sync --record` 建立同步基线。没登记的技能 `check` 会提醒，也查不到上游更新。
7. **验**：`./bin/opc build`，索引与 AGENTS.md 清单一起刷新。

## 三、把一段流程做成技能

当同一件事被做过 2 次以上，或者用户说"以后都这样做"，就沉淀：

1. 复盘这次实际怎么做的，写出步骤，**去掉只对这次成立的细节**。
2. 判断哪些步骤能脚本化：能脚本化的写成 `scripts/`，模型只负责判断和调度。
3. 写 description 时从"用户会怎么开口"出发，而不是从"这个技能多厉害"出发。
4. 选分类：一个技能只能有一个 `category`（主分类），跨领域的用 `tags` 补充。
5. 函数命名、输出路径都要具体，不要留"根据情况而定"。

## 四、收录标准（满分 10，≥4 收录）

| 维度 | 问题 | 权重 |
| --- | --- | --- |
| 相关性 | 一人公司负责人真的会用到吗？多久一次？ | 3 |
| 可执行 | 有明确步骤和产出物，而不是泛泛建议？ | 2 |
| 可验证 | 有检查清单/示例，能判断对错？ | 2 |
| 复用性 | 换一个项目还能用？还是会绑定某次的具体信息？ | 2 |
| 成本 | 依赖少、上下文占用小、不需要额外付费服务？ | 1 |

任一维度出现「可疑脚本 / 无许可证 / 需要密钥但不说明来源」直接拒绝，不进入打分。

## 五、元数据规范

每个 `skills/<name>/SKILL.md` 的 frontmatter：

```yaml
name: kebab-case，必须与目录名一致
description: 做什么 + 什么时候用（≤1024 字符，写触发场景）
category: taxonomy.yaml 里的 id（只能一个）
tags: [小写短词，补充分类覆盖不到的检索词]
status: draft | beta | stable | deprecated
source: self | upstream | community
license: MIT / Apache-2.0 / 专有许可证名称（SPDX 标识；完整条款归档在 THIRD_PARTY_NOTICES.md，或随技能附带的 LICENSE.txt）
```

规则：
- `status: draft` 表示可用但未在真实任务中验证过；连续用顺 2 次再升 `stable`。
- `deprecated` 保留文件但不再出现在 AGENTS.md 清单中，`check` 会提示清理。
- 不自建 `INDEX.md`、不改 `catalog/index.md`、不改 AGENTS.md 清单——一律由脚本生成。

## 六、目录约定

```
skills/<name>/SKILL.md      入口，必需
skills/<name>/scripts/      确定性执行的文件
skills/<name>/references/   长文档、查表、行业数据
skills/<name>/assets/       模板、字体、图片
catalog/taxonomy.yaml       分类定义（人工维护，唯一事实来源）
catalog/upstream.yaml       上游来源登记（人工维护，外来技能必登记）
catalog/upstream.lock.json  同步基线（生成，勿手改）
catalog/index.md            索引（生成，勿手改）
bin/opc                     CLI 入口
scripts/catalog.py          CLI 实现：校验 / 索引 / 搜索 / 安装 / 脚手架
template/SKILL.md           新技能模板
LICENSE                     本库原创部分的许可（MIT）
THIRD_PARTY_NOTICES.md      第三方材料与各技能许可证归档（Apache 2.0 等全文）
```

## 七、命令

一切操作走 `./bin/opc`（等价于 `python3 scripts/catalog.py`）：

```bash
./bin/opc list                          # 按分类列出全部技能
./bin/opc search 部署 监控               # 搜索（多个词同时命中）
./bin/opc show <技能名>                  # 元数据、附件、路径
./bin/opc stats                         # 各分类数量、来源分布、核心空缺
./bin/opc install <技能名...> | --all    # 链接进技能目录（--dest，默认 ~/.agents/skills）
./bin/opc new <分类> <kebab-case 名>     # 新建技能骨架
./bin/opc check                         # 校验，有错退出码 1
./bin/opc build                         # 校验通过后重建 index.md / AGENTS.md 清单
```

再加上「技能从哪来」这一组：

```bash
./bin/opc sources                       # 外来技能的上游、许可证、基线、本地是否改动过
./bin/opc sync --check                  # 问上游有没有新提交（有更新退出码 1）
./bin/opc sync --record                 # 同步完内容后把当前上游提交记为基线
```

回答「这个能力库里有没有」时，先跑 `opc search`，再跑 `opc stats` 看分类空缺，不要凭印象回答。

## 八、维护节奏

- **每次改动后**：`build`。索引与索引不一致的库等于没有管理。
- **每月**：`sync --check` 看外来技能的上游有没有新版本。有更新就先看 diff 再决定要不要跟进——我们的 frontmatter 和部分措辞是改过的，直接覆盖会丢本地改造。跟进完跑 `sync --record`。
- **每月**：把 `status: stable` 但三个月没被加载过的技能降级或删除。
- **每季**：检查空缺分类（taxonomy 里 `priority: core` 且数量为 0 的），这是库下一步最该补的地方。

## 九、边界

- 不替用户决定要不要做某个业务决策，只提供结构和选项。
- 不修改用户未指定的技能内容；收录他人技能时保留原 license 与署名。
- 不生成无法验证的数据；引用拿不到就写清楚拿不到。
