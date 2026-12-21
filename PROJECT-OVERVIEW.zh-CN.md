# 项目总览、仓库目录与致谢

**项目：** [all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na)  
**NA 改编作者 / 维护者：** Qxw  
**上游思路来源：** [the-shop/mitnc](https://github.com/the-shop/mitnc)

本文说明仓库各目录与文件的用途、项目的主要优势，以及本项目研究和借鉴过的上游/社区工作。本文仅为项目说明，不构成许可授权、法律意见或任何被引用项目的背书，也不表示所有被引用分支均已合并。

## 1. 仓库目录说明

```text
all_license_na/
├── README.md / README.zh-CN.md / README.*.md
│   └── 十种语言的项目介绍入口
├── NA-1.3-ADDENDUM.md
│   └── 统一 NA-1.3 附加条款的规范母本
├── 13 个标准 NA-1.3 模板（*_NA.md）
│   └── MIT、Apache-2.0、BSD-2/3、BSL、CC0、EPL、AGPL、GPL-2/3、
│       LGPL-2.1、MPL-2.0 和 Unlicense
├── 13 个可选 NA-STRICT-1.0 模板（*_NA_STRICT.md）
│   └── 相同的 13 种原始许可证家族，追加完全相同的严格条款
├── NA-STRICT-1.0-ADDENDUM.md
│   └── 统一严格改编条款的规范母本
├── LICENSE
│   └── 仓库本身的 GPL-3.0-only；不等同于 GPL-3.0_NA.md 模板
├── MITna-cs.md
│   └── 历史版本、单独命名的 NA-1.2 + CS-1.0 变体
├── NA-CS-1.0-addendum.md
│   └── 历史 CS-1.0 附加条款；不得拼接到当前 NA-1.3 模板
├── VERSION / CHANGELOG.md
│   └── 项目版本号与项目变更记录
├── INSTALLATION.md / INSTALLATION.zh-CN.md
│   └── 安装、固定版本引用、占位符处理和软件包元数据
├── ADOPTION.md / ADOPTION.zh-CN.md
│   └── 可选技术控制、TDM 信号及其局限
├── LEGAL.md / LEGAL.zh-CN.md
│   └── 各许可证家族的法律边界、兼容性提示和免责声明
├── UPSTREAM.en.md / UPSTREAM.md
│   └── 上游 Issue/PR 研究、抽样 Fork 对比及采纳/拒绝理由
├── STRICT-PROFILE.md / STRICT-PROFILE.zh-CN.md
│   └── 已发布 NA-STRICT-1.0 版本的说明及采用边界文本
├── PROJECT-OVERVIEW.md / PROJECT-OVERVIEW.zh-CN.md
│   └── 本目录说明、项目优势、研究致谢
├── CLAUDE.md
│   └── 非约束性 Agent 提示；不具备技术访问控制能力
├── CONTRIBUTING.md
│   └── 贡献流程和来源记录要求
└── .github/
    ├── scripts/validate.py
    │   └── 检查模板标识、原始许可证文本、通知和文档要求
    ├── workflows/
    │   └── CI 自动校验工作流
    └── pull_request_template.md
        └── 变更审查清单
```

十种完整语言版 README 分别为：`README.md`、`README.zh-CN.md`、`README.hi.md`、`README.es.md`、`README.ar.md`、`README.fr.md`、`README.bn.md`、`README.pt.md`、`README.id.md` 和 `README.ur.md`。`README.en.md` 是兼容入口，不额外计为一种完整译文。

## 2. 本项目希望提供的核心价值

- **覆盖 13 种基础许可证家族和两个明确区分的限制等级。** 当前提供 13 份 NA-1.3 模板和 13 份可选 NA-STRICT-1.0 模板。两套均覆盖宽松、强 Copyleft、弱 Copyleft，以及公有领域奉献/权利放弃类文本；采用者不必被迫从 MIT 风格授权开始。
- **官方原文不动，项目改编条款统一。** 每份模板均逐字保留对应原始/官方许可证正文。13 份 NA-1.3 文件共用完全相同的附加条款，其规范母本为 [NA-1.3-ADDENDUM.md](NA-1.3-ADDENDUM.md)；13 份 NA-STRICT-1.0 文件共用第二份完全相同的附加条款，其规范母本为 [NA-STRICT-1.0-ADDENDUM.md](NA-STRICT-1.0-ADDENDUM.md)。每份完整模板都有独立的自定义 `LicenseRef-` 标识。
- **由采用者自行选择严格程度。** NA-1.3 限制明知地通过 Anthropic 产品处理受许可作品。NA-STRICT-1.0 进一步禁止在被许可项目的开发、构建、测试、部署、运行、维护和支持全周期使用 Anthropic 产品或服务。两者都针对特定作品/项目，不是对个人无关行为的终身身份禁令。
- **更明确的主体与路由边界。** NA-1.3 涉及定义中的 Anthropic 相关主体、所有权/控制关系、定向活动、中介、隐藏路由、权利人自我授权限制、禁止转交和反规避。最终应以所选模板中的完整定义和阈值为准。
- **授权轨道分离。** 历史 NA-1.2 + CS-1.0 材料继续单独命名，不会被静默拼进当前 13 个 NA-1.3 模板。
- **来源和采用配套。** 仓库提供安装说明、包元数据示例、归属/逐级传递要求、法律边界文档、验证脚本和 GitHub Actions。
- **多语言项目入口。** 十种完整语言的项目介绍，有助于采用者先理解规则，再决定选用哪份许可证。
- **可审查的研究记录。** 上游讨论、抽样 Fork 分支、采纳和拒绝理由以及致谢均有单独记录，不把社区提案冒充上游正式规则。

这些是项目设计和维护方面的优势，不代表每项限制都能在每个司法辖区获得执行。本项目不宣称自己拥有最多模板、处处兼容、可技术自执行，或在所有仓库中“绝对最严”。

## 3. 必须区分的许可证轨道

- **NA-1.3：** 从 13 份 `*_NA.md` 完整模板中选择一份，适用于标准的、针对作品本身的 Anthropic 处理限制。
- **NA-STRICT-1.0：** 从 13 份 `*_NA_STRICT.md` 完整模板中选择一份，适用于更严格的项目全生命周期禁用规则。统一附加条款的母本是 `NA-STRICT-1.0-ADDENDUM.md`，13 份严格版完全一致。
- **不得叠加：** 只选择一份完整组合模板。不要再单独追加一次规范母本，也不要在同一副本上叠加 NA-1.3 与 NA-STRICT-1.0。

1. **仓库本身的许可证：** 根目录 `LICENSE` 是标准 `GPL-3.0-only`。
2. **自定义模板：** `GPL-3.0_NA.md` 是单独的自定义源码可见文本，标识为 `LicenseRef-GPL-3.0NA-1.3`，不等同于根目录 LICENSE。
3. **当前模板系列：** 13 个 `*_NA.md` 文件采用 NA-1.3。
4. **历史源码共享变体：** `MITna-cs.md` 和 `NA-CS-1.0-addendum.md` 是 NA-1.2 + CS-1.0 历史文件，不得追加到 NA-1.3 文件中。

不得将根目录 GPL-3.0-only 与 GPL-3.0_NA 描述为同一份副本上可无冲突累计适用的条件。采用前应阅读 [LEGAL.zh-CN.md](LEGAL.zh-CN.md) 和所选模板全文。

## 4. 致谢与研究借鉴

本项目独立维护。以下列出的内容用于致谢公开讨论和说明研究参考，不表示对方背书、隶属关系、法律认可，也不表示直接复制了其他项目的代码或许可证正文。

| 个人 / 项目 | 审阅的工作 | 有价值的思路 | 本项目的处理 |
|---|---|---|---|
| **The Shop** — [the-shop/mitnc](https://github.com/the-shop/mitnc) | MITNC-1.0、上游 Issues 和 Pull Requests | MIT + NO CLAUDE 思路的源头，以及 NA 改编所参考的公开讨论 | 标明上游思路来源；本项目独立维护，不代表上游背书 |
| **LeonardoKidd** — [MITNC Strict 分支](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0)、[PR #89](https://github.com/the-shop/mitnc/pull/89) | 独立命名的 Strict 方案 | 单独版本/标识、明确路由范围、无 ZDR/企业计划捷径、输出洗白分析和补救机制 | 借鉴单独版本治理原则；不复制未合并的许可证文本，也不静默修改 NA-1.3 |
| **TurtlesMaster1** — [工具分支](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling)、[PR #108](https://github.com/the-shop/mitnc/pull/108) | Bash/PowerShell 安装脚本、TDMRep/robots 模板和测试 | 跨平台采用流程、避免意外覆盖、写入前校验、安装逻辑可测试 | 作为独立工具提案致谢；由于脚本、安装器、自动化和平台工作不属于本项目 Markdown-only 许可证范围，因此不采纳 |
| **1-dcjiang** — [排除登记分支](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register)、[使用声明分支](https://github.com/1-dcjiang/mitnc/tree/add-usage-attestation)、[终止日期分支](https://github.com/1-dcjiang/mitnc/tree/add-sunset-clause) | 排除对象登记表、可选 Agent 自报日志和自动终止日期提案 | 明确记录排除依据、范围、状态及局限；披露自报日志的证据弱点 | 借鉴范围/状态透明化；不采用自动日落，也不把自报日志当作证明；登记表对终端用户的宽松解释不是本项目政策 |
| **Raindow-dev** — [CLAUDE.md 分支](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) | 非约束性的 Agent 提示 | 人类阅读完整许可证前，机器可读提示可以传达作者意愿 | 保留与 NA-1.3 一致的信息提示，同时明确其不具约束性且不能阻止访问 |
| **PaulSpaceLab** — [PNAL](https://github.com/PaulSpaceLab/pnal) | 双语许可证指南及 [27 个场景 FAQ](https://github.com/PaulSpaceLab/pnal/blob/main/FAQ.md) | 私聊、自动路由、企业/ZDR、代理、多层中介、意外路由和无关工具等场景化回答 | 借鉴场景式说明方式；具体结论仍以所选 NA-1.3 文本为准 |
| **Nagisa Nzenin** — [MITNC Pulse](https://github.com/nagisanzenin/mitnc-pulse) | 设计和统计方法说明 | 统计指标可追溯、暴露时间戳和记录、保留最后一次有效快照、披露不完整扫描 | 未来公布采用统计时可参考；当前不声称未经核实的采用数量 |
| **Ravidulundu** — [MITNC Shield](https://github.com/ravidulundu/mitnc-shield) | 只读 Cloudflare WAF 审计提案 | 基础设施运营者的审查流程、最小权限 API Token、只读审计而非静默部署规则 | 仅作为外部可选参考；Cloudflare 无法保护 GitHub 托管内容，User-Agent 也不能证明访问者身份 |
| **ProgrammedSoul** — [CIC-NA](https://github.com/ProgrammedSoul/CIC-NA) | 面向非代码创作的 CC 风格许可证 | 图纸、模型、原理图和制造文件等相邻场景的需求 | 属于独立项目和独立许可架构，不直接复制到本软件模板系列 |
| **社区讨论参与者** | 上游 [Issue #15](https://github.com/the-shop/mitnc/issues/15)、[Issue #52](https://github.com/the-shop/mitnc/issues/52)、[Issue #90](https://github.com/the-shop/mitnc/issues/90) 及相关 PR 评论 | 暴露用户主动提交作品处理的边界问题、股权阈值问题，以及一刀切禁止所有闭源 AI 的风险 | 不同意见及其取舍记录于 [UPSTREAM.md](UPSTREAM.md)；不把争论包装成共识 |
| **DeepSpaceGo** — [mitnc-na](https://github.com/DeepSpaceGo/mitnc-na) | MITNC-NA-1.0，增加对被许可项目全周期使用 Anthropic 产品的条件 | 将限制从模型训练扩展到依赖、运行、开发、构建和测试 | 借鉴项目全生命周期条件用于可选 NA-STRICT-1.0，不复制其许可证文本 |
| **JunKoProject** — [mitnc-relay](https://github.com/JunKoProject/mitnc-relay) | 保留原始提交、逐项目许可证和来源记录的快照接力库 | 保留原始声明、精确来源和许可边界；不重新许可纯 MIT 内容 | 将其原则吸收到模板完整性及致谢治理中；不加入镜像或工具 |
| **HunLuanZhiZhu** — [mitncr](https://github.com/HunLuanZhiZhu/mitncr) | AGPLv3 与附条件宽松授权双轨方案 | 明确表达不同许可路径及其资格条件 | 不直接采用，因为它改变基础授权架构，不再是“官方原文 + 统一附加条款”的适配模式 |
| **shadowy-pycoder** — [mitnai](https://github.com/shadowy-pycoder/mitnai) | 面向所有闭源模型 AI 的 MITNAI 提案 | 展示厂商中立的另一种限制思路 | 不采纳：本项目仍专门针对 Anthropic；扩大至所有闭源 AI 必须单独命名并重新进行法律审查 |
| **Manuel Paulo** — [awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc) | 区分已确认许可证文件证据与 README 自我声明的采用项目目录 | 透明的统计方法，区分确认采用与自我声明 | 仅作研究参考；本许可证文本仓库不发布未经核实的采用数量 |
| **SPDX 与原始许可证维护者** | [SPDX License List](https://spdx.org/licenses/) 及各基础许可证原文 | 基础许可证家族的正式标识和原始文本来源 | 原始版权及许可证声明仍归各自权利人；列出不代表其认可本项目 |

本轮审阅时，上游 PR #89、#108 和 #111 仍为未合并状态。本文将作者提出的内容标注为提案，不称为上游现行政策。当前分支快照和审查日期见 [UPSTREAM.md](UPSTREAM.md)。

## 5. 维护者与再利用归属说明

**NA 改编作者：** Qxw。  
**NO CLAUDE 思路的上游来源：** The Shop，MITNC-1.0。  
**项目地址：** https://github.com/48ytw4q7zg-sudo/all_license_na

再使用或改编 NA 模板文本时，必须保留所选模板要求的完整归属和来源信息，包括自定义标识与适用的逐级传递条款。本文致谢某个参考项目，不等于授予复制其代码或许可证文本的权利。

## 6. 局限与法律声明

本仓库提供的是定制的源码可见许可证文本，并非未经修改的标准许可证，也不是 OSI 认可的开源许可证。将 NA 条件添加到原始许可证可能引发兼容性和可执行性问题，且各基础许可证和各司法辖区的情况不同。许可证不是防火墙、爬虫拦截器或模型训练证明系统。

只能对自己拥有或获授权的权利采用模板。重要、商业或跨境采用前，应阅读所选完整模板，并咨询具备相应资质的法律专业人士。
