# 项目总览、仓库目录与致谢

**项目：** [all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na)  
**NA 改编作者 / 维护者：** Qxw  
**上游思路来源：** [the-shop/mitnc](https://github.com/the-shop/mitnc)

本文说明重新分类后的仓库目录、项目的主要优势，以及本项目研究和借鉴过的上游/社区工作。历史 1.1.465 模板快照继续归档保留，不是当前版本。根目录保留主要入口文件 `LICENSE` 与 `README.md`；许可证模板、非许可证部署示例、多语言入口和配套文档分别归入 `licenses/`、`templates/`、`readmes/` 和 `docs/`。`templates/` 下的辅助资源不是许可证正文。本文仅为项目说明，不构成许可授权、法律意见或任何被引用项目的背书，也不表示所有被引用分支均已合并。

## 1. 仓库目录说明

```text
all_license_na/
├── LICENSE
├── README.md
├── .gitattributes
├── licenses/
│   ├── 15 份标准 *_NA.md 模板
│   ├── 15 份可选 *_NA_STRICT.md 模板
│   ├── NA-1.1.467-ADDENDUM.md
│   ├── NA-1.3-ADDENDUM.md（历史规范母本）
│   ├── NA-STRICT-1.1.467-ADDENDUM.md
│   ├── NA-STRICT-1.0-ADDENDUM.md（历史规范母本）
│   ├── NA-ANTHROPIC-NETWORK-1.1.467-ADDENDUM.md
│   ├── NA-ANTHROPIC-NETWORK-1.0-ADDENDUM.md（历史模块）
│   ├── NA-ANTHROPIC-NETWORK-STRICT-1.1.467-ADDENDUM.md
│   ├── NA-ANTHROPIC-NETWORK-STRICT-1.0-ADDENDUM.md（历史模块）
│   └── NA-1.2 + CS-1.0 历史文件
├── templates/
│   └── tdmrep.json（可选网站部署示例，不是许可证）
├── readmes/
│   ├── README.zh-CN.md 和其他八种完整翻译
│   ├── README.zh-TW.md（繁体中文导览摘要）
│   └── README.en.md（旧链接兼容入口）
├── docs/
│   ├── 安装、采用和法律指南
│   ├── 上游研究、政策决策和排除登记册
│   ├── 项目总览、项目目的和采用者自查表
│   ├── 网络指标、严格版说明和治理文档
│   ├── LICENSE-COMPATIBILITY-MATRIX.md / LICENSE-COMPATIBILITY-MATRIX.zh-CN.md
│   ├── AI 适用范围与互惠决策（英文/简体中文）
│   ├── CHANGELOG.md / VERSION
│   └── VERSIONING.md / VERSIONING.zh-CN.md
├── tests/
│   └── test_installation_examples.py
└── .github/
    ├── scripts/validate.py
    ├── workflows/validate.yml
    ├── ISSUE_TEMPLATE/
    ├── CODEOWNERS
    └── pull_request_template.md
```

十种完整语言版 README 分别为：`README.md`、`README.zh-CN.md`、`README.hi.md`、`README.es.md`、`README.ar.md`、`README.fr.md`、`README.bn.md`、`README.pt.md`、`README.id.md` 和 `README.ur.md`。另有 `README.zh-TW.md` 繁体中文导览摘要，链接至完整简体中文指南；`README.en.md` 是兼容入口，不额外计为一种完整译文。

## 2. 本项目希望提供的核心价值

- **覆盖 15 种基础许可证家族和两个明确区分的限制等级。** 当前提供 15 份 NA-1.1.467 模板和 15 份可选 NA-STRICT-1.1.467 模板。两套均覆盖宽松、强 Copyleft、弱 Copyleft，以及公有领域奉献/权利放弃类文本；采用者不必被迫从 MIT 风格授权开始。
- **官方原文不动，项目改编条款统一。** 每份模板均逐字保留对应原始/官方许可证正文；校验器固定对照 SPDX License List 的 `v3.29.0` 发布快照，而不是会变化的 main 分支。15 份 NA-1.1.467 文件共用完全相同的附加条款，其规范母本为 [NA-1.1.467-ADDENDUM.md](../licenses/NA-1.1.467-ADDENDUM.md)；15 份 NA-STRICT-1.1.467 文件共用第二份完全相同的附加条款，其规范母本为 [NA-STRICT-1.1.467-ADDENDUM.md](../licenses/NA-STRICT-1.1.467-ADDENDUM.md)。每份完整模板都有独立的自定义 `LicenseRef-` 标识。
- **Anthropic 投资网络扩展（项目维护版本 1.1.461 新增）。** 新增两个可选附加模块，将 Anthropic 专项排除扩展至 Anthropic 直接/间接投资者、这些投资者的其他投资组合公司，以及相关网络的现任/前任人员。标准模块追加至 NA-1.1.467；严格模块追加至 NA-STRICT-1.1.467。不会仅因其他 AI 厂商使用闭源权重就将其排除。两个模块各有唯一规范母本并配有双语决策文档；采用者必须使用新的复合 LicenseRef。
- **由采用者自行选择严格程度。** NA-1.1.467 限制明知地通过 Anthropic 产品处理受许可作品。NA-STRICT-1.1.467 进一步禁止在被许可项目的开发、构建、测试、部署、运行、维护和支持全周期使用 Anthropic 产品或服务。两者都针对特定作品/项目，不是对个人无关行为的终身身份禁令。
- **更明确的主体与路由边界。** NA-1.1.467 涉及定义中的 Anthropic 相关主体、所有权/控制关系、定向活动、中介、隐藏路由、权利人自我授权限制、禁止转交和反规避。最终应以所选模板中的完整定义和阈值为准。
- **授权轨道分离。** 历史 NA-1.2 + CS-1.0 材料继续单独命名，不会被静默拼进当前 15 个 NA-1.1.467 模板。
- **来源和采用配套。** 仓库提供安装说明、包元数据示例、归属/逐级传递要求、法律边界文档、验证脚本和 GitHub Actions。
- **可选 TDM 部署资源。** `templates/tdmrep.json` 提供自托管网站的机器可读 TDM 保留样例，并由验证器检查 JSON 结构；它不是许可证条款、访问控制或法律证明。
- **多语言项目入口。** 十种完整语言的项目介绍，另有繁体中文导览摘要，有助于采用者先理解规则，再决定选用哪份许可证。
- **明确的排除登记册。** 双语登记册区分外部可核查事实、权利人政策选择和未经核实的假设，并记录适用范围、证据局限、审查状态及没有自动日落的现状。
- **安装安全回归测试。** 离线测试覆盖本项目 POSIX 安装示例，包括固定 SHA、无效内容、目标文件竞态和拒绝覆盖。
- **开放贡献、受维护者控制的发布。** 任何人都可以 Fork、提交 Issue 和 PR；正式 main 由维护者审查并合并。贡献不以获得 main 直接写入权限为前提。
- **可审查的研究记录。** 上游讨论、抽样 Fork 分支、采纳和拒绝理由以及致谢均有单独记录，不把社区提案冒充上游正式规则。
- **法律限制与技术控制分层。** 严格版附加条款包含带日期、非穷尽的网络指标附表；双语网络指南说明如何核验和部署指标，避免把共享云 IP 当作身份确证，也不宣称许可证本身就是防火墙。

这些是项目设计和维护方面的优势，不代表每项限制都能在每个司法辖区获得执行。本项目不宣称自己拥有最多模板、处处兼容、可技术自执行，或在所有仓库中“绝对最严”。

## 3. 必须区分的许可证轨道

- **NA-1.1.467：** 从 15 份 `*_NA.md` 完整模板中选择一份，适用于标准的、针对作品本身的 Anthropic 处理限制。
- **NA-STRICT-1.1.467：** 从 15 份 `*_NA_STRICT.md` 完整模板中选择一份，适用于更严格的项目全生命周期禁用规则。统一附加条款的母本是 `NA-STRICT-1.1.467-ADDENDUM.md`，15 份严格版完全一致。
- **不得叠加：** 只选择一份完整组合模板。不要再单独追加一次规范母本，也不要在同一副本上叠加 NA-1.1.467 与 NA-STRICT-1.1.467。

1. **仓库本身的许可证：** 根目录 `LICENSE` 是标准 `GPL-3.0-only`。
2. **自定义模板：** `GPL-3.0_NA.md` 是单独的自定义源码可见文本，标识为 `LicenseRef-GPL-3.0NA-1.1.467`，不等同于根目录 LICENSE。
3. **当前模板系列：** 15 个 `*_NA.md` 文件采用 NA-1.1.467。
4. **历史源码共享变体：** `MITna-cs.md` 和 `NA-CS-1.0-addendum.md` 是 NA-1.2 + CS-1.0 历史文件，不得追加到 NA-1.1.467 文件中。

不得将根目录 GPL-3.0-only 与 GPL-3.0_NA 描述为同一份副本上可无冲突累计适用的条件。采用前应阅读 [LEGAL.zh-CN.md](LEGAL.zh-CN.md) 和所选模板全文。

## 3.1 项目差异化优势与边界（2026-12-29 复核）

- **15 种官方许可证家族、30 份完整可选模板：** 每个家族均提供标准 NA-1.1.467 和独立选择的 NA-STRICT-1.1.467；采用者选择一份完整文件，不叠加两个版本。
- **可验证的原文完整性：** 每份官方基础许可证正文均与固定的 SPDX License List v3.29.0 来源进行校验；同一版本的项目附加条款在 15 份模板中保持完全一致，并为组合文本分配自定义 LicenseRef。
- **两条明确的限制轨道：** NA-1.1.467 限制明知地通过 Anthropic 产品处理受许可作品；NA-STRICT-1.1.467 进一步增加被许可项目全生命周期不得使用 Anthropic 产品/服务的条件。二者不是对所有闭源模型供应商的一刀切禁令，也不能叠加到同一副本。
- **可操作的采用控制：** 指南使用不可变的 40 位 commit SHA、拒绝静默覆盖、说明包元数据和自托管 TDM 信号，并提醒保留第三方 LICENSE/SPDX 声明及贡献者权利。
- **可审查的维护体系：** 包含验证器与 CI、双语法律/政策/证据文档、许可证兼容性警告、排除登记册、贡献指南和带日期的上游/Fork 研究。
- **多语言导航：** 十种完整语言的 README 导览、繁体中文入口摘要和兼容英文入口，配合分类后的 licenses/、docs/ 与 readmes/ 目录。

这些是仓库工程和维护方面的优势，不表示每项定制条款都能在所有司法辖区执行，也不表示与所有基础许可证兼容。CC0/Unlicense 组合仍有明确的高风险警告；Copyleft 与附加限制的兼容性需要独立法律审查。根目录 GPL-3.0-only LICENSE 仅在相应权利人拥有并授权的范围内适用于本仓库材料，它不是 NA 模板。

## 3.2 当前版本与附加条款同步规则（1.1.467）

- **30 份完整模板全部同步。** 15 份标准模板统一追加 `NA-1.1.467`；15 份严格模板统一追加 `NA-STRICT-1.1.467`。每一类均只有一份当前规范母本，且分别与该类 15 份完整模板逐字一致。
- **每次项目提交都递增项目版本。** 前两段跟随官方上游 MITNC 基线；第三段等于 `git rev-list --count HEAD`。同一完整项目版本同时写入两份规范基础附加条款、两份可选网络扩展、全部当前模板的自定义 LicenseRef、README 和校验器。
- **历史版本可追溯。** NA-1.3 / NA-STRICT-1.0 规范母本以及旧版网络扩展文件保留在仓库中；旧版完整模板可从 Git 历史恢复。不会重写旧提交，也不会声称新版本追溯改变了此前授权。
- **许可证兼容性矩阵明确采用风险。** 对 GPL/LGPL/MPL/EPL 的附加限制风险，以及 CC0/Unlicense 的公有领域奉献/权利放弃问题作出提示；不宣称自定义组合已获 OSI 认可、必然兼容或必然可执行。
- **标准版与严格版仍然独立选择。** NA-1.1.467 针对特定作品的 Anthropic 处理限制，并明确处理主动选择的 ZDR/禁止训练/会话模式；NA-STRICT-1.1.467 进一步将仓库协作和治理活动明确纳入被许可项目的生命周期。

## 4. 致谢与研究借鉴

本项目独立维护。以下列出的内容用于致谢公开讨论和说明研究参考，不表示对方背书、隶属关系、法律认可，也不表示直接复制了其他项目的代码或许可证正文。

| 个人 / 项目 | 审阅的工作 | 有价值的思路 | 本项目的处理 |
|---|---|---|---|
| **The Shop** — [the-shop/mitnc](https://github.com/the-shop/mitnc) | MITNC-1.0（冻结历史文本）、MITNC-1.1 / No Capture，以及上游 Issues 和 Pull Requests | MIT + NO CLAUDE 思路的源头、后续政策演进和公开技术讨论 | 明确区分历史版本与当前行为触发版本；本项目独立维护，不代表上游背书 |
| **LeonardoKidd** — [MITNC Strict 分支](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0)、[PR #89](https://github.com/the-shop/mitnc/pull/89) | 独立命名的 Strict 方案 | 单独版本/标识、明确路由范围、无 ZDR/企业计划捷径、输出洗白分析和补救机制 | 借鉴单独版本治理原则；不复制未合并的许可证文本，也不静默修改 NA-1.3 |
| **debug-zhang** — [PR #62](https://github.com/the-shop/mitnc/pull/62) | 安全安装 LICENSE 的提案 | UTF-8 安全输入、固定来源提交、精确占位符校验、原子化防覆盖和离线回归测试 | 已为本项目自己的 POSIX/PowerShell 安装说明增加离线回归测试；保留本项目 15 种 LicenseRef 和严格版检查，不复制仅适用于 MITNC 的脚本 |
| **TurtlesMaster1** — [工具分支](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling)、[PR #108](https://github.com/the-shop/mitnc/pull/108) | Bash/PowerShell 安装脚本、TDMRep/robots 模板和测试 | 跨平台采用流程、避免意外覆盖、写入前校验、安装逻辑可测试 | 将安全校验与测试原则用于本项目固定版本的安装示例；不直接复制针对 MITNC 单文件的脚本或执行可变 main 的安装命令 |
| **1-dcjiang** — [排除登记分支](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register)、[使用声明分支](https://github.com/1-dcjiang/mitnc/tree/add-usage-attestation)、[终止日期分支](https://github.com/1-dcjiang/mitnc/tree/add-sunset-clause)、[PR #111](https://github.com/the-shop/mitnc/pull/111) | 排除对象登记表、可选 Agent 自报日志和日落提案 | 明确列出排除依据、范围、状态与局限；说明自报日志的证据弱点 | 仅采纳登记结构，并建立符合 NA 政策的双语登记册；不导入上游按主体排除的实质政策、自动日落或自报日志 |
| **Raindow-dev** — [CLAUDE.md 分支](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) | 非约束性的 Agent 提示 | 人类阅读完整许可证前，机器可读提示可以传达作者意愿 | 保留与 NA-1.3 一致的信息提示，同时明确其不具约束性且不能阻止访问 |
| **minwiki7456** — [PR #57](https://github.com/the-shop/mitnc/pull/57) | Hugging Face 元数据、SPDX 文件头和 TDM 退出说明 | 正确描述自定义许可证元数据并保留逐文件来源信息 | 安装指南已加入 Hugging Face `license: other`、明确的 `license_name` 与 `license_link` 示例；不复制上游脚本 |
| **PaulSpaceLab** — [PNAL](https://github.com/PaulSpaceLab/pnal) | 双语许可证指南及 [27 个场景 FAQ](https://github.com/PaulSpaceLab/pnal/blob/main/FAQ.md) | 私聊、自动路由、企业/ZDR、代理、多层中介、意外路由和无关工具等场景化回答 | 借鉴场景式说明方式；具体结论仍以所选 NA-1.3 文本为准 |
| **Nagisa Nzenin** — [MITNC Pulse](https://github.com/nagisanzenin/mitnc-pulse) | 设计和统计方法说明 | 统计指标可追溯、暴露时间戳和记录、保留最后一次有效快照、披露不完整扫描 | 未来公布采用统计时可参考；当前不声称未经核实的采用数量 |
| **ProgrammedSoul** — [CIC-NA](https://github.com/ProgrammedSoul/CIC-NA) | 面向非代码创作的 CC 风格许可证 | 图纸、模型、原理图和制造文件等相邻场景的需求 | 属于独立项目和独立许可架构，不直接复制到本软件模板系列 |
| **社区讨论参与者** | 上游 [Issue #15](https://github.com/the-shop/mitnc/issues/15)、[Issue #52](https://github.com/the-shop/mitnc/issues/52)、[Issue #90](https://github.com/the-shop/mitnc/issues/90) 及相关 PR 评论 | 暴露用户主动提交作品处理的边界问题、股权阈值问题，以及一刀切禁止所有闭源 AI 的风险 | 不同意见及其取舍记录于 [UPSTREAM.md](UPSTREAM.md)；不把争论包装成共识 |
| **JunKoProject** — [mitnc-relay](https://github.com/JunKoProject/mitnc-relay) | 保留原始提交、逐项目许可证和来源记录的快照接力库 | 保留原始声明、精确来源和许可边界；不重新许可纯 MIT 内容 | 将其原则吸收到模板完整性及致谢治理中；不加入镜像或工具 |
| **HunLuanZhiZhu** — [mitncr](https://github.com/HunLuanZhiZhu/mitncr) | AGPLv3 与附条件宽松授权双轨方案 | 明确表达不同许可路径及其资格条件 | 不直接采用，因为它改变基础授权架构，不再是“官方原文 + 统一附加条款”的适配模式 |
| **shadowy-pycoder** — [mitnai](https://github.com/shadowy-pycoder/mitnai) | 面向所有闭源模型 AI 的 MITNAI 提案 | 展示厂商中立的另一种限制思路 | 不采纳：本项目仍专门针对 Anthropic；扩大至所有闭源 AI 必须单独命名并重新进行法律审查 |
| **Manuel Paulo** — [awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc) | 区分已确认许可证文件证据与 README 自我声明的采用项目目录 | 透明的统计方法，区分确认采用与自我声明 | 仅作研究参考；本许可证文本仓库不发布未经核实的采用数量 |
| **no-claude/guard** — [仓库](https://github.com/no-claude/guard) | 零依赖 CLI、Shell 脚本、GitHub Action 和采用前预检 | 多贡献者/GPL 检查、默认不覆盖、包清单识别和可逆快照等安全思路 | 作为可选外部工具致谢；未经权利人逐项审查，不应自动批量重新许可；本仓库仍专注许可证模板和文档 |
| **currentai-org** — [mitnc-guard](https://github.com/currentai-org/mitnc-guard) | MCP 服务、LLM 路由器和 HTTP 端点的运行时防护 | 区分许可证条款与可观测的运行时策略执行 | 作为独立技术层致谢；客户端标识可能缺失或伪造，不能证明身份或法律合规 |
| **CipherLaw** — [expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | 包含 MITNC-1.1 风格排除条款的社区分支 | 更明确地处理定向资助项目、间接中介和多层分包商 | 作为提案分支致谢；不是上游官方政策，也未复制为本项目有效条款 |
| **CTanNH** — [mit-minus](https://github.com/CTanNH/mit-minus) | 覆盖多个实体类别和基础许可证家族的逐公司政策生成器 | 展示限制政策可以模块化、按实体分类 | 不并入 NA 模板：本项目仍专门针对 Anthropic；扩大到多家厂商须另行命名并审查 |
| **jiwangyihao** — [no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) | 独立的多许可证家族 No-Anthropic 套件 | 22 种参考许可证配置中的逐级传递和路由处理场景 | 作为独立、更严格的架构致谢；其许可证套件和同意机制并非本项目“所选官方原文 + 统一附加条款”的直接替代品，因此不复制 |
| **Wu-u-u** — [PR #122](https://github.com/the-shop/mitnc/pull/122)、[Fork 分支](https://github.com/Wu-u-u/mitnc/tree/docs/readme-zh-hant) | 上游完整繁体中文 README 开放提案 | 母语导航、标题和代码示例一致性 | 感谢该提案；本项目继续将 `README.zh-TW.md` 明确标为 15 种基础许可/30 份模板目录的导览摘要，不把 MITNC 专用内容冒充为本项目完整译文 |
| **yun1091724578** — [PR #230](https://github.com/the-shop/mitnc/pull/230)、[已合并提交](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22) | MITNC-1.1 TDMRep 部署文档提案（2026-12-28 已合并；仅文档变更） | 机器可读 TDM 保留声明、线上部署验证、第三方 SPDX 声明保留和发布产物来源证明 | 已吸收通用部署/验证和发布来源证明经验；该 PR 未修改上游 LICENSE，本项目不照搬其 MITNC 专属法律结论 |
| **HezyyyCode** — [PR #195](https://github.com/the-shop/mitnc/pull/195)、[Fork 分支](https://github.com/HezyyyCode/mitnc/tree/clarify-mitnc-1.0) | 尚未合并的 MITNC-1.0 起草澄清提案 | 区分法律主体与产品/系统，并指出授权措辞、下游通知和公开托管边界的歧义 | 吸收起草审查思路；本项目附加条款已分别定义 Excluded Party 与 Product/Service，不复制未合并的上游文本 |
| **LoopyBrainie / PNAL** — [PR #214](https://github.com/the-shop/mitnc/pull/214)、[PNAL 项目](https://github.com/LoopyBrainie/PNAL) | 独立的 Permissive No-Anthropic 许可证提案 | 提醒许可证名称中出现 “MIT” 可能导致扫描器把自定义许可证误识别为未修改的 MIT | 本项目已采用自定义 LicenseRef 标识并提供扫描器兼容性指南；PNAL 属于不同许可模型，不并入现有模板 |
| **Felix-daoyu 与 Issue #211 讨论参与者** | [No Double-Standard 行为对等讨论](https://github.com/the-shop/mitnc/issues/211) | 探索以可核查行为而非公司名称作为触发条件，并讨论证据、对等性和范围 | 记录为独立政策方向；不将与作品无关的市场行为测试混入现有 NA-1.3 作品限制或 NA-STRICT-1.0 项目全周期限制 |
| **aya71404** — [PR #54](https://github.com/the-shop/mitnc/pull/54)、[Fork 分支](https://github.com/aya71404/mitnc/tree/patch-1) | 可选零依赖采用 CLI 与贡献者预检提案 | 多贡献者/GPL 检查、包元数据更新和可逆采用防护 | 作为可选外部工具致谢；本模板仓库不增加自动批量重新许可依赖 |
| **ajowens001** — [PR #54 审查评论](https://github.com/the-shop/mitnc/pull/54#issuecomment-8104465351)、[身份清理安全建议](https://github.com/the-shop/mitnc/pull/54#issuecomment-8106763537) | 对 Git 历史重写与爬虫/API 技术边界的社区审查 | 拒绝浅克隆和脏工作区、保留未受影响提交/签名、备份 refs、核验 tree、保留回滚且不自动推送；区分爬虫控制与第三方云 API 处理 | 致谢其审查意见；仅将安全措施写入采用说明，不自动重写仓库历史 |
| **suiren0219** — [PR #201](https://github.com/the-shop/mitnc/pull/201) | 补充宽松许可证家族与 PatentNC 提案 | 对照权威 SPDX 原文检查 ISC、zlib、BSD 和 Boost 覆盖情况；区分独立起草的 PatentNC 与官方 Apache 原文 | 本项目已从固定 SPDX v3.29.0 核实并添加 ISC/zlib；BSD 与 BSL 家族原已覆盖。PatentNC 不是官方基础许可证，不作为官方文本纳入 |
| **SPDX 与原始许可证维护者** | [SPDX License List](https://spdx.org/licenses/) 及各基础许可证原文 | 基础许可证家族的正式标识和原始文本来源 | 原始版权及许可证声明仍归各自权利人；列出不代表其认可本项目 |

本轮审阅涉及的 PR #58、#59、#62、#73、#89 和 #108 均按其 GitHub 当前状态区分提案与已合并规则；未合并内容不称为上游现行政策。新审阅的社区工具仅作为独立项目致谢，不表示本项目已集成或背书。当前分支快照和审查日期见 [UPSTREAM.md](UPSTREAM.md)。

### 2026-12-29 新增社区讨论与工具致谢

感谢上游 Issue #199 的参与者提出“每个官方许可证家族应有独立 opt-in 变体、各自 LicenseRef，并明确 GPL 等不兼容情况”的目录治理建议；本项目以 15 家族矩阵和新兼容性矩阵落实工程目标，同时不宣称这些自定义文本是 OSI 认可的开源许可证。

感谢 [anyone-but-anthropic/skills](https://github.com/anyone-but-anthropic/skills) 及上游 Issue #210 参与者分享的 robots 规则 dry-run 审计、冲突路径合并和自有主机部署校验思路。它们作为外部可选工具记录，不集成为许可证条款或项目运行依赖。

感谢 [no-claude/guard](https://github.com/no-claude/guard) 最新历史改写防护实践，以及 PR #220 对 AGENTS.md 机器读取提示的讨论。前者仅作为 dry-run/备份/原子更新/校验经验记录；后者属于非约束提示，不当成许可证正文。上游 PR #237 为本项目向上游发起的开放提案，尚未成为上游合并规则。

## 5. 维护者与再利用归属说明


**NA 改编作者：** Qxw。  
**NO CLAUDE 思路的上游来源：** The Shop，MITNC-1.0（现已冻结为历史版本）；上游当前发布版本为 MITNC-1.1 / No Capture。两者政策架构不同，本项目的 NA-1.3 与 NA-STRICT-1.0 继续独立维护。  
**项目地址：** https://github.com/48ytw4q7zg-sudo/all_license_na

再使用或改编 NA 模板文本时，必须保留所选模板要求的完整归属和来源信息，包括自定义标识与适用的逐级传递条款。本文致谢某个参考项目，不等于授予复制其代码或许可证文本的权利。

## 6. 局限与法律声明

本仓库提供的是定制的源码可见许可证文本，并非未经修改的标准许可证，也不是 OSI 认可的开源许可证。将 NA 条件添加到原始许可证可能引发兼容性和可执行性问题，且各基础许可证和各司法辖区的情况不同。许可证不是防火墙、爬虫拦截器或模型训练证明系统。

只能对自己拥有或获授权的权利采用模板。重要、商业或跨境采用前，应阅读所选完整模板，并咨询具备相应资质的法律专业人士。


## 7. 新增治理与决策记录

项目使用 [POLICY-DECISIONS.zh-CN.md](POLICY-DECISIONS.zh-CN.md) 和 [EXCLUSION-REGISTER.zh-CN.md](EXCLUSION-REGISTER.zh-CN.md) 记录政策取舍、证据标签、排除范围、审查/结束状态及核验局限。CC0 和 Unlicense 组合因保留官方公有领域奉献/权利放弃原文而被标记为高风险；追求可执行排除限制时不建议采用。[GOVERNANCE.md](GOVERNANCE.md) 说明公开 Fork/PR 贡献方式、维护者控制的 main，以及仍需仓库所有者在 GitHub 设置中完成的技术保护。


## 8. 采用者补充资源与项目优势

- [LICENSE-SCANNER-COMPATIBILITY.zh-CN.md](LICENSE-SCANNER-COMPATIBILITY.zh-CN.md) 说明自定义 LicenseRef、SBOM 记录、扫描器误判风险和人工复核要求。
- [PURPOSE-TEMPLATE.zh-CN.md](PURPOSE-TEMPLATE.zh-CN.md) 是采用者可选的空白自查表，供权利人自行说明受益者、成本、失败证据、较窄替代方案和审查/退出触发条件。它不是许可证条款或认证。
- 本项目的主要优势：覆盖面（15 种官方许可证家族，每种提供标准版与更严格版）、一致性（每个版本只有一个规范附加条款母本）、来源可追溯（对照固定的 SPDX `v3.29.0` 官方原文快照）、采用安全（固定版本安装示例和离线回归测试）、透明度（政策决策、排除登记册和网络指标局限）、可复用性（提供完整模板，权利人可按自身项目需要替换署名并选择采用）。
- 严格版比标准 NA 版限制更强，但仍是 Anthropic 专项限制。上游 PR #156 提出的“所有 AI 训练一律禁止”属于不同许可范围，不会被静默拼接进现有严格版；如要提供，必须另行命名、版本化并审查兼容性。


## 9. Robotic 来源致谢与网络指标边界

感谢 [LEXUGE/robotic](https://github.com/LEXUGE/robotic) 提供原始项目，也感谢 [geri4/robotic](https://github.com/geri4/robotic) 保留其历史数据和部署示例。保留 Fork 的 `main` 快照提供 19 个 IP/CIDR、ASN/路由观察数据、nftables 与 Cloudflare 导出，以及数据更新脚本；它**并未提供穷尽所有爬虫的域名清单**。本项目已在可选严格版附加条款的附表 A 和 [NETWORK-INDICATORS.zh-CN.md](NETWORK-INDICATORS.zh-CN.md) 中记录带日期的网络指标，并区分爬虫来源网段、服务网段、API 目标网段、主机名、User-Agent 标识和 ASN 观察结果。每项指标只是带日期的辅助线索，不足以单独证明访问者身份。不得不加区分地封锁共享云或 CDN 基础设施；仅对自己管理的系统部署技术控制，并保留回滚路径。

本项目仍是许可证模板与文档仓库，不是实时 IP Feed、爬虫拦截服务或防火墙管理器。项目的比较优势在于：15 个基础许可证家族/30 份模板、每个版本各自统一且逐字一致的附加条款母本、官方基础许可证原文保留校验、可选严格版、可复现且默认不覆盖的安装说明、离线测试、多语言文档、来源记录，以及明确披露的法律与技术局限。


## 10. 2026-12-22 上游复核与贡献者致谢

感谢 [Kevin233B](https://github.com/Kevin233B/mitnc/tree/propose-mitnc-1.1)（PR #59）、[debug-zhang](https://github.com/debug-zhang/mitnc/tree/fix/harden-license-installer)（PR #62）、[minwiki7456](https://github.com/minwiki7456/mitnc/tree/feat/mitnc-strict-variant)（PR #58 和 [PR #57](https://github.com/the-shop/mitnc/pull/57)）以及 [1-dcjiang](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register)（PR #111）公开提出的条款结构、严格版、安装安全、元数据和排除登记册建议。除非 PR 已合并，这些仍是上游提案；本项目致谢的是所审阅的思路，不代表背书或整份复制代码。

同时感谢 MIT + NO AI 讨论（Issue #156，承接已关闭的 Issue #155）以及 Issue #153 中讨论的 KCRL 互惠许可草案。它们分别探索厂商中立的 AI 训练限制和模型成果互惠开放，属于实质不同的政策方向，因此不会被静默添加到本项目的 Anthropic 专项许可证系列。

本项目当前最严格的选择仍是 NA-STRICT-1.0：禁止明知地通过 Anthropic 产品处理作品，并另行禁止在被许可项目全生命周期使用 Anthropic 产品。它不等于禁止所有 AI 厂商。上游 MITNC-1.1 提案仍保留较窄的附带处理路径，与本项目严格版选择不一致，因此没有复制。最新审查和 Fork 分支来源见 UPSTREAM.md 与英文版 UPSTREAM.en.md。


## 11. 2026-12-22 新增政策讨论与社区致谢

本节记录此前快照后重新审阅的公开讨论，不代表任何尚未合并的上游提案已经成为上游政策，也不代表本项目对其他方案作出背书。

- **1-dcjiang**——感谢其在[本项目 Issue #12](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/12) 中提出的项目目的、受影响群体、比例性、可证伪失败标准以及复审/退场条件等具体问题，并提交了[已关闭但未合并的 PR #13](https://github.com/48ytw4q7zg-sudo/all_license_na/pull/13)。本项目现已在 [PROJECT-PURPOSE.zh-CN.md](PROJECT-PURPOSE.zh-CN.md) 中记录维护者自己的项目目的和复审标准。独立的 [PURPOSE-TEMPLATE.zh-CN.md](PURPOSE-TEMPLATE.zh-CN.md) 仍是供各采用者自行填写的空白自查表；两者均不是许可证条款或认证。
- **CodingLikeCoking**——[MIT-No-Proprietary-AI](https://github.com/CodingLikeCoking/MIT-No-Proprietary-AI)：独立的 MITNC 衍生方案，重点限制专有 AI 模型开发，同时保留独立用户的一般助手使用。它展示了与本项目当前 NA 规则不同、范围相对更窄的模型开发限制方向。
- **Andy7yan**——[AI Copyleft License](https://github.com/Andy7yan/ai-copyleft-license)：实验性的互惠方案，针对每个相关训练阶段，在公开可用模型权重与训练数据之间提供选择。它属于相邻许可架构，不是单纯的主体排除条款。
- **上游 Issue #90** 讨论是否将限制扩大到所有闭源 AI 提供方；评论体现相互竞争的观点，尚未形成共识。Issue #144 提出的 “APL”“Apache 2.0 NC” 和 “BSDNC” 也不足以确定权威原文和限制范围；本项目已经包含 Apache-2.0、BSD-2-Clause 和 BSD-3-Clause。
- **上游 Issue #146** 包含措辞激烈的限制性许可批评。本项目将批评视为进一步披露限制范围、受影响方成本、源码可见许可身份和法律不确定性的理由，而不是认定许可无效、有效或存在社区共识的证据。详见 [UPSTREAM.md](UPSTREAM.md) 和 [POLICY-DECISIONS.zh-CN.md](POLICY-DECISIONS.zh-CN.md)。

当前严格版仍然是 Anthropic 专项限制。厂商中立的“禁止所有 AI”、闭源模型开发限制，或模型权重/训练数据互惠义务，都会实质改变政策目标，因此不会被静默塞进 NA-1.3 或 NA-STRICT-1.0。未来若提供，必须拥有独立名称、标识、明确选择加入机制和兼容性审查。

本次复核时，上游仓库官方分支列表仅列出 `main`；相关开发主要发生在贡献者 Fork 和开放 PR 中，并非已合并的上游政策。本项目当前没有开放 PR；历史分支不视为已合并，也不会自动并入 `main`。具体分支/Issue 状态和采纳决定见 [UPSTREAM.md](UPSTREAM.md) 与 [UPSTREAM.en.md](UPSTREAM.en.md)。


## 12. 2026-12-22 最新上游复核与贡献者致谢

本次上游搜索快照返回 141 个 Issue 和 34 个 Pull Request；上游官方分支列表只有 `main`，近期开发主要位于贡献者 Fork。感谢：

- **paranoiaccc**——[PR #29](https://github.com/the-shop/mitnc/pull/29)：提出简体中文 README，并进行代码块逐字一致性和相对链接检查。这是值得借鉴的翻译质量控制方式，但该译文针对上游单一许可证，不直接等同于本项目多基础许可证目录的完整翻译。
- **Wu-u-u**——[PR #122](https://github.com/the-shop/mitnc/pull/122)：提出繁体中文 README，并重视文档结构一致性。在本项目完成覆盖 15 个基础许可证家族、30 份模板的完整译文前，现有繁体中文入口仍明确标注为导览摘要。
- **nagisanzenin**——[PR #26](https://github.com/the-shop/mitnc/pull/26) 和 [MITNC Pulse](https://github.com/nagisanzenin/mitnc-pulse)：提供独立采用量统计，并披露覆盖范围和时间戳局限。本项目不将未经独立核实的第三方统计显示为本项目采用量或合规证明。
- **notnorelock**——[PR #175](https://github.com/the-shop/mitnc/pull/175)：提出反对厂商定向限制的异议。本项目将其作为批评意见记录；但其实际补丁删除 LICENSE 且未提供替代 MIT 正文，因此不采纳为许可证或安装改动。
- **[Issue #162 参与者](https://github.com/the-shop/mitnc/issues/162)**：促使本项目重新审视安装指引是否易用。其直接写入 `LICENSE` 的不安全管道示例不予采纳；固定 SHA、核验替换内容、默认不覆盖和失败恢复仍是本项目安装指引的必要要求。

本项目的差异化优势继续明确为：覆盖 15 种基础许可证家族和 30 份可选模板；每个版本只有一个统一且逐字一致的规范附加条款母本；对原始许可证正文采用固定来源校验；独立选择加入的严格版；可复现、默认不覆盖的安装示例和回归测试；多语言入口；以及对法律、兼容性和技术局限的明确披露。这些是仓库维护与文档工程特征，不代表普遍可执行性或法律认证。本轮没有修改任何贡献者 Fork。


## 13. 2026-12-27 最新政策讨论与项目边界

本次上游搜索快照返回 181 个 Issue 和 48 个 Pull Request。上游官方分支仍只有 `main`；当前发布版本为 MITNC-1.1 / v1.1，MITNC-1.0 / v1.0 已冻结为历史文本。上游新版本采用行为触发、平台无关的政策，并设置安全港和 30 天补救机制；它不是原先点名排除 Anthropic 规则的简单延续。Issue #227 仍记录了未解决的起草问题，因此本项目不直接镜像该文本。

- **Issue #233 和 #212** 分别讨论扩大至其他公司、采用行为触发范围，以及对取消点名主体的批评。这些是相互竞争的政策意见。现有 NA 标识继续保持 Anthropic 专项；任何更广泛的设计都必须明确客观标准、定义、证据规则、安全港，并独立命名为可选版本。
- **Issue #208** 提出 Claude-GPL / 模型权重公开义务；**Issue #182 和 #211** 探索训练授权与互惠许可。它们涉及独立的披露和下游义务，不等于当前针对具体作品的排除，因此不加入 NA-1.3 或 NA-STRICT-1.0。
- **Issue #163** 中有人向上游提出付费日文 README 翻译。这不是对本项目的贡献，也不授予本项目复用该译文的权利。未来翻译必须覆盖本项目的 15 个基础许可证家族、30 份模板及法律/采用指南。
- **PR #180** 提醒采用记录应由真实维护者确认，并固定到具体许可证版本；本项目不增加未经核实的采用量或徽章。**PR #217** 提出的自动拒绝申诉条款具有讽刺性质，不予采用。
- **PR #195** 提醒区分法律主体与技术产品，这一点已体现在 NA 定义中；但其实际检查的补丁包含第二段相互冲突的许可证正文和字面量合并冲突分隔符，不适合复用。**PR #175** 继续作为不同意见记录，不是法律结论或共识。
- 本项目在 PR #14 合并后保留的维护分支，与 `main` 的文件树完全相同，但因 squash merge 导致提交历史分叉。受保护的 `main` 仍是权威基准；不再整体合并该维护分支。

本项目优势仍在于：15 种基础许可证家族/30 份可选择的完整模板、每个版本唯一且统一的规范附加条款、官方来源固定版本核验、严格版独立选择加入、默认不覆盖的安装流程及回归测试、多语言采用指南，以及对法律和技术局限的明确披露。本次复核没有修改官方许可证原文或任何现行许可证模板正文。


## 14. 2026-12-27 官方基础许可证扩展与贡献者致谢

依据上游 PR #201 的基础许可证扩展建议，本项目从固定的 SPDX License List v3.29.0 中新增 ISC 与 zlib。原有目录已经覆盖 BSD-2-Clause、BSD-3-Clause 和 Boost BSL-1.0，因此不重复增加。感谢 suiren0219 提出补充家族的比较建议。提案中的 PatentNC 并非官方 Apache 许可证，本项目不将其冒充官方基础许可证纳入目录。

扩展后的目录共包含 15 种官方基础许可证家族、30 份完整可选模板。新增的 ISC/zlib 四份模板继续逐字复用现有两份规范附加条款。这是目录扩展，不改变 Anthropic 专项政策范围。
## 15. 2026-12-28 增量复核：上游发布、社区提案与分支借鉴

本节更新本项目目录说明与优势比较所依据的最新公开快照。上游 [the-shop/mitnc](https://github.com/the-shop/mitnc) 的 `main` 指向 [8dea197](https://github.com/the-shop/mitnc/commit/8dea197056e82416279401cd7223d6ff8ad0f198)，最新发布为 [MITNC-1.1 / v1.1](https://github.com/the-shop/mitnc/releases/tag/v1.1)；官方分支列表仍只有 `main`。GitHub 搜索当前返回 181 个 Issue、48 个 Pull Request。当前上游已将 MITNC-1.0 冻结为历史文本，MITNC-1.1 则采用行为触发的 No Capture 规则，并包含安全港、独立用户临时推理路径和 30 天公开补救机制。

本次审查了 [Issue #227](https://github.com/the-shop/mitnc/issues/227)、[#228](https://github.com/the-shop/mitnc/issues/228)、[#231](https://github.com/the-shop/mitnc/issues/231)、[#233](https://github.com/the-shop/mitnc/issues/233)、[#208](https://github.com/the-shop/mitnc/issues/208) 与 [#232](https://github.com/the-shop/mitnc/issues/232)，以及 [PR #230](https://github.com/the-shop/mitnc/pull/230)、[#195](https://github.com/the-shop/mitnc/pull/195)、[#214](https://github.com/the-shop/mitnc/pull/214)、[#201](https://github.com/the-shop/mitnc/pull/201)、[#202](https://github.com/the-shop/mitnc/pull/202) 和 [#54](https://github.com/the-shop/mitnc/pull/54)。可借鉴的内容集中在 TDM/部署信号、第三方 SPDX 保留、平台条款披露、发布来源证明、定义拆分和固定 SHA 安装；未合并 PR 仍是提案，不能称作上游正式许可条款。Issue #233 目前只有扩展其他 AI 公司的一句话，没有可审查的触发标准和定义，因此不加入现有 NA 条款。

新抽样 Fork 包括 [MITNC/mitnc](https://github.com/MITNC/mitnc/tree/main) 的 v1.1 镜像、[Raindow-dev/mitnc](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) 的代理提示文件、[eyes-through-the-crack/mitnc](https://github.com/eyes-through-the-crack/mitnc/tree/only-claude) 的讽刺性反向授权文本，以及仍展示 MITNC-1.0 的 Galygious、af0b9b 和 antartica0000 Fork。代理提示不是许可证条款；讽刺性文本不适合真实授权。详细来源、分支名、PR 状态和逐项采纳理由见 [UPSTREAM.md](UPSTREAM.md) 与 [UPSTREAM.en.md](UPSTREAM.en.md)。

### 本项目的政策决定与优势定位

- 保留 15 种官方基础许可证家族、30 份完整可选模板；官方基础许可证正文继续逐字保留，标准 NA-1.3 和严格 NA-STRICT-1.0 分别只使用各自唯一的规范附加条款母本。此轮没有修改任何模板正文、LicenseRef、历史 CS-1.0 文本或根目录 GPL-3.0-only。
- 不将 MITNC-1.1 直接替换 NA-1.3 / NA-STRICT-1.0。NA-1.3 针对明知地通过 Anthropic 产品处理本作品；NA-STRICT-1.0 进一步限制 Anthropic 产品在被许可项目开发、构建、测试、部署、运行、维护及支持全周期的使用。因此在 Claude/Anthropic 使用维度上更严格，但仍不是禁止所有 AI 厂商的通用许可。
- 不将 Issue #233 的未定义扩展建议、未合并 PR 或社区 Fork 静默并入现有条款。若将来新增厂商中立的 No Capture 体系，应使用独立名称、版本、LicenseRef、模板矩阵和明确选择加入流程。
- 本项目的比较优势是基础许可证覆盖、两套限制等级供采用者自行选择、统一附加条款母本、官方原文来源校验、固定 SHA 且默认不覆盖的安装流程、离线测试、多语言文档，以及对许可证兼容性/法律/技术局限的透明披露。这些是工程与文档维护特征，不是法律认证或普遍可执行性保证。

感谢 [yun1091724578](https://github.com/yun1091724578) 的 PR #230 部署与 TDMRep 文档建议、上游维护者 [lotar](https://github.com/lotar) 对 Issue #227 的解释、[ajowens001](https://github.com/ajowens001) 与 [aya71404](https://github.com/aya71404) 对 PR #54 历史重写安全性的审查与实现、[suiren0219](https://github.com/suiren0219) 对补充基础许可证家族的建议、[HezyyyCode](https://github.com/HezyyyCode) 对 MITNC-1.1 起草问题的审查，以及 [dSupertramp](https://github.com/dSupertramp)、[lorin-aokami](https://github.com/lorin-aokami)、[Bortor](https://github.com/Bortor) 对许可范围提出的不同意见。致谢仅表示已记录和审阅，不代表背书或把未合并提案说成有效条款。
## 16. 2026-12-28 增量复核：上游更新与社区工具

上游 [the-shop/mitnc](https://github.com/the-shop/mitnc) 的 `main` 最新提交为 [ae1b101](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22)，即 PR #230 于 2026-12-28 合并后的文档更新。该 PR 只增加上游 `docs/COUNTERMEASURES.md` 和 `templates/tdmrep.json`，未修改 LICENSE 或冻结的 MITNC-1.0。Issue #227 已在维护者答复后关闭；答复解释 v1.1 的临时推理窄例外、按许可证行为判断排除状态（无登记册）及 30 天公开补救机制。详细记录见 [UPSTREAM.md](UPSTREAM.md) 第 16 节。

### 新目录资源与社区方案

- 新增的 `templates/tdmrep.json` 是可选自托管部署样例，不是许可证正文、不计入 30 份许可模板，也不代表 GitHub 仓库自身已部署。采用者可复制到自己网站的 `/.well-known/tdmrep.json` 并按资源路径调整，再检查真实 HTTP 响应；TDMRep 不能替代访问控制或法律分析。
- 上游 PR #230 的部署验证、第三方 SPDX 保留、托管平台 ToS 边界和发布来源证明思路已反映到双语采用指南。
- PR #58 的衍生材料、嵌入/索引、数据代理、多层中介、第三方托管 Claude、ZDR 不构成自动豁免、结果型代理评测等方向，已在现有 NA-STRICT-1.0 定义及 §§2.6、3.2–3.4、4.1–4.3 中得到对应处理。本轮避免重复堆叠条款，不更改现行严格版。
- 新抽样工具包括 [CTanNH/mit-minus](https://github.com/CTanNH/mit-minus)、[wwxxzz666/open-knowledge-mitnc](https://github.com/wwxxzz666/open-knowledge-mitnc)、[manuelpaulo/awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc)、[no-claude/guard](https://github.com/no-claude/guard)、[nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) 和 [alesha-pro/mitnc-radar](https://github.com/alesha-pro/mitnc-radar)。它们是独立生成器、迁移工具、采用索引或扫描项目，不是上游官方许可证；其统计与扫描结论不能外推为普遍事实，也未被接入本仓库。
- Issue #211 的行为互惠讨论和 Issue #233 扩大至其他公司的建议仍是独立政策方向；现有 NA 继续保持 Anthropic 专项。未来若采纳厂商中立规则，应另设名称、版本、LicenseRef、规范母本和完整模板矩阵。

本项目优势仍在于 15 个官方基础许可证家族、30 份完整可选模板、每个版本唯一统一的附加条款母本、固定 SPDX 来源校验、固定 SHA/默认防覆盖安装、离线回归测试、多语言采用文档，以及对社区提案状态和法律/技术边界的透明披露。Anthropic 投资网络模块是独立可选的宽范围附加层；采用者必须先理解零投资比例门槛、现任/前任人员覆盖和证据要求，不能把它当作默认适用于每个 NA 用户的基础条款。感谢 [yun1091724578](https://github.com/yun1091724578) 与上游维护者 [lotar](https://github.com/lotar) 对 PR #230 / Issue #227 的贡献和解释，并感谢上述独立工具作者公开其方案；致谢不代表背书或采纳其完整许可文本。


## 7. Anthropic 投资网络扩展与最新政策

当前项目版本为 **1.1.467**：前两段跟随上游 1.1 基线，第三段是本仓库 HEAD 可到达的全部 Git 提交总数（本次提交为 465）。此后每次进入 main 的提交都必须将第三段加一。详见[VERSIONING.zh-CN.md](VERSIONING.zh-CN.md)。这不是上游发布版本、Git Tag 或提交 SHA。

此前在 1.1.461 中引入的跨供应商 AI 附加模块现已撤回并移除。当前可选扩展为 [NA-ANTHROPIC-NETWORK-1.1.467](../licenses/NA-ANTHROPIC-NETWORK-1.1.467-ADDENDUM.md)，用于一份完整 NA-1.1.467 基础模板；以及 [NA-ANTHROPIC-NETWORK-STRICT-1.1.467](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.467-ADDENDUM.md)，用于一份完整 NA-STRICT-1.1.467 基础模板。两者均明确针对 Anthropic，并将 Excluded Party 网络扩展至 Anthropic 投资者、这些投资者的其他投资组合公司及相关现任/前任人员；不加入一概禁止闭源模型的规则。

投资网络定义不设最低投资比例，也没有一般性的多元化基金/被动持有例外。因此，相关投资者持有符合定义的权益时，公开上市的投资组合公司也可能被覆盖。仅有亲属、社交或政治关系不足以触发；必须符合明确的法律/金融/任职关系标准并有可核验证据。详见双语[适用范围与互惠决策](AI-SCOPE-AND-RECIPROCITY.zh-CN.md)。

上游最新快照（2026-12-29）：上游 main 仍是唯一官方分支，指向 ae1b101。PR #230 已于 2026-12-28 合并且仅更新部署文档/TDMRep；Issue #227 在维护者解释后关闭。Issue #234 仍有社区意见主张明确点名 No-Claude，Issue #90 与 #211 仍有争议，Issue #233 仍缺少可执行定义，PR #54 仍是开放的社区工具提案。PR #195、#201、#214、#217、#229 均未合并。上述内容不构成上游已采纳的“禁止所有闭源 AI”规则或新的许可证正文。代表性 Fork 和工具致谢见 [UPSTREAM.md](UPSTREAM.md)，样本并非穷尽。


## 当前版本复核——1.1.467（2026-12-29）

当前目录包含 30 份可独立选择的完整模板：15 份标准版和 15 份严格版。每份模板都逐字保留对应的原始许可证正文，并以其版本对应的规范附加条款全文结尾。1.1.467 标准附加条款新增了更明确、受权利范围限制的“仅交付结果”和衍生信号洗白条款；严格版进一步列举合成语料、嵌入/索引、tokenizer 产物、模型适配器/权重、强化学习轨迹、偏好/奖励信号、评测记录、分数、错误分析、红队报告、补丁、摘要、元数据和训练配方。即使只向被排除方交付结果，只要被许可人明知地委托、资助、采购或安排该处理，也可能触发限制；但不会推定所有输出都受版权保护或归权利人所有。

**项目优势：**（1）每个版本只有一份规范母本，并逐字同步到对应 15 个家族模板；（2）官方基础许可证与项目自编限制条款分离，原文按照固定的 SPDX License List v3.29.0 来源核验；（3）同一 15 个许可证家族提供两种由采用者自行选择的严格程度；（4）提供双语采用、兼容性、法律和安装说明；（5）版本规则和 CI 检查覆盖全部 30 份模板及 LicenseRef；（6）明确说明 CC0/Unlicense、Copyleft、贡献者授权、隐藏路由、ZDR 和第三方中介的边界。这些优势都不等于保证条款可执行或技术上阻止访问。

**致谢与社区研究：**本项目的 No-Claude / No-Anthropic 思路源自 [The Shop / MITNC](https://github.com/the-shop/mitnc)；原始许可证文本核验使用 [SPDX License List](https://github.com/spdx/license-list-data)。本项目复核了上游 PR #230 的 TDMRep 部署和来源证明文档、PR #54 的默认 dry-run/备份/原子 ref 更新等历史重写安全措施、PR #58/#89 的严格间接受益与衍生产物建议、PR #214 的 LicenseRef/扫描器识别问题，以及本仓库 Issue #12 的可选目的自查表。只采纳或记录了适合本项目的思路，未合并提案不会被描述为上游正式政策。独立工具 [no-claude/guard](https://github.com/no-claude/guard) 未集成进本仓库，也不会被本仓库自动用来重写采用者历史。

**分支与上游比较：**本次核查的上游 `the-shop/mitnc` 只有 `main` 分支，提交为 `ae1b101`。抽样检查的相关 Fork（`manuelpaulo/awesome-mitnc`、`no-claude/guard`、`nagisanzenin/mitnc-pulse`、`alesha-pro/mitnc-radar`、`Galygious/mitnc`、`CTanNH/mit-minus`、`jiwangyihao/no-anthropic-licenses`、`d2e2f2/vnac-license`）的分支列表也仅显示 `main`；该抽样不代表穷尽所有 Fork。本仓库三个旧分支均与 main 分叉：`docs/upstream-review-2026-12-29` 超前 22 / 落后 3，`docs/versioning-by-commit-count` 超前 1 / 落后 2，`licenses/unified-templates-1-4-strict-1-1` 超前 1 / 落后 1。它们的有用内容已在 main 中或已过时，不应整体合并。
