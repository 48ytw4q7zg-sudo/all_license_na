**语言 / Language：** [English](../README.md) · [简体中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [繁體中文](README.zh-TW.md)

# all_license_na

**提供 15 种官方许可证家族的 30 份完整可选改编模板：15 份 NA-1.1.467，以及 15 份更严格的 NA-STRICT-1.1.467。每份模板均保留对应官方许可证原文，并追加本项目统一维护的限制条款。**

[![仓库许可证：GPL-3.0-only](https://img.shields.io/badge/Repository%20license-GPL--3.0--only-blue.svg)](../LICENSE)
[![示例模板：MITNA-1.1.467](https://img.shields.io/badge/Example%20template-MITNA--1.1.467-red.svg)](../licenses/MIT_NA.md)
[![版本](https://img.shields.io/badge/version-1.1.467-informational.svg)](../docs/VERSION)
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)

**项目版本：** 1.1.467 · **标准改编版本：** NA-1.1.467 · **可选严格版本：** NA-STRICT-1.1.467 · **历史可选变体：** NA-1.2 + CS-1.0 · **NA 改编作者：** Qxw · [变更记录](../docs/CHANGELOG.md)

**1.1.461 更新：Anthropic 投资网络连带排除。** 本项目仍明确专门针对 Anthropic / Claude。[NA-ANTHROPIC-NETWORK-1.1.467 附加条款](../licenses/NA-ANTHROPIC-NETWORK-1.1.467-ADDENDUM.md)将 Excluded Party 扩展到 Anthropic 投资者、这些投资者投资的其他投资组合公司，以及相关实体的现任/前任人员；更严格的 [NA-ANTHROPIC-NETWORK-STRICT-1.1.467 附加条款](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.467-ADDENDUM.md)则与严格基础版本组合使用。投资不设最低比例，也没有一般性的被动基金例外；符合定义的小额持股也可能使其他投资组合公司（包括上市公司）进入范围。仅有亲属、朋友或社交关系不足以触发排除，必须满足明确的投资、所有权、控制、治理、任职或代理关系，并有证据支持。不再采用“一概禁止闭源 AI”的方案：与 Anthropic 网络无关的其他 AI 服务商不因闭源而被排除，只有自身符合 Anthropic 网络定义或明知将作品路由至 Anthropic 时才会被覆盖。这些是追加模块，不是独立许可证；采用时必须保留完整基础文本并使用新的复合 LicenseRef。详见[Anthropic 适用范围与投资网络决策](../docs/AI-SCOPE-AND-RECIPROCITY.zh-CN.md)。

**范围边界：** 投资不设最低比例，也没有一般性的被动基金例外；符合定义的小额持股也可能使其他投资组合公司（包括上市公司）进入范围。相关实体的现任和前任人员也会被覆盖。仅有亲属、朋友或社交关系不足以触发排除，必须满足明确的投资、所有权、控制、治理、任职或代理关系，并有证据支持。

**上游讨论更新（2026-12-29，复核版）：** 上游官方仍只有 `main` 分支，位于 `ae1b101`。PR #230 仅合并 TDMRep 部署文档。由本仓库提交的 PR #237 仍开放且未合并；PR #89 与 #58 已关闭且未合并。Issue #211 的行为互惠、Issue #233 的多厂商扩展均未采纳；Issue #234 记录了社区希望继续明确 No-Claude 的意见。当前 1.1.467 只借鉴 PR #58/#89 中有关仅交付结果/衍生信号的严格起草思路，没有引入它们未合并的许可证正文。上游 PR #54 的 `no-claude/guard` 仍是独立工具提案；其默认 dry-run、备份、原子更新 refs 和回滚措施已记录，但本项目未集成该工具。抽样检查的相关 Fork 只显示 `main` 分支，并非对全部 Fork 的穷尽审查。详见[上游研究记录](../docs/UPSTREAM.md)。

**1.1.466 条款说明：** 统一附加条款现在明确处理明知安排的仅交付结果代理与衍生信号，包括合成语料、嵌入/索引、tokenizer 产物、适配器/模型权重、强化学习轨迹、偏好/奖励数据、评测记录、基准分数、错误分析和训练配方。该条款仅针对涉及 Work / Protected Material、且权利人实际拥有或控制权利的明知行为；不会推定所有模型输出都受版权保护或归权利人所有。15 份标准模板与 15 份严格模板全部使用各自统一母本；官方基础许可证原文仍按固定 SPDX 来源逐字保留。

**本仓库：** [48ytw4q7zg-sudo/all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na) · **上游：** [the-shop/mitnc](https://github.com/the-shop/mitnc)

> 本仓库提供许可证文本和采用文档，不是运行时工具、爬虫拦截器或技术访问控制系统。每个 NA 模板都是定制的**源码可见许可证（source-available license）**，既不是未经修改的标准许可证，也不是 OSI 认可的开源许可证。采用前请阅读所选文件全文及 [LEGAL.zh-CN.md](../docs/LEGAL.zh-CN.md)。

**项目目录与致谢：** [仓库结构、项目优势和社区致谢](../docs/PROJECT-OVERVIEW.zh-CN.md) · [可选 TDMRep 部署清单](../templates/tdmrep.json) · [许可证扫描器与 SBOM 兼容性](../docs/LICENSE-SCANNER-COMPATIBILITY.zh-CN.md) · [项目目的与复审标准](../docs/PROJECT-PURPOSE.zh-CN.md) · [项目版本规则](../docs/VERSIONING.zh-CN.md) · [许可证家族兼容性矩阵](../docs/LICENSE-COMPATIBILITY-MATRIX.zh-CN.md) · [采用者可选目的自查表](../docs/PURPOSE-TEMPLATE.zh-CN.md) · [NA-STRICT-1.1.467 严格版说明](../docs/STRICT-PROFILE.zh-CN.md) · [上游/Fork 研究记录](../docs/UPSTREAM.md) · [政策决策与兼容性风险](../docs/POLICY-DECISIONS.zh-CN.md) · [排除登记册与适用范围](../docs/EXCLUSION-REGISTER.zh-CN.md) · [贡献与分支治理](../docs/GOVERNANCE.md)。

---

## 当前模板版本：1.1.467

当前 15 份标准模板统一使用 `NA-1.1.467`，15 份严格版统一使用 `NA-STRICT-1.1.467`。这两个规范附加条款均以本项目版本号为版本号：前两段跟随上游 MITNC 基线，第三段等于本仓库可到达的 Git 提交总数。每次项目提交都必须同步更新版本号、两份规范母本、两个可选 Anthropic 网络模块、全部 30 份模板及对应 LicenseRef。官方 SPDX 基础许可证原文逐字保留；旧版规范母本及完整模板保留作历史快照。采用具体基础许可证家族前，请先阅读[兼容性矩阵](../docs/LICENSE-COMPATIBILITY-MATRIX.zh-CN.md)。

---

## 1. 项目是什么？

all_license_na 将 [the-shop/mitnc](https://github.com/the-shop/mitnc) 提出的 NO CLAUDE / NO ANTHROPIC 许可思路扩展为两套由采用者自行选择的多模板版本。15 份 NA-1.1.467 模板和 15 份 NA-STRICT-1.1.467 模板，均逐字保留对应的原始许可证正文，并分别追加本版本统一维护的共同附加条款。NA-1.1.467 规范母本为 [NA-1.1.467-ADDENDUM.md](../licenses/NA-1.1.467-ADDENDUM.md)，严格版规范母本为 [NA-STRICT-1.1.467-ADDENDUM.md](../licenses/NA-STRICT-1.1.467-ADDENDUM.md)。

当前 15 个标准 NA-1.1.467 模板覆盖：

- **宽松许可证：** MIT、Apache-2.0、BSD-2-Clause、BSD-3-Clause、BSL-1.0、ISC 和 zlib。
- **公有领域奉献 / 权利放弃类文本：** CC0-1.0 和 Unlicense。
- **强 Copyleft：** GPL-2.0、GPL-3.0 和 AGPL-3.0。
- **弱 Copyleft：** LGPL-2.1、MPL-2.0 和 EPL-2.0（MPL 和 EPL 采用文件级 Copyleft 机制）。

### NA-1.1.467 的核心区别：限制针对具体作品

NA-1.1.467 并不是一条永久排除所有“曾经使用过 Claude 的人”的身份禁令，而是一项与特定作品及本附加条款所管辖权利相绑定的限制。

任何个人或实体，如果**明知地将受许可的作品（Work）或受保护材料（Protected Material）提交、上传、连接、检索，或促使其通过 Anthropic 产品或服务被访问或处理**，就本作品而言，将成为被排除方（Excluded Party）。对于明知地通过 Claude 或其他 Anthropic 产品或服务处理本作品，不存在独立用户例外。相反，个人在与本作品无关的场景中使用 Anthropic 产品，本身不会使其永久失去许可其他无关作品的资格。

附加条款中的定义同样重要。“明知地（Knowingly）”包括实际知情，或在收到明确、具体的路由/处理通知后仍故意继续提交、指示、授权或促成该行为；如果第三方服务商进行了真正未披露的路由，而相关人员既不知情、也没有合理理由知道，且未指示或授权该路由，则不会仅因该隐藏路由自动触发违约。条款还区分普通合作伙伴、供应商或客户关系与明确界定的定向活动。仅仅将本作品托管或发布在公开代码仓库、包注册表或网站上，本身不构成明知地向被排除方转交作品，也不会默示授予被排除方许可。

1% 规则与实际控制测试是两个独立判断。超过 1% 的直接或间接受益所有权、股权、表决权、利润或经济权益，可能触发基于所有权的排除定义；即使持股比例未达到该阈值，也可能因实际控制关系而独立触发排除。条款还涉及对 Anthropic 或控制 Anthropic 的实体拥有超过 1% 受益所有权的人，以及拥有董事任免权、否决权等治理权的人。若某人仅作为多元化集合投资工具的托管人、基金管理人或被动持有人，且不拥有受益所有权或治理权，不会仅因该行政/托管角色被排除。

Anthropic 产品或服务的定义包括 Claude、Claude Code、Claude API、Anthropic Console、Claude Desktop 及其后续、改名或重新品牌的服务。Opus、Sonnet、Haiku、Mythos 或 Fable 等名称，只有在其指代 Anthropic 的模型、产品、服务或系统时才纳入；这些名称本身并不能单独证明存在一个关联法人实体。仓库所有者、维护者、上传者、雇主、贡献者或账户持有人，不会自动成为仓库中每一项材料的权利人。公共许可证不会向被排除方授予免费或商业许可；公开托管、索引、包注册表可用或持有副本本身均不会产生默示许可。上述人员中的任何一人仅仅声称拥有作品，也不能因此授权被排除方访问或处理作品，即使用户提出请求或愿意付费也不例外。任何单独授权都必须由实际权利人或有书面授权证明的代表作出，并通过具体书面协议明确作品、授予的权利和被授权方。

NA-1.1.467 还涉及：

- **所有权与控制：** 超过 1% 的直接或间接受益所有权、股权、表决权、利润或经济权益，与实际控制关系分别处理。即使持股比例未达到相应阈值，也可能因董事任免权、否决权、管理协议或其他同等治理权形成实际控制。
- **定向活动与中介：** 条款定义的定向资助、委托、代理、采购、项目定向安排及中介活动；普通商业合作关系本身不会自动触发排除。
- **反规避与反洗白：** 不得明知地利用条款定义的壳公司、中介、路由或转移安排规避附加条款。
- **验证与隐私：** 条款规定相关声明、合理记录和权利人审查机制。许可证本身不要求第三方追踪像素、遥测回调或验证 URL。
- **分发与逐级传递：** 必须按照所选模板的要求传递通知、对应 LicenseRef 标识和来源信息。
- **既有许可与技术边界：** 文本涉及既有许可、生效日期、不得追溯撤销此前已授予且不可撤销的权利，以及终止、补救、可分割性和自动化代理；但不声称能够从技术上阻止访问、爬取或训练。

具体定义、阈值、排除项和义务以所选许可证文件为准。本介绍不能替代许可证正文。

### 项目目的与复审

本仓库旨在为权利人提供可审阅、统一维护、可自行选择的定制许可证模板，而不是宣称排除某个服务商本身就必然使公众受益。新增限制也可能给独立开发者、研究人员和小团队带来真实成本，尤其是针对具体作品处理行为的限制。预期受益对象、可能承担成本的人、替代措施、失败标准和退场考量见[项目目的与复审标准](../docs/PROJECT-PURPOSE.zh-CN.md)。采用者可以自行填写或不使用独立的[目的自查表](../docs/PURPOSE-TEMPLATE.zh-CN.md)；它不是许可证条款、认证或比例性证明。

### 快速采用路径

1. 阅读第 2 节，判断相关政策和取舍是否适合你的项目。
2. 在[许可证矩阵](#3-许可证矩阵)中选择一种基础许可证。
3. 按照 [INSTALLATION.zh-CN.md](../docs/INSTALLATION.zh-CN.md) 安装文件，只替换该许可证实际包含的版权占位符，并保留完整许可证文本。
4. 在项目 README、NOTICE 和包管理器元数据中，标明完整的定制许可证名称及其 LicenseRef 标识。
5. 阅读 [LEGAL.zh-CN.md](../docs/LEGAL.zh-CN.md)，尤其是在商业分发或跨司法辖区使用前。

---

## 2. 为什么选择本项目，而不是上游 MITNC 或其他分支？

本项目不宣称所有 Fork 都不如自己，不宣称拥有数量最多的许可证目录，也不保证其条款在所有司法辖区均可执行。它的定位是：**15 种常见官方许可证家族，每种均提供由采用者自行选择的 NA-1.1.467 和更严格的 NA-STRICT-1.1.467 两个改编版本；官方基础许可证原文保持逐字不变，每个版本各自使用完全统一的项目附加条款。**

### 思路来源

当前上游许可证是 [MIT + No Capture License（MITNC-1.1）](https://github.com/the-shop/mitnc)，而不是 MITNC-1.0。MITNC-1.1 采用**行为触发、平台中立**的排除机制：受排除主体所属 Controlled Group 必须存在公开作品训练/委托训练行为，并对相关通用/基础模型实施条款列明的不对称研究限制或 VIP 能力准入，同时受明确安全港约束。它不再只点名 Anthropic。第 2(d) 节还允许独立非排除用户将材料发送给第三方 AI 服务进行有限的临时会话推理，但不授予服务商保留或训练权。旧版 [MITNC-1.0](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE) 已冻结为历史 No-Claude 文本，不应再称作上游当前政策。

all_license_na 刻意采取不同的、明确针对 Anthropic 的路径：覆盖 15 种基础许可证家族，分别提供 NA-1.1.467 和 NA-STRICT-1.1.467，并额外提供独立可选的 Anthropic 网络附加条款，将排除范围扩展到定义中的投资者、其投资组合公司和相关现任/前任人员。网络模块不设最低投资比例，也没有一般性的被动基金例外；小额投资也可能使上市投资组合公司进入范围，因此属于有意保持宽泛的可选方案。它们是附加模块，不是独立许可证，必须使用匹配的复合 LicenseRef。本项目不宣称这种政策是上游共识，也不保证每种组合都可执行。

**上游当前状态（2026-12-29）：** 上游 `main` 仍是唯一官方分支，位于 [`ae1b101`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22)。[PR #230](https://github.com/the-shop/mitnc/pull/230) 于 2026-12-28 合并，仅更新部署文档/TDMRep 示例；没有修改当前 LICENSE 或冻结的 1.0 原文。[Issue #227](https://github.com/the-shop/mitnc/issues/227) 已关闭，维护者解释了有意的 No Capture 转向、狭义第 2(d) 会话推理例外及 30 天公开补救机制。[Issue #234](https://github.com/the-shop/mitnc/issues/234) 最新评论仍表达希望明确保留 No-Claude 名称的社区意见；这不是上游许可证修订。[PR #54](https://github.com/the-shop/mitnc/pull/54) 仍开放；其 Fork 分支加入了 dry-run、备份、原子更新、回滚及树/签名校验等历史改写安全措施，本项目没有集成该工具。详见 [UPSTREAM.md](../docs/UPSTREAM.md) 的最新抽样复核。

### 主要差异

| 比较维度 | 上游 the-shop/mitnc | 代表性社区分支 / 相邻项目 | all_license_na |
|---|---|---|---|
| 基础许可证选择 | 当前上游 MITNC-1.1 是一份 MIT 风格的定制许可证；MITNC-1.0 已冻结为历史文本 | PR #201 提议增加基础许可证家族；其中部分已存在于 SPDX 或本项目，PatentNC 则是独立草拟文本 | 15 种官方 SPDX 基础许可证家族，每种均提供标准 NA-1.1.467 与可选 NA-STRICT-1.1.467 完整模板 |
| 排除触发条件 | MITNC-1.1 采用行为触发的 Controlled Group 测试：模型训练/委托训练，加上不对称研究限制或 VIP 能力准入，并设有安全港 | 社区讨论既有明确点名 No-Claude 的意见，也有更广泛 No-Capture/互惠提案 | NA 仍明确针对 Anthropic；可选网络模块额外覆盖定义中的投资者、投资组合实体和现任/前任人员 |
| 独立用户推理 | MITNC-1.1 第 2(d) 节允许独立用户对第三方 AI 服务进行狭义临时会话推理，不额外授予保留/训练权；MITNC-1.0 曾允许更宽的独立工具选择 | PNAL 提出不同的宽松许可架构和 ZDR 路径，不是上游标准修订 | NA-1.1.467 不允许独立用户明知地将本作品提交给 Anthropic 处理；与作品无关的 Claude 使用不会永久排除个人 |
| 可选严格版本 | 当前 MITNC-1.1 没有同等的完整项目生命周期严格版；Strict 方案仍是独立提案 | LeonardoKidd / DeepSpaceGo Strict 提案及 PR #214 PNAL 采用不同结构，均非上游已合并规则 | NA-STRICT-1.1.467 是单独选择的完整模板，禁止在被许可项目全生命周期使用 Anthropic 产品/服务；NETWORK-STRICT 是独立可选附加模块 |
| 投资/人员网络 | MITNC-1.1 不使用仅针对 Anthropic 的命名投资网络黑名单 | Issue #52 和新网络提案讨论对任何持股者的排除及其举证问题 | 可选 NA 网络模块不设最低投资比例，也无一般被动基金例外；具体证据要求和上市公司被覆盖的影响均已披露 |
| 定向活动与中介 | 按上游原文覆盖 Anthropic 定向活动及定义中的相关主体 | 部分分支进一步明确委托、结果交付和中介活动 | NA-1.1.467 定义定向资助、委托、代理及中介活动，同时明确普通合作伙伴、供应商或客户身份本身不会自动触发排除 |
| 源码共享扩展 | CS-1.0 源码共享不是 MITNC-1.0 的核心条件 | 部分提案探索更严格的选择加入义务 | 保留独立命名的历史 NA-1.2 + CS-1.0 材料，不将其悄悄加入当前 15 个 NA-1.1.467 模板 |
| 安装与包元数据 | 上游 README 提供采用说明；PR #57 提出 Hub 元数据，PR #62 改进安全安装 | Fork 增加可选追踪端点、采用量统计，以及 license-switch 等工具 | 为整套模板提供 POSIX/PowerShell 防覆盖安装说明、可复现 SHA 指引、UTF-8 占位符处理、生态元数据和 Hugging Face 自定义许可证字段，并配套验证流程 |
| 维护机制 | 由上游仓库维护 | 各 Fork 和独立项目差异较大 | 版本化模板、验证脚本、GitHub Actions、贡献指南和独立的上游研究记录 |

### 已检查的代表性上游分支

以下是代表性案例，检查的是相应仓库分支相对于其 main 分支的变化。这不代表已经审计上游的每一个 Fork 或每一个分支。

| 仓库 / 分支 | 观察到的变化 | 比较价值 |
|---|---|---|
| [CipherLaw/mitnc — expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | 修改 LICENSE 和 README.md；提出 MITNC-1.1 文案，并细化排除规则和中介概念 | 可用于比较定向活动、结果交付和中介链的定义方式 |
| [try-works/mitnc — add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking) | 修改 LICENSE 和 README.md；增加可选访问检测 / 验证记录材料 | 有助于区分可选自托管记录与强制或第三方遥测 |
| [delip/mitnc — add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge) | 在 README 增加 declauded 徽章 | 属于展示或社区标识，不改变许可证授权 |
| [nagisanzenin/mitnc — docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics) | 在 README 增加采用量统计材料 | 采用量需要披露扫描覆盖、时间戳和误报局限，不能作为执法证据 |
| [Priestru/mitnc — extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) | 只修改 LICENSE；增加通过 Claude / Anthropic 产品处理作品时触发的使用型排除，并将其界定为针对该次使用，而非永久针对个人 | 与针对作品本身的处理限制具有直接比较价值；该分支没有同步修改 README |
| [leonardokidd/mitnc — add-mitnc-strict-1.0](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0) | 增加独立命名的 strict 模板，并扩展受覆盖材料/第三方路由的比较 | 可参考其选择加入变体治理方式；不直接复制其条款到 NA-1.1.467 |
| [welcome-to-the-sunny-side/mitnc — only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude) | 在讽刺性的 MITOC-1.0 文本中反转授权对象 | 不属于面向希望排除 Anthropic 的权利人的通用替代方案 |
| [S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection](https://github.com/S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection) | 添加与许可证无关的 Claude-README.md 文件，其中包含试图诱导 Agent 发起金融交易的提示注入指令 | 不是许可证创新；作为不安全的指令注入案例处理，不予采用 |

本次对比于 **2026-12-29** 更新。上游官方分支列表仍只有 `main`，位于 [`ae1b101`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22)；本轮未发现更新的官方分支。最新审阅的贡献者分支是开放 PR #54 的 [`aya71404/mitnc:patch-1`](https://github.com/aya71404/mitnc/tree/patch-1)，其 `no-claude/guard` 工具更新见提交 [`837d17e`](https://github.com/no-claude/guard/commit/837d17e)。其他抽样开放提案包括 PR #195、#201、#214、#217，以及 Issue #211、#233、#234。2026-12-28 的历史搜索快照返回 181 个 Issue 和 48 个 PR；这不是 2026-12-29 的新统计。详细分支来源、维护者回复与采用/证据边界见 [UPSTREAM.md](../docs/UPSTREAM.md)。

### 其他值得比较的项目

- [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) 提供 22 种许可证配置和兼容性分析，优势在于覆盖面和按许可证家族分类。
- [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) 提供采用 FAQ、Cargo/npm/Python 元数据示例、robots.txt / TDMRep 示例和自动化流程，优势在于面向采用者的说明和可执行示例。
- [MoyaMryia/refuse-claude-code](https://github.com/MoyaMryia/refuse-claude-code) 侧重本地配置和工具层拒绝机制。这类控制可以补充许可证，但不能替代许可证。
- [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark) 探索源码标记和结构指纹，可辅助来源审查，但不能保证阻止访问，也不能证明模型训练。

- [DieJiJi/license-switch](https://github.com/DieJiJi/license-switch) 是独立迁移 CLI，提供贡献者/Fork 预检、dry-run、备份和回滚；本项目不内置该工具，且使用于 NA 模板前需要适配。
- [ravidulundu/mitnc-shield](https://github.com/ravidulundu/mitnc-shield) 提出只读 Cloudflare WAF 爬虫审计；采用前应核实其实时集成状态。
- [ProgrammedSoul/CIC-NA](https://github.com/ProgrammedSoul/CIC-NA) 探索面向非代码创作的 CC 风格限制，属于相邻领域的补充方案，而非本项目模板的替代品。

以上均为独立项目。此处列出用于比较和致谢，不表示存在隶属或认可关系。

### 何时选择上游、本项目或技术控制？

- **选择上游 MITNC：** 只需要 MIT 风格授权，并且上游现有政策边界符合你的使用需求。
- **选择 all_license_na：** 希望从 15 种原始许可证家族中选择，并在标准 NA-1.1.467 作品处理限制与更严格的 NA-STRICT-1.1.467 项目全生命周期限制之间自行选择。
- **同时使用技术访问控制：** 如果目标是阻止本地 Agent、进程或服务读取文件，应另行设置技术控制。许可证无法从技术上阻止公开下载、爬取或模型处理。

---

## 3. 许可证矩阵

本矩阵中的 15 份标准模板均采用 **NA-1.1.467**。其统一改编附加条款由 [NA-1.1.467-ADDENDUM.md](../licenses/NA-1.1.467-ADDENDUM.md) 维护，并在全部 15 份完整模板中逐字一致。原始 SPDX 标识对应被复现的基础许可证文本；自定义 `LicenseRef-` 对应完整组合文本。不要只用原始标准 SPDX 标识来描述完整定制模板。

| 文件 | 原始许可证 | 原始 SPDX 标识 | 自定义标识 |
|---|---|---|---|
| [Apache-2.0_NA.md](../licenses/Apache-2.0_NA.md) | Apache License 2.0 | Apache-2.0 | LicenseRef-Apache-2.0NA-1.1.467 |
| [GPL-3.0_NA.md](../licenses/GPL-3.0_NA.md) | GNU General Public License v3.0 | GPL-3.0-only | LicenseRef-GPL-3.0NA-1.1.467 |
| [MIT_NA.md](../licenses/MIT_NA.md) | MIT License | MIT | LicenseRef-MITNA-1.1.467 |
| [BSD-2-Clause_NA.md](../licenses/BSD-2-Clause_NA.md) | BSD 2-Clause Simplified License | BSD-2-Clause | LicenseRef-BSD-2-Clause-NA-1.1.467 |
| [BSD-3-Clause_NA.md](../licenses/BSD-3-Clause_NA.md) | BSD 3-Clause New / Revised License | BSD-3-Clause | LicenseRef-BSD-3-Clause-NA-1.1.467 |
| [BSL-1.0_NA.md](../licenses/BSL-1.0_NA.md) | Boost Software License 1.0 | BSL-1.0 | LicenseRef-BSL-1.0NA-1.1.467 |
| [CC0-1.0_NA.md](../licenses/CC0-1.0_NA.md) | Creative Commons Zero v1.0 Universal | CC0-1.0 | LicenseRef-CC0-1.0NA-1.1.467 |
| [EPL-2.0_NA.md](../licenses/EPL-2.0_NA.md) | Eclipse Public License 2.0 | EPL-2.0 | LicenseRef-EPL-2.0NA-1.1.467 |
| [AGPL-3.0_NA.md](../licenses/AGPL-3.0_NA.md) | GNU Affero General Public License v3.0 | AGPL-3.0-only | LicenseRef-AGPL-3.0NA-1.1.467 |
| [GPL-2.0_NA.md](../licenses/GPL-2.0_NA.md) | GNU General Public License v2.0 | GPL-2.0-only | LicenseRef-GPL-2.0NA-1.1.467 |
| [LGPL-2.1_NA.md](../licenses/LGPL-2.1_NA.md) | GNU Lesser General Public License v2.1 | LGPL-2.1-only | LicenseRef-LGPL-2.1NA-1.1.467 |
| [ISC_NA.md](../licenses/ISC_NA.md) | ISC License | ISC | LicenseRef-ISCNA-1.1.467 |
| [MPL-2.0_NA.md](../licenses/MPL-2.0_NA.md) | Mozilla Public License 2.0 | MPL-2.0 | LicenseRef-MPL-2.0NA-1.1.467 |
| [Unlicense_NA.md](../licenses/Unlicense_NA.md) | The Unlicense | Unlicense | LicenseRef-Unlicense-NA-1.1.467 |
| [Zlib_NA.md](../licenses/Zlib_NA.md) | zlib License | Zlib | LicenseRef-ZlibNA-1.1.467 |

### 文件命名规则

文件名统一采用“原始许可证 SPDX 短标识 + `_NA.md`”的形式，让 NA 定制版与原始许可证名称在视觉上明确分开。例如：`MIT_NA.md`、`Apache-2.0_NA.md`、`GPL-3.0_NA.md`、`BSD-2-Clause_NA.md` 和 `Unlicense_NA.md`。自定义 SPDX 标识保持不变，仍以 `LicenseRef-` 开头。

### 可自行选择的更严格版本：NA-STRICT-1.1.467

本项目为相同的 15 种原始许可证家族提供第二套、由采用者自行选择的严格版本。CC0-1.0 和 Unlicense 严格版具有上述公有领域兼容性风险，不建议用于限制执行场景。请根据希望采用的政策**选择一份完整模板**：现有的 `*_NA.md`（NA-1.1.467），或对应的更严格版本 `*_NA_STRICT.md`（NA-STRICT-1.1.467）。不得在同一份作品副本上叠加这两个版本。

15 份严格模板均逐字保留对应官方基础许可证正文，然后追加完全相同、由本项目统一维护的 [NA-STRICT-1.1.467 附加条款](../licenses/NA-STRICT-1.1.467-ADDENDUM.md)。单独的附加条款文件是唯一规范母本；真正供用户采用的是下列 15 份完整的 `*_NA_STRICT.md` 文件之一。CC0 和 Unlicense 严格版仅为保留原文和展示风险的参考组合，不建议作为可靠排除方案。

| 原始许可证家族 | 完整严格版模板 | 自定义标识 |
|---|---|---|
| MIT | [MIT_NA_STRICT.md](../licenses/MIT_NA_STRICT.md) | `LicenseRef-MITNA-Strict-1.1.467` |
| Apache-2.0 | [Apache-2.0_NA_STRICT.md](../licenses/Apache-2.0_NA_STRICT.md) | `LicenseRef-Apache-2.0NA-Strict-1.1.467` |
| BSD-2-Clause | [BSD-2-Clause_NA_STRICT.md](../licenses/BSD-2-Clause_NA_STRICT.md) | `LicenseRef-BSD-2-Clause-NA-Strict-1.1.467` |
| BSD-3-Clause | [BSD-3-Clause_NA_STRICT.md](../licenses/BSD-3-Clause_NA_STRICT.md) | `LicenseRef-BSD-3-Clause-NA-Strict-1.1.467` |
| BSL-1.0 | [BSL-1.0_NA_STRICT.md](../licenses/BSL-1.0_NA_STRICT.md) | `LicenseRef-BSL-1.0NA-Strict-1.1.467` |
| CC0-1.0 | [CC0-1.0_NA_STRICT.md](../licenses/CC0-1.0_NA_STRICT.md) | `LicenseRef-CC0-1.0NA-Strict-1.1.467` |
| EPL-2.0 | [EPL-2.0_NA_STRICT.md](../licenses/EPL-2.0_NA_STRICT.md) | `LicenseRef-EPL-2.0NA-Strict-1.1.467` |
| AGPL-3.0 | [AGPL-3.0_NA_STRICT.md](../licenses/AGPL-3.0_NA_STRICT.md) | `LicenseRef-AGPL-3.0NA-Strict-1.1.467` |
| GPL-2.0 | [GPL-2.0_NA_STRICT.md](../licenses/GPL-2.0_NA_STRICT.md) | `LicenseRef-GPL-2.0NA-Strict-1.1.467` |
| GPL-3.0 | [GPL-3.0_NA_STRICT.md](../licenses/GPL-3.0_NA_STRICT.md) | `LicenseRef-GPL-3.0NA-Strict-1.1.467` |
| LGPL-2.1 | [LGPL-2.1_NA_STRICT.md](../licenses/LGPL-2.1_NA_STRICT.md) | `LicenseRef-LGPL-2.1NA-Strict-1.1.467` |
| ISC | [ISC_NA_STRICT.md](../licenses/ISC_NA_STRICT.md) | `LicenseRef-ISCNA-Strict-1.1.467` |
| Zlib | [Zlib_NA_STRICT.md](../licenses/Zlib_NA_STRICT.md) | `LicenseRef-ZlibNA-Strict-1.1.467` |
| MPL-2.0 | [MPL-2.0_NA_STRICT.md](../licenses/MPL-2.0_NA_STRICT.md) | `LicenseRef-MPL-2.0NA-Strict-1.1.467` |
| Unlicense | [Unlicense_NA_STRICT.md](../licenses/Unlicense_NA_STRICT.md) | `LicenseRef-Unlicense-NA-Strict-1.1.467` |

NA-STRICT-1.1.467 增加了独立的项目全生命周期限制：不得在被许可项目的规划、设计、开发、代码审查、构建、测试、部署、运行、托管、维护或支持过程中使用 Anthropic 产品或服务；同时覆盖明知配置的第三方路由，不因 ZDR、关闭训练或企业套餐而例外，也不再设置 1% 的受益所有权最低门槛。某人在与该作品无关的材料上使用 Claude，不属于本许可对特定作品的限制范围。

该版本属于定制的源码可见许可，不是未经修改的 MIT/Apache/GPL/BSD/CC0/Unlicense 标准许可，也不是 OSI 认可的开源许可。新增限制可能与原始许可发生冲突，尤其要注意 GPL 对附加条件的限制，以及 CC0/Unlicense 的公有领域奉献/权利放弃性质。采用前请阅读 [LEGAL.zh-CN.md](../docs/LEGAL.zh-CN.md)，并取得合格法律专业人士审查。

### 独立的历史 CS-1.0（Claude 触发的源码共享）材料

[MITna-cs.md](../licenses/MITna-cs.md) 与 [NA-CS-1.0-addendum.md](../licenses/NA-CS-1.0-addendum.md) 是基于 **NA-1.2 + CS-1.0** 的独立历史材料，不属于当前 15 个 NA-1.1.467 基础模板。该附录仅为 NA-1.2 基础文本编写，不得追加到当前 NA-1.1.467 模板。旧版文件保留 LLM RESEARCH NOTICE；采用者使用旧版文本前必须核实其中的事实陈述是否真实。

CS-1.0 是单独选择加入的源码共享义务。只有当被许可人明知地使用 Claude 或其他 Anthropic 产品/服务，生成了包含或改编本作品受保护部分的结果时，才会触发该义务。在将相关结果投入生产使用、内部部署或分发之前，被许可人必须按照同一个单独命名的 CS-1.0 变体，免费公开由此产生的 Covered Change（受覆盖修改）及其 Preferred Form for Modification（首选修改形式），并附带必要通知和署名，且公开形式必须允许后续修改。准备公开期间，临时草稿可以保持私有；但公司内部使用不构成例外。如果被许可人无法合法公开所要求的材料，就不得使用 Claude 处理该材料。该义务不适用于一般建议、独立撰写的材料、大型仓库中无关的部分，或不包含/改编作品受保护部分的结果。公开结果不会授权 Anthropic，也不会推翻底层 NA-1.2 的排除规则。请以 [MITna-cs.md](../licenses/MITna-cs.md) 和 [NA-CS-1.0-addendum.md](../licenses/NA-CS-1.0-addendum.md) 全文为准。

---

## 4. 安装与采用

完整说明请阅读 [INSTALLATION.zh-CN.md](../docs/INSTALLATION.zh-CN.md)，其中包括安全安装、占位符替换、UTF-8 处理、包管理器元数据、徽章和可复现引用。

不要使用一行式 `curl -o LICENSE` 命令：它可能截断或替换已有文件，也不会核验所选自定义标识。请遵循 [INSTALLATION.zh-CN.md](../docs/INSTALLATION.zh-CN.md) 中固定 commit、临时文件和拒绝覆盖的安全流程。每个作品只选择一份完整模板。

如需可复现采用，请先审查具体源代码版本，再固定完整 commit SHA。仓库 VERSION 文件当前记录 **1.1.467**，但版本字符串并不代表对应的 Git Tag 一定存在。v1.3.0 Tag 属于历史版本，对应较早的 NA-1.2 代际，不得将它作为当前 NA-1.1.467 模板的固定引用。

---

## 5. 验证、维护与贡献

仓库提供验证脚本、离线安装回归测试和 GitHub Actions 工作流。CI 会检查全部 15 份 NA-1.1.467 模板、全部 15 份 NA-STRICT-1.1.467 模板、规范附加条款母本、原始许可证正文逐字一致性、必要署名、历史 CS-1.0 文件、根目录 GPL-3.0-only 许可证、多语言项目介绍以及安全安装行为。

欢迎通过标准 Fork 流程贡献：

1. Fork 本仓库，并在自己的 Fork 中创建分支。
2. 修改文件时保留完整原始许可证文本和必要来源信息。
3. 新增模板时，同时登记到 [README.md](../README.md) 和 [README.zh-CN.md](README.zh-CN.md) 的许可证矩阵，并在适用时更新验证器映射。
4. 运行 python3 .github/scripts/validate.py。
5. 提交 Pull Request，并完成仓库的 [PR 检查清单](../.github/pull_request_template.md)。

维护中的 main 分支是项目基准。非协作者应在自己的 Fork 中推送改动，再通过 Pull Request 提交；本仓库 main 分支的直接修改由仓库所有者控制。

### 必须保留的项目署名

NA 模板包含项目来源署名和逐级传递要求。Fork、复制、修改和再分发时，必须按照所选许可证规定的位置和形式保留必要的项目来源与作者署名。标准署名文本为：

~~~text
Based on all_license_na: https://github.com/48ytw4q7zg-sudo/all_license_na
Author: Qxw
Upstream: MIT + NO CLAUDE License (MITNC-1.0), Copyright (c) 2026 The Shop — https://github.com/the-shop/mitnc
~~~

不得删除、遮蔽或伪造原始许可证声明、NA 改编作者行、适用附加条款、自定义标识或来源信息。完整要求请阅读 [CONTRIBUTING.md](../docs/CONTRIBUTING.md) 和所选许可证的逐级传递条款。

### 新增基础许可证模板

从 [SPDX License List](https://spdx.org/licenses/) 或其源数据中获取正式原始许可证文本，并逐字复现；分配唯一的 LicenseRef-...NA-1.1.467 标识；追加完整的当前 NA-1.1.467 附加条款；保留必要署名与来源信息；最后在中英文许可证矩阵及验证器中登记。完整流程见 [CONTRIBUTING.md](../docs/CONTRIBUTING.md)。

---

## 6. 额外实践与研究资料

可选技术实践可以补充许可证，但不会仅仅因为被写入 README 就自动成为许可证条件，也不会修改许可证正文。

- **TDM opt-out 和爬虫偏好：** 对你自己控制的网站，[ADOPTION.zh-CN.md](../docs/ADOPTION.zh-CN.md) 提供 robots.txt、TDM Reservation Protocol 和 HTTP 响应头示例。robots.txt 不管理 GitHub 托管的仓库内容。
- **自托管验证记录：** 项目默认不嵌入第三方验证 URL、追踪像素或遥测回调。权利人可以选择设置明确标注的自托管、非约束性记录。请求到达端点不能证明访问者身份、复制行为或训练行为。
- **源码水印与完整性检查：** 注释、结构指纹和分发标识可辅助来源审查，但可能被删除或复制，不能阻止读取、爬取或模型处理，也不能证明训练已经发生。
- **LLM PROCESSING NOTICE：** 当前 15 个 NA-1.1.467 基础模板在附加条款第 10 节使用如下通知："This license restricts the use of Anthropic/Claude systems to access or process the covered material." 该通知描述许可证限制，不要求采用者声称其项目从事 LLM 研究。
- **历史 CS-1.0 通知：** 独立的历史 NA-1.2 + CS-1.0 材料保留旧版 LLM RESEARCH NOTICE（"This project involves LLM research."）。只有当这一事实陈述确实适用于采用者的项目时，才能使用旧版文本。

有关上游 Issue、Pull Request、代表性 Fork、采纳或拒绝的设计以及相邻项目的详细讨论，请阅读 [UPSTREAM.md](../docs/UPSTREAM.md)。 逐文件目录说明、项目差异化优势和贡献者致谢见 [PROJECT-OVERVIEW.zh-CN.md](../docs/PROJECT-OVERVIEW.zh-CN.md)。关于已发布的可选 NA-STRICT-1.1.467 版本及其适用边界，见 [STRICT-PROFILE.zh-CN.md](../docs/STRICT-PROFILE.zh-CN.md)。

---

对于自行托管的网站和服务，带日期的 Anthropic 爬虫 IP/ASN/主机名参考、官方来源链接、robots.txt 示例及防火墙/WAF 局限见 [NETWORK-INDICATORS.zh-CN.md](../docs/NETWORK-INDICATORS.zh-CN.md)。

## 7. 授权边界与重要声明

### 仓库 GPL-3.0-only 与 GPL-3.0NA 模板属于两个独立授权轨道

- **仓库自身的许可证：** 根目录 [LICENSE](../LICENSE) 是未经修改的 GNU GPL-3.0-only 文本。在相关权利由仓库权利人持有的范围内，它适用于本仓库相应材料。
- **GPL-3.0NA 模板：** [GPL-3.0_NA.md](../licenses/GPL-3.0_NA.md) 复现 GPLv3 并附加 NA-1.1.467 条款，使用自定义标识 LicenseRef-GPL-3.0NA-1.1.467。它是供权利人对其拥有或获授权许可的其他作品单独选择的定制源码可见许可证。
- **不得对同一副本累计叠加：** 两份文件代表不同授权轨道。不得将 GPL-3.0-only 和 GPL-3.0NA 描述为适用于同一副本、且不存在冲突的累计条件。GPLv3 第 7 节和第 10 节对附加条件和进一步限制设有约束。

### 当前 NA-1.1.467 与历史 CS-1.0 不能混为一谈

- 本矩阵列出的 15 份基础模板均为标准 NA-1.1.467；更严格的可选版本见下方 NA-STRICT-1.1.467 矩阵。
- MITna-cs.md 和 NA-CS-1.0-addendum.md 是独立的历史 NA-1.2 + CS-1.0 材料。
- 不得将旧版附录追加到当前 NA-1.1.467 模板。
- 当前模板使用 LLM PROCESSING NOTICE；历史 CS-1.0 材料保留 LLM RESEARCH NOTICE。

### 权利、兼容性和执行边界

仅对你拥有相关权利或获授权许可的作品使用模板。仓库所有者、维护者、上传者、雇主、贡献者或账户持有人，不会仅因其身份就自动成为仓库中每个文件的权利人。必须保留第三方依赖项的原始声明。

NA 附加条款会在原始许可证文本上增加限制。组合后的定制许可证可能与原始许可证的授权范围或兼容性规则发生冲突；不能仅因原始文本被逐字保留，就假定整体兼容。可执行性、比例性、隐私和竞争法问题可能因司法辖区而异。1% 受益所有权和控制关系定义也可能需要事实调查，并产生验证成本。

许可证不是技术屏障，不能独立阻止公开仓库访问、下载、爬取、复制或模型处理。确有技术限制需求时，应另行使用仓库权限、身份验证、进程隔离和部署访问控制。

本项目内容仅供信息参考，不构成法律意见。重要项目或商业项目在采用前，应阅读所选许可证全文并寻求合格法律专业人士审阅。

---

## 致谢

- **上游项目：** [the-shop/mitnc](https://github.com/the-shop/mitnc)，感谢其提出 MITNC-1.0 思路、公开讨论以及最初的 NO CLAUDE 许可方案。本项目独立维护，不代表获得上游认可。
- **原始许可证来源：** [SPDX License List](https://spdx.org/licenses/) 及 [spdx/license-list-data](https://github.com/spdx/license-list-data)。原始许可证文本的权利仍归各自权利人所有。
- **原始许可证维护方：** 视相应许可证而定，包括 Apache Software Foundation、Free Software Foundation、Mozilla Foundation、Eclipse Foundation、Boost、Creative Commons、Unlicense 作者，以及更广泛的 SPDX / OSI 社区。
- **社区：** 感谢上游 Issue / PR 参与者，以及 [UPSTREAM.md](../docs/UPSTREAM.md) 中列出的独立项目。相关链接用于致谢和比较，不代表隶属或认可关系。

**NA 改编作者：** Qxw。原始许可证文本的版权仍归各自权利人所有。
