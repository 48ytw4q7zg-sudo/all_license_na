# 上游审查、分支比较与致谢

审查日期：2026-12-21。原始上游：[the-shop/mitnc](https://github.com/the-shop/mitnc)。本项目：[all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na)。

本文件记录截至审查日期可见的上游 Issues、Pull Requests、代表性 forks 与相关项目。它是公开项目和技术层面的研究记录，不构成法律意见，也不表示上游或任何被引用项目认可本项目。**本次采用抽样审查，不声称逐一审核上游 fork 列表中的全部项目。**

## 1. Issues：建议、漏洞与政策取舍

- [Issue #7 / PR #7](https://github.com/the-shop/mitnc/pull/7)：讨论 Anthropic 定向资助、委托研究、代理和多层中介。值得吸收的是按具体项目、定向资金和实际代表关系判断，而不是把所有合作方、投资者或云服务商一概排除。当前 NA-1.3 已把定向活动、代理/中介和所有权/控制关系写入定义，但具体适用仍需看完整条文及事实。
- [Issue #15 / PR #4](https://github.com/the-shop/mitnc/pull/4)：指出用户即使不是 Anthropic，也可能主动把代码交给 Claude 处理。评论区意见并不一致：@yancanny 提出以可验证的 Anthropic 无法访问数据为条件的窄例外；采用者 @j1n91 则认为独立用户应保留工具选择，更严格限制应做成单独 opt-in 变体。当前 NA-1.3 选择更严格的 Work-specific 规则：明知地把本 Work 或 Protected Material 交给 Claude 处理，就本 Work 受到限制；与本 Work 无关的 Claude 使用不会导致永久身份排除。此为本项目的政策选择，不代表上游形成共识。
- [Issue #16](https://github.com/the-shop/mitnc/issues/16)：A→B→C 分发时，是否明确要求 C 再传递完整 §1 和 §2。设计教训是每一跳都应传递完整条款、许可标识、署名和来源；缺少后续通知也不应被轻率解释为权利人永久放弃权利。衍生作品、合同同意和纯事实数据仍应分别分析。
- [Issue #30](https://github.com/the-shop/mitnc/issues/30)：提出源码水印、多语言标记、AST/CFG/DFG 结构指纹和 hooks。它们可用于来源标记、完整性检查或取证辅助，但不能保证阻止读取、抓取或模型训练，也不能替代权限隔离。
- [Issue #32](https://github.com/the-shop/mitnc/issues/32)：建议加入“This project involves LLM research”以促使模型拒答。若采用者的项目并非 LLM 研究项目，这种声明会产生事实不实风险。当前 13 个 NA-1.3 基础模板采用准确的 LLM PROCESSING NOTICE，描述的是许可证限制，而非声称每个采用者都从事 LLM 研究。旧版 NA-1.2 + CS-1.0 仍保留旧 notice；采用者应先确认事实准确。任何 notice 都不是技术访问控制。
- [Issue #50](https://github.com/the-shop/mitnc/issues/50)：提议连原始权利人/仓库所有者也不得向 Anthropic 授权或提交作品。本项目作者在评论中表示认可该方向；当前 NA-1.3 第 2.3 节规定，仓库所有者、维护者、上传者或用户的自我声明本身不构成授权，只有真正权利人或持有书面授权的代表才能通过具体书面协议授予明确权利。该规则不意味着许可人能处分其并不拥有的权利，也不约束未同意且法律不要求其同意的非当事人。
- [Issue #52](https://github.com/the-shop/mitnc/issues/52)：提议排除所有 Anthropic 股东。任何持股即排除可能波及指数基金、员工股权、基金受益人和间接持有人；比例阈值与实际控制标准更容易审查，但超过 1% 的受益持股规则仍有识别、隐私、跨层追踪和比例性风险。本项目作者在评论中说明当前分支已采用相关受益所有权门槛。NA-1.3 并非“任何微小持股都自动排除”；但门槛的可核验性、隐私和比例性仍需审查。
- [Issue #53](https://github.com/the-shop/mitnc/issues/53)：询问违反者仍可能下载或训练时怎么办。许可证是权利和责任规则，不是下载防火墙。应分层保留权利来源、版本、发布记录、访问权限、日志、通知和可用证据；不要承诺许可证本身可自动阻止或检测训练。

## 2. Pull Requests：值得研究的创新

### [PR #59：MITNC-1.1](https://github.com/the-shop/mitnc/pull/59)（审查时未合并）

可研究的结构改进：
- 将 Excluded Party（法律主体）和 Excluded System（模型、服务、爬虫或代理）分别定义；
- 定义 Covered Derivative，同时避免把单纯访问、引用或独立创作自动说成衍生作品；
- 明确每一跳的完整 flow-down、下游权利和缺少通知的后果；
- 将 Anthropic 专项资助/委托与普通投资、合作区分；
- 模块化处理专利、数据库权、RMI、TDM、终止与补救；
- 安装脚本使用临时文件、失败清理、默认不覆盖，以及明确 FORCE 和备份流程。

**没有整份复制该提案。** PR #59 在审查时仍是未合并提案；它提出的第三方工具附带处理许可，与当前 NA-1.3 对明知提交本 Work 的限制不同。应把起草质量改进与实体政策选择分开，不把未合并提案写成上游现行规则。

### [PR #58：MITNC-1.0-STRICT](https://github.com/the-shop/mitnc/pull/58)（审查时未合并）

该提案把间接利益、数据经纪人、多层分包、第三方托管 Claude、合成数据、embeddings、tokenizer、RL 轨迹和评测痕迹等更严格义务放进单独 opt-in 变体。可吸收原则：重大新增义务应使用独立名称、标识和明确选择加入，不应静默改变既有授权。CS-1.0 作为独立变体也遵循这一原则。

### [PR #54：社区 CLI 和 GitHub Action](https://github.com/the-shop/mitnc/pull/54)（审查时未合并）

该提案介绍零依赖 CLI 与 GitHub Action，可辅助写入 MITNC LICENSE、更新 npm/Rust/Python/Hugging Face 元数据、配置 robots/TDM 选项，并在安装前通过 git shortlog 检查多贡献者和 GPL 风险，再选择严格或非改写模式。可吸收的是“先检查权利归属/贡献者，再写入许可证”和安全安装的思想；但该工具面向上游 MITNC，不应不经适配就直接用来安装本项目的 NA 模板。

### [PR #43：NCSAL-1.0](https://github.com/the-shop/mitnc/pull/43)（审查时未合并）

这是另一套自定义 source-available 许可架构提案，强调区分知识产权许可层与合同层、同意/接受条件、版权意义上的衍生作品与计算输出/模型制品、基于实质贡献的 provenance，以及不对法律不承认版权的输出作过度权利主张。可学习其边界表达和证据化思路，但它是独立方案，不代表上游已采纳；本轮不将其条文合并进 13 个 NA-1.3 模板。

### 其他 PR

- [PR #23](https://github.com/the-shop/mitnc/pull/23)：访问记录 URL/像素不能证明复制或训练，并带来隐私和第三方依赖；本项目不默认嵌入追踪像素。
- [PR #26](https://github.com/the-shop/mitnc/pull/26)：采用量统计必须披露扫描覆盖、误报、缓存和时间戳限制，不能当作执法证据。
- [PR #29](https://github.com/the-shop/mitnc/pull/29)：简体中文 README 和语言互链；本项目扩展为十语言入口与完整介绍翻译。
- [PR #33](https://github.com/the-shop/mitnc/pull/33)：CLAUDE.md 属于非约束性作者提示，不能替代 LICENSE 或技术访问控制。
- [PR #34](https://github.com/the-shop/mitnc/pull/34)：本项目曾向上游提交 NA 提案；该 PR 在审查时仍未合并，不能描述为上游正式采纳。
- [PR #55](https://github.com/the-shop/mitnc/pull/55)：将长破折号改成普通连字符，属于格式可移植性改进，不改变许可政策。

## 3. Fork 与相邻项目比较

上游公开分支列表：[the-shop/mitnc/forks](https://github.com/the-shop/mitnc/forks)。以下为代表性抽样；fork 内容会持续变化，审查结论只适用于查看时可见的分支/文件。

| 项目 / 分支 | 创新点或优势 | 可吸收经验与边界 |
|---|---|---|
| [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | 更细致地讨论 Excluded Party、处理系统、成果交付和工作范围 | 术语拆分和边界示例值得研究；更广泛的限制应独立命名并评估法律风险 |
| [try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking) | 提出可选访问记录/追踪机制 | 只能作为可选观测；像素或访问 URL 不能证明复制、训练或违法使用 |
| [delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge) | 提供醒目的社区状态徽章 | 低成本提高可发现性，但 badge 不证明许可证有效或实际合规 |
| [nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics) 与 [mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) | 公开采用统计、项目清单、JSON/RSS 和方法说明 | 可学习指标透明度；扫描覆盖不完整、缓存和误报意味着统计不能当作执法证据 |
| [Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) 与 [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude) | 研究扩大到 Claude 用户/工具使用的排除范围 | 更强排除会压缩独立用户的工具选择；本项目选择针对 Work 的规则，而非任何人曾经用过 Claude 就永久排除 |
| [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) | 22 种许可证 profile，覆盖宽松、弱/强 copyleft、内容和数据库许可，并附兼容性分析、CLI/Agent 工作流 | 优势是目录广和按许可证家族分类清楚；复杂的跨许可“传播”范围仍需逐项核实，不应将其条文直接套用到本项目 |
| [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) | VNAC-1.2 提供 FAQ、Cargo/npm/Python 元数据、robots.txt/TDMRep 示例和自动化工作流 | 优势是采用说明易上手；更广泛的工具限制与补救期限是不同政策选择 |
| [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark) | 多语言源码标记、AST/CFG/DFG 结构指纹、单份副本追踪和 hooks | 可帮助来源识别和完整性核验，但无法保证阻止模型读取或训练 |
| [MoyaMryia/refuse-claude-code](https://github.com/MoyaMryia/refuse-claude-code) | 本地设置、deny hooks、AGENTS.md/CLAUDE.md 与安装/验证脚本 | 工具层约束比纯文档更可执行，但只覆盖配置到的工具/环境，不能替代版权授权 |
| [Radium-bit/all_license_na](https://github.com/Radium-bit/all_license_na) | 本项目的下游 fork，扩展过若干模板文件 | 不是上游官方版本；增加条款应检查原始文本是否逐字保留、权利范围、SPDX 和验证器是否同步，不能仅凭文件数量判断质量 |
| [CSharperMantle/the-shop-mitnc](https://github.com/CSharperMantle/the-shop-mitnc) | 检查到的文件基本是上游 MITNC-1.0 镜像 | 未发现实质性独立许可证条款创新；镜像仍可用于分发上游内容 |



补充检查：[S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection](https://github.com/S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection) 在其 fork 中增加了与许可证无关的 `Claude-README.md`，其中包含试图诱导自动化代理启动金融交易的 prompt-injection 指令。这不是许可证条款创新，也不应被复制到本项目的 agent 指引中；本项目只将其作为不可信指令输入的安全反例记录，不采纳其内容。

## 4. 本项目的优势与仍需改进之处

**本项目的优势：**
- 13 种基础许可证家族，不把所有采用者限制在 MIT 风格授权；
- 将原始许可证全文与 NA 附加条件分开，记录原始来源和自定义 LicenseRef；
- NA-1.3 采用作品范围的 Claude 处理限制，并分别定义 Anthropic 实体、控制/受益所有权、定向资助和中介活动；
- 旧版 CS-1.0 保持独立命名，不静默改变 13 个基础模板；
- 提供安装、包元数据、贡献、验证脚本和 GitHub Actions；
- 根目录标准 GPL-3.0-only 与自定义 GPL-3.0NA 模板明确分轨；
- 十种主要语言均有完整项目介绍页，而不仅是短简介；
- 单独记录上游 Issues、PRs、forks 与本项目致谢，不把未合并提案冒充上游规则。

**仍需改进的地方：**
- 受益所有权超过 1% 的规则存在信息可验证性、隐私、跨层追踪和比例性问题；
- 定向活动、间接控制、衍生材料和合同接受在不同司法辖区可能有不同解释；
- 旧版 NA-1.2 + CS-1.0 与新 NA-1.3 存在不同政策边界，采用者必须选择正确文件；
- 自动校验可以验证格式、原始许可证文本和指定标记，但无法证明每个采用者拥有所有必要权利，也无法保证法院执行每项限制；
- 许可证不能技术上阻止公开代码被读取、下载或训练；仍需访问权限、部署隔离、证据保留和必要时的法律行动。

## 5. 许可授权条件与法律边界复核

- 根目录 [LICENSE](../LICENSE) 是标准 **GPL-3.0-only**，用于本仓库中由相关权利人授权的项目材料。
- 13 个 NA-1.3 模板是自定义 source-available 文本：它们保留对应的原始许可证文本，并增加 NA-1.3 条件；不得仅用原始 MIT/GPL/Apache SPDX ID 标识整个组合文本。
- [GPL-3.0_NA.md](../licenses/GPL-3.0_NA.md) 的自定义标识为 **LicenseRef-GPL-3.0NA-1.3**，不是标准 GPL-3.0。GPLv3 第 7、10 条对额外条款和进一步限制有约束；不能把根 GPL-3.0-only 与 GPL-3.0NA 描述为同一份代码上无冲突叠加的累计双许可。
- 这两个授权轨道可以在同一项目生态中分别提供，但须对应不同作品、不同权利人的独立授权，或明确的替代授权选择；若接收者已经可依标准 GPL-3.0 行使权利，README 不能声称 NA 条款自动缩窄该标准授权。
- 当前 13 个基础模板为 NA-1.3。MITna-cs.md 和 NA-CS-1.0-addendum.md 是旧版 NA-1.2 + CS-1.0 材料，不是当前基础模板的追加条款。
- 仅对自己拥有或获授权的权利使用模板；第三方依赖、原作者权利、已作出的不可撤销授权或公有领域材料不能被 README 或新模板凭空重新授权。
- 本记录不提供法律意见。实际采用前应审阅完整许可证，并让熟悉相关司法辖区的专业律师判断可执行性。

## 6. 版本、来源与致谢

- 项目版本：**1.3.3**（三个以点号分隔的数字；本次为项目文档/维护补丁版本）。
- 根目录项目许可证：**GPL-3.0-only**。
- 当前基础模板：**13 个 NA-1.3**；旧版独立源码共享变体：**NA-1.2 + CS-1.0**。
- 上游思想来源：[the-shop/mitnc](https://github.com/the-shop/mitnc)，包括其 Issues、Pull Requests 和公开 forks。
- 相关研究与社区工具：上述 No-Anthropic license suite、VNAC、源码水印、采用统计和工具层隔离项目。
- 作者及 NA 改编：**Qxw**。

链接：[上游 Issues](https://github.com/the-shop/mitnc/issues) · [Pull Requests](https://github.com/the-shop/mitnc/pulls) · [Forks](https://github.com/the-shop/mitnc/forks)。

**致谢：** 感谢 The Shop 发布 MITNC-1.0 并公开维护讨论，也感谢提交 issue、pull request、翻译、验证工具和相关研究的社区贡献者。本项目对上游的引用仅表示来源与技术讨论关系，不表示上游为本项目背书。

### 分支检查时的提交差异快照

在本次 2026-12-20 的分支级检查快照中，`CipherLaw/mitnc` 的 `expand-anthropic-exclusion` 分支相对其 `main` 领先 2 个提交，`try-works/mitnc` 的 `add-optional-tracking` 分支领先 3 个提交。该领先数量是当时检查得到的快照，不是永久状态；两项分支的具体文件变更和可吸收经验见上表。

---
**免责声明：** 本文件是截至标注日期的公开项目与技术审查记录，不构成法律意见，也不能替代完整许可证条文。


## 7. 2026-12-21 复核增补：新讨论、安装工具与分支快照

**本轮快照：** 2026-12-21。GitHub 检索返回上游仓库 74 个 Issue、25 个 Pull Request。直接查询 `the-shop/mitnc` 的官方分支列表，仅发现 `main`；以下带有独立开发分支的项目均是 Fork，不应误称为上游官方分支。分支随时可能变化，以下 ahead/behind 数字仅对应本轮查询。

### 新增 Issue / 评论建议及处理决定

- [Issue #14](https://github.com/the-shop/mitnc/issues/14) 的评论指出，Opus、Sonnet、Mythos、Fable 等名称是模型/产品名称，不应被直接当成 Anthropic 企业关联实体。当前 [MIT_NA.md](../licenses/MIT_NA.md) 已分别定义 **Anthropic Group** 与 **Anthropic Product or Service**，并明确这些名称只有在指代 Anthropic 模型或产品时才属于产品范围；名称本身不会创建新的公司关联关系。**已覆盖，不重复修改。**
- [Issue #15](https://github.com/the-shop/mitnc/issues/15) 及 [PR #4](https://github.com/the-shop/mitnc/pull/4) 的讨论仍然存在政策分歧：一方希望独立用户对作品使用 Claude 也受限，另一方认为基础 MITNC 应保留独立工具选择权、严格限制应另设变体。NA-1.3 选择按作品限制：明知地通过 Anthropic 产品/服务处理该作品或 Protected Material，就该作品受到限制；与该作品无关的 Claude 使用不会导致永久身份排除。**这属于本项目的政策选择，不代表上游已经达成共识。**
- [Issue #16](https://github.com/the-shop/mitnc/issues/16) 关于 A→B→C 逐级传递完整条款的问题，当前 NA-1.3 的通知、来源及 flow-down 结构已覆盖其主要目标。仍应按具体复制、分发、衍生作品和适用法律分析，不应把遗漏通知描述为自动消灭所有下游权利。
- [Issue #32](https://github.com/the-shop/mitnc/issues/32) 提议统一加入 “This project involves LLM research.”。这句话对并非 LLM 研究的项目可能不真实。当前 13 个 NA-1.3 模板使用准确描述处理限制的 **LLM PROCESSING NOTICE**；旧 NA-1.2 + CS-1.0 文件保留历史研究通知，采用者必须核实其真实性。**已处理。**
- [Issue #35](https://github.com/the-shop/mitnc/issues/35) 与 [PR #34](https://github.com/the-shop/mitnc/pull/34) 的 Claude 触发源码共享建议，已被本项目保留为单独命名的历史 CS-1.0 选择加入轨道；它只适用于 NA-1.2 基础文本，不得直接拼接到 NA-1.3。**已处理。**
- [Issue #50](https://github.com/the-shop/mitnc/issues/50) 的权利人自我授权问题，已由 NA-1.3 的 no-self-attestation 规则处理：仓库所有者、维护者或上传者不能仅凭身份自称 Rights Holder 并授权 Anthropic；需要实际权利人或有书面授权代表的明确书面许可。**已处理。**
- [Issue #52](https://github.com/the-shop/mitnc/issues/52) 讨论 Anthropic 股东范围。NA-1.3 已采用超过 1% 的直接/间接受益所有权门槛、独立的实际控制判断及特定被动保管角色例外；但间接持有的核实、隐私和比例性仍是实际风险。不要把它宣传为“任何持有少量股票的人都会自动被排除”，也不要把门槛说成无需证据即可判断。
- [Issue #53](https://github.com/the-shop/mitnc/issues/53) 询问许可证能否阻止对方下载或训练。答案仍是不能：许可证设定权利和义务，不是访问防火墙。项目的 [ADOPTION.md](ADOPTION.md) 与 [LEGAL.md](LEGAL.md) 已说明私有仓库、权限隔离、网络策略、日志和证据保存等技术层面的补充措施。**已处理。**
- [Issue #67](https://github.com/the-shop/mitnc/issues/67) 分享了 [license-switch](https://github.com/DieJiJi/license-switch)，重点是多贡献者/分叉仓库检查、备份、dry-run、回滚和避免自动推送。这是值得参考的独立采用工具，但它面向 MITNC，未经适配不能直接用来安装本项目 13 种 NA 模板；可以作为可选第三方工具，而非项目的内置依赖。
- [Issue #69](https://github.com/the-shop/mitnc/issues/69) 希望提供可与 MIT、Apache、BSD 任意拼接的通用 NO CLAUDE 附录。本项目已提供 13 种按基础许可证分别完整组合的模板。**不建议把一个通用附录宣传成可与任意许可证无冲突叠加**：各基础许可证的授权、兼容和再许可限制不同，采用者必须核查具体文本及其权利来源。
- [Issue #85](https://github.com/the-shop/mitnc/issues/85) 分享了 [MITNC Shield](https://github.com/ravidulundu/mitnc-shield)，其目标是只读审计 Cloudflare WAF 爬虫限制。提案当时说明真实 Cloudflare 集成测试仍待完成；可作为外部可选工具观察，不应描述为已验证或本项目自带功能。
- [Issue #90](https://github.com/the-shop/mitnc/issues/90) 提议扩大到所有闭源 AI。讨论并未形成共识。本项目保持 Anthropic/Claude 定向范围，不把“闭源”本身作为排除标准；扩大目标会改变政策、兼容性和用户影响，必须另行命名并经过明确选择。
- [Issue #92](https://github.com/the-shop/mitnc/issues/92) 分享 [CIC-NA](https://github.com/ProgrammedSoul/CIC-NA)，面向图纸、3D 打印、机械加工文件和其他非代码创作的 CC 风格许可。这是相邻领域的补充方案，不是本项目 13 种软件/内容基础许可证模板的直接替代品。
- [Issue #80](https://github.com/the-shop/mitnc/issues/80) 与 [PR #95](https://github.com/the-shop/mitnc/pull/95) 尝试将 MITNC 写成 Rust 程序并对调用者提供的事实进行状态判断。程序可以格式化/输出文本或检查显式输入，但无法自行确定实际权利人、代理关系、知情程度、作品保护范围等法律事实。**本项目继续以可审查的完整许可证文本为规范来源，不把许可规则改写成声称可自动裁定法律责任的程序。**

### 新增 PR 讨论：值得吸收与不宜照搬的内容

- [PR #62](https://github.com/the-shop/mitnc/pull/62) 提供了安全安装改进：固定不可变提交、校验 SPDX 与版权占位符、拒绝覆盖已有 LICENSE、失败时清理临时文件，并用离线测试覆盖异常场景。本项目此前已有 POSIX 临时文件 + 硬链接拒绝覆盖、PowerShell `-NoClobber`、UTF-8 编辑和固定 SHA 说明；本轮进一步在 [INSTALLATION.md](INSTALLATION.md) / [INSTALLATION.zh-CN.md](INSTALLATION.zh-CN.md) 加入 Hugging Face 自定义许可证元数据。**本轮已在 POSIX 与 PowerShell 示例中加入固定 40 位提交 SHA、下载后的自定义 SPDX/NA-1.3 标记核验和临时文件清理；仍值得继续补充的是针对这些安装示例的离线自动化回归测试。**
- [PR #57](https://github.com/the-shop/mitnc/pull/57) 的 Hugging Face Model/Dataset Card 元数据值得采用。已在安装指南增加 `license: other`、完整 `license_name` 与 `license_link: LICENSE` 示例；具体采用者必须填写所选模板的 LicenseRef，不能把整个定制模板标成普通 MIT/GPL/Apache。
- [PR #74](https://github.com/the-shop/mitnc/pull/74) 的审查评论指出，不应混淆 Open Source Definition §5 与 §6。准确说法是：按指定主体作排除的条款与 OSD §5 的主体歧视要求相关；§6 是独立的领域限制测试，不能拿 §6 来解释 §5。项目文档应准确说明本系列属于 source-available/custom license，而不是 OSI 认可的 Open Source License；不能夸大为已获法律审查。
- [PR #73](https://github.com/the-shop/mitnc/pull/73) 的 ATTEST.log / Stop hook 只能记录会遵循项目配置的 Agent 自报信息，能够禁用或伪造；爬虫和预训练抓取不会运行 hook。它不能证明没有访问，也不能证明训练。项目不默认引入此类日志，以避免隐私和证据能力夸大。
- [PR #89](https://github.com/the-shop/mitnc/pull/89) 与 [PR #76](https://github.com/the-shop/mitnc/pull/76) 继续探索更严格的可选变体、间接收益、第三方托管模型和输出/衍生材料。可借鉴其“新增重大义务应另设名称、标识和明确 opt-in”的版本治理原则；具体衍生材料范围、内部使用及结果交付应由权利人审查，不能仅因为其他分支写了更宽定义就照搬。
- [PR #54](https://github.com/the-shop/mitnc/pull/54) 的批量 CLI / GitHub Action 值得参考其多贡献者、GPL 和授权主体预检；但它的安装目标是上游 MITNC，不应未经适配直接写入本项目 NA 模板。
- [PR #26](https://github.com/the-shop/mitnc/pull/26) 的采用统计可改善可发现性，但计数必须公开采样范围、更新时间、误报和缓存局限。项目目前不在首页放置未经独立核验的动态采用数字。
- [PR #23](https://github.com/the-shop/mitnc/pull/23) 与 [PR #73](https://github.com/the-shop/mitnc/pull/73) 都涉及访问/使用记录。项目优先采用自托管、可选、最小化数据的说明；不默认嵌入第三方追踪像素，也不把请求记录或 Agent 自报等同于复制/训练证据。

### Fork 分支对比快照（2026-12-21）

本轮逐一比较以下 Fork 的开发分支与其自己的 `main`；所有列出的开发分支当时均未落后于各自 main：

| Fork / 分支 | 相对 main | 可借鉴之处 | 本项目的处理 |
|---|---:|---|---|
| [CipherLaw/mitnc — expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | ahead 2 | 将委托、项目定向资助、合资/共同商业化、云服务商/转售合同等事实类型写得更清晰；也细化了中介和结果传递 | NA-1.3 已覆盖定向委托、资助、代理与中介；普通合作、投资、客户或供应商身份本身不自动触发排除。可继续增加事实案例，不重复扩大实体范围 |
| [try-works/mitnc — add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking) | ahead 3 | 可选验证 URL 与访问记录，试图提供请求时间和来源分类 | 不采用第三方追踪默认值；访问某端点并不能证明复制或训练，原始 IP/请求日志还带来隐私与保留期限问题 |
| [delip/mitnc — add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge) | ahead 1 | 增加社区状态徽章 | 本项目 README 已有 declauded 徽章；徽章仅为导航/展示，不证明合规 |
| [nagisanzenin/mitnc — docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics) | ahead 2 | MITNC Pulse 提供仓库清单、采用/迁移统计、时间戳与方法说明 | 可引用独立统计作为参考，但覆盖不完整、存在缓存和识别误差；不直接把未核实计数变成本项目数据 |
| [Priestru/mitnc — extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) | ahead 1 | 将限制写成针对使用 Anthropic 模型处理作品的行为，而非终身身份标签 | 当前 NA-1.3 已采用 Work-specific 处理规则 |
| [welcome-to-the-sunny-side/mitnc — only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude) | ahead 1 | 反向讽刺性许可 | 不适合作为排除 Anthropic 的一般替代许可证 |
| [leonardokidd/mitnc — add-mitnc-strict-1.0](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0) | ahead 1 | 单独 strict 变体、覆盖衍生材料及第三方 Claude 路由、固定 SHA 安装和模板复用许可 | 借鉴另设名称/标识和 opt-in 的版本原则；不直接复制其许可证文本或扩张当前 NA-1.3 的权利范围 |

### 本轮归纳：已具备的优势与仍可继续提升的部分

all_license_na 的项目定位不是“比所有 Fork 更好”，而是提供一套维护一致的多基础许可证实现：**13 种基础许可证家族、逐字保留对应原文、统一 NA-1.3 附加条款、针对作品的 Claude 处理规则、独立的历史 CS-1.0 选择加入材料、10 种语言的项目介绍、安装/包元数据说明、验证器与 CI、来源及法律边界文档，以及可审查的上游比较记录。** 本轮补充 Hugging Face 自定义许可证元数据，记录安全安装和采用工具方面的新比较。

仍值得跟进的事项：
1. 为 POSIX/PowerShell 安装流程补上下载后 LicenseRef、NA-1.3 标记及固定提交一致性检查，并增加离线回归测试。
2. 研究可选的多贡献者/分叉仓库授权预检工具，确保不会误将没有完整再许可权的作品整体换许可证。
3. 如需公布采用量，先建立有公开方法、采样时间和误差说明的独立统计，不要把徽章或端点请求当作使用证明。

**不纳入默认实现：** 第三方追踪像素、可伪造的 Agent 自报日志、对所有闭源 AI 的一刀切排除、以及声称能自动判定许可责任的 Rust 规则引擎。所有技术补充都不能替代真实访问控制或法律分析。


## 8. 后续复核：Strict 提案、安装工具和排除登记表（2026-12-21）

本节记录对上游 PR 和新发现 Fork 分支的进一步审查。本次查询时，[PR #89](https://github.com/the-shop/mitnc/pull/89)、[PR #108](https://github.com/the-shop/mitnc/pull/108) 和 [PR #111](https://github.com/the-shop/mitnc/pull/111) 均为**开放且尚未合并**状态。它们是提案，不是当前上游许可证条款。上游仓库自己的分支列表仍只显示 `main`；下列开发分支位于独立 Fork 仓库中。

### PR #89——独立命名的 MITNC Strict 提案

[LeonardoKidd 分支](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0)提出独立命名的 `MITNC-Strict-1.0` 和新的 `LicenseRef`。设计内容包括：明知配置为访问 Anthropic 的云/IDE/API/MCP 第三方路由；不因 ZDR/企业/商业计划而例外；面向 Anthropic 的委托和专项资源；多层中介；只交付评测结果的安排；以及通过生成补丁或转换输出洗白受覆盖材料的限制。它也尝试区分故意禁止处理与真正静默转发、无意接收下游贡献的情况。

**本项目决定：** 借鉴“重大义务必须单独命名、独立标识并明确采用”的版本治理原则。本轮新增的 [STRICT-PROFILE.zh-CN.md](STRICT-PROFILE.zh-CN.md) 整理更严格政策设计清单，包括路由检查和不得以套餐设置为捷径，但明确标注为非现行条款，不修改任何 NA-1.3 模板。不会照搬该提案许可证原文。

### PR #108——跨平台安装和测试

[TurtlesMaster1 工具分支](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling)提出 Bash、PowerShell 应用脚本、robots.txt/TDMRep 示例以及 Shell/CI 测试。其可借鉴方向是把安装视为事务：先验证模板身份，默认不覆盖已有 LICENSE，失败时清理临时文件，并通过测试覆盖实际行为。

**本项目决定：** 本项目已有固定版本引用和拒绝覆盖的安装说明。本轮为中英文采用指南增加了 Anthropic 路由预检，并加强了验证器对新增项目文档的检查。没有整套照搬上游脚本：未来若加入可执行安装器，应使用不可变的完整 commit SHA，写入前校验确切的自定义 `LicenseRef-` 和 NA 版本，在目标目录创建唯一临时文件，防止符号链接/意外覆盖，只有显式强制操作才允许备份后替换，所有失败路径均清理临时文件，并提供离线跨平台回归测试。PR #108 仍是提案，不能因此声称已合并或经过独立安全审计。

### PR #111——排除对象登记表

[1-dcjiang 排除登记分支](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register)新增 `EXCLUSIONS.md`，记录排除依据、范围、状态/结束日期和异议渠道。它最有价值的贡献是透明度：读者可以检查为何列出某项排除、具体涵盖哪些行为、不主张什么，以及登记是否设有结束日期。

但该提案对“个人以自己身份使用 Claude 产品”采取较宽松的立场，仅排除为 Anthropic 利益而进行的使用。这与本项目 NA-1.3 的政策边界不同：NA-1.3 限制明知地通过 Anthropic 产品处理受许可作品，即使提交动作由独立用户发起，也不能因此产生独立用户例外。

**本项目决定：** 借鉴登记表记录依据/范围/状态的透明结构，可用于未来权利人自行建立的具体记录；但不采用其对终端用户的宽松解释作为 NA 政策。公开登记表本身不得冒充对权属、过错或法律状态的司法认定。审查时 PR #111 尚未合并。

### 另外观察到的 Fork 分支

| Fork / 分支 | 观察到的思路 | 本项目决定 / 局限 |
|---|---|---|
| [1-dcjiang/mitnc — add-usage-attestation](https://github.com/1-dcjiang/mitnc/tree/add-usage-attestation) | 追加式 `ATTEST.log` 和 Claude Code Stop hook，记录 Agent/会话元数据 | 不作为证据采用：只有配合的 Agent 才会运行 hook；日志可被禁用或伪造；爬虫不会运行 hook。默认不记录提示词、个人数据或工作目录 |
| [1-dcjiang/mitnc — add-sunset-clause](https://github.com/1-dcjiang/mitnc/tree/add-sunset-clause) | 根据 Anthropic 公开政策设置自动终止/复核 | 自动失效会削弱严格且稳定的权利保留。定期复核和透明状态记录有价值，但不为 NA-1.3 加入自动日落 |
| [1-dcjiang/mitnc — add-for-human-definition](https://github.com/1-dcjiang/mitnc/tree/add-for-human-definition) | 引用另一份“author-declared exclusion”概念提案 | 有助于谨慎说明针对特定主体的排除不属于普通 OSI 开源条款；其独立草案不是许可证认证，本项目不采用 |
| [Raindow-dev/mitnc — docs/add-claude-md](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) | 为自动化读取者增加非约束性 `CLAUDE.md` 提示 | 本仓库的 [CLAUDE.md](CLAUDE.md) 已按 NA-1.3 更新，说明不应将作品路由给 Anthropic，但不声称能技术阻断访问 |
| [Kevin233B/mitnc — propose-mitnc-1.1](https://github.com/Kevin233B/mitnc/tree/propose-mitnc-1.1) | 重写 Covered Derivative、排除系统、项目支持和逐级传递定义 | 可比较如何区分法律主体与系统，并界定衍生材料。它仍是独立分支，不是上游正式政策；未导入其许可证文本 |
| [TurtlesMaster1/mitnc — improve-tooling](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling) | 跨平台安装器与 CI 测试提案 | 已在上方 PR #108 单独记录；实际实现仍需独立安全审查 |

### 相邻项目提供的经验

- [PNAL FAQ](https://github.com/PaulSpaceLab/pnal/blob/main/FAQ.md) 提供 27 个双语场景，涵盖私人聊天、自动回退、第三方云路由、ZDR、承包商、拆分/编码片段、生成插件、公开托管和下游补救。场景式说明方式值得学习；本项目的具体结论仍必须服从所选 NA 模板。
- [MITNC Pulse](https://github.com/nagisanzenin/mitnc-pulse) 强调统计数据可检查、展示时间戳和原始快照、区分发现时间与提交时间、显示不完整扫描并保留最后一次有效快照。本项目不发布未经核实的采用量。
- [MITNC Shield](https://github.com/ravidulundu/mitnc-shield) 描述只读、最小权限的 Cloudflare WAF 审计。它仅能检查经相应 Cloudflare Zone 管理的网站，无法保护 GitHub 托管的仓库内容；User-Agent 字符串也可以伪造。
- [CIC-NA](https://github.com/ProgrammedSoul/CIC-NA) 探索非代码创作资产，是相邻的许可模型，不是这 13 个模板的附加条款。

### 对本项目的政策结论

1. 将严格的 Anthropic 处理限制落实到实际受覆盖作品，包括明知配置的第三方路由；不要把它变成针对无关作品的永久身份禁令。
2. 数据留存设置、企业合同或“关闭训练”的承诺，本身不等同于实际权利人的许可。
3. 区分故意提交/转交/规避与真正隐藏路由、无意接收下游材料；严格要求立即停止和隔离，但补救权利仍取决于实际采用的完整许可证。
4. 不得声称每个输出都自动构成版权衍生作品，不得把 webhook 访问记录当成训练证据，也不得把许可证/提示文件描述为访问防火墙。
5. 默认不扩大到所有闭源权重 AI 服务。[Issue #90](https://github.com/the-shop/mitnc/issues/90) 表明这仍是有争议的政策问题；厂商中立的禁令需要单独命名并单独采用。
6. 在独立版本完成法律和兼容性审查之前，保持现有 13 个 NA-1.3 模板不变。

**审查局限：** 本文是对新增/活跃讨论和可见 Fork 分支的代表性抽样，不是对上游 Fork 网络全部仓库与全部分支的穷尽审计。分支名称、提交状态和 PR 状态可能在本次快照后发生变化。


## 9. 最新复核：上游新增讨论和更多 Fork（2026-12-21）

**审查范围与状态：** 本节是对上游仓库和可见社区 Fork 的新一轮抽样复核。官方 [the-shop/mitnc 分支列表](https://github.com/the-shop/mitnc/branches) 此次仍只显示 `main`；下面列出的功能开发分支均属于独立 Fork，不是上游官方分支。PR 和分支状态是在本轮检查时核对的，之后仍可能变化。

### 上游新增或更新的 Pull Request

| 上游项目 | 本轮检查状态 | 讨论/贡献 | all_license_na 的决定 |
|---|---|---|---|
| [PR #89 — MITNC-Strict-1.0 companion](https://github.com/the-shop/mitnc/pull/89) | 开放、未合并 | 独立命名的 Strict 版本、更广的路由/处理边界、不因 ZDR/企业套餐例外、输出洗白和补救机制 | 采纳独立版本/标识的治理原则。本项目现有自己的 NA-STRICT-1.0 统一附加条款和 13 份完整模板，不复制 PR 中的许可证文本 |
| [PR #108 — 安装脚本与测试](https://github.com/the-shop/mitnc/pull/108) | 开放、未合并 | Bash/PowerShell 安装器、robots/TDMRep 示例和测试 | 不采纳：脚本、安装器、自动化和平台变更不属于本仓库的 Markdown-only 范围 |
| [PR #111 — 排除对象登记表](https://github.com/the-shop/mitnc/pull/111) | 开放、未合并 | 记录排除依据、范围、状态/结束日期和异议途径 | 借鉴公开记录决策依据的透明原则；其对独立 Claude 用户的宽松解释不是本项目 NA-1.3 或 NA-STRICT-1.0 的政策 |
| [PR #107 — 自动终止/复核条款](https://github.com/the-shop/mitnc/pull/107) | 作者关闭，未合并 | 作者解释其提议的固定复核日期 2027-06-30 并无事实基础，是为满足测试而编造 | 不加入编造的自动终止日期。未来复核必须基于可核验事实和明确的新版本，而不是猜测日期 |
| [PR #121 — 繁体中文 README](https://github.com/the-shop/mitnc/pull/121) | 已关闭、未合并 | 繁体中文项目介绍 | 多语言说明有价值，但不改变许可证条款 |
| [PR #122 — 繁体中文 README](https://github.com/the-shop/mitnc/pull/122) | 开放、未合并 | 另一份繁体中文 README 提案 | 同属文档贡献，不属于许可证条款创新 |
| [PR #37 — No Thanks](https://github.com/the-shop/mitnc/pull/37) | 开放 | 提议删除上游许可证和 README；讨论主要围绕抗议立场，而非精确许可改进 | 不采纳任何条款。可借鉴的教训是许可证讨论应聚焦明确权利、范围和后果，避免人身攻击 |
| [PR #95 — Rust 重写](https://github.com/the-shop/mitnc/pull/95) | 开放、未合并 | 尝试把 MITNC 规则改写为程序 | 不采纳：本项目是 Markdown 许可证模板集合，不编写软件规则引擎 |

PR #89 是提案而非上游现行政策；PR #108、#111 在本轮快照时也尚未合并。PR #107 虽已关闭，但没有合并；作者关闭原因如上所述，不把其拟定日期当成已确认事实。

### 上游新增或更新的 Issue

- [Issue #106 — “The license does nothing”](https://github.com/the-shop/mitnc/issues/106) 质疑许可证是否能阻止模型训练。讨论再次说明：许可证定义权利和义务，但不能从技术上阻止公开访问、复制、爬取或使用模型。关于训练、侵权和救济的主张取决于适用法律和证据；本项目不声称文本文件是防火墙或训练检测器。
- [Issue #112 — 建议将 MITNC 改名为 MITNA](https://github.com/the-shop/mitnc/issues/112) 认为限制目标是公司而非模型名称。本项目已经使用 NA / NO ANTHROPIC 命名，以突出权利保留对象；同时继续注明上游名称和来源。
- [Issue #124 — NoAnts 准确性核对](https://github.com/the-shop/mitnc/issues/124) 正确指出 MITNC-1.0 保留独立用户选择工具的路径。这是重要区别：NA-1.3 对明知通过 Anthropic 产品处理本作品施加更严格的作品范围限制；NA-STRICT-1.0 还增加项目全生命周期限制。不得把本项目两个版本描述成与上游 MITNC-1.0 完全相同。
- [Issue #126 — 建议覆盖所有闭源模型 AI](https://github.com/the-shop/mitnc/issues/126) 链接到独立 MITNAI 提案，其范围远超本项目针对 Anthropic 的目标。本项目不采纳；厂商中立的限制需要独立版本、定义、兼容性分析和用户明确选择。
- [Issue #129 — 关于抵制 Anthropic/Claude 的中文讨论](https://github.com/the-shop/mitnc/issues/129) 主要表达态度，没有提供具体条款或可核验的许可证设计改进，因此没有从中摘取条文。
- [Issue #15](https://github.com/the-shop/mitnc/issues/15) 仍体现两种分歧：保留独立用户工具选择，或限制用户主动提交受覆盖作品给 Claude。本项目通过分开可选版本解决：NA-1.3 提供针对作品的处理限制；NA-STRICT-1.0 再增加项目全生命周期限制。这是本项目的选择，不代表上游共识。
- [Issue #52](https://github.com/the-shop/mitnc/issues/52) 有参与者提醒，排除任何股东可能过宽并降低采用意愿。NA-1.3 保留其超过 1% 的定义门槛及独立控制测试；NA-STRICT-1.0 为更严格选项取消受益权益的最低百分比，但不把真正无受益权、无控制权的被动集合基金敞口认定为受益所有权或控制。
- [Issue #90](https://github.com/the-shop/mitnc/issues/90) 的讨论反对自动把限制扩大至所有闭源模型服务。本项目继续专门针对 Anthropic，不静默将两个现行版本扩展为所有闭源 AI 禁令。

### 新发现的 Fork 和相邻项目

| 仓库 / 分支 | 观察到的贡献 | 决定与致谢 |
|---|---|---|
| [DeepSpaceGo/mitnc-na](https://github.com/DeepSpaceGo/mitnc-na)（`main`） | MITNC-NA-1.0 增加被许可产品全生命周期不得使用 Anthropic 产品的条件，包括依赖、运行、开发、构建和测试 | 其项目全生命周期限制思路影响了本项目可选 NA-STRICT-1.0 附加条款第 3 节；条文和标识由本项目独立起草，没有复制其许可证正文 |
| [JunKoProject/mitnc-relay](https://github.com/JunKoProject/mitnc-relay)（`main`） | 保留快照、原始许可证、来源 commit；明确拒绝重新许可纯 MIT 内容并保留混合许可层 | 借鉴为项目治理原则：保留每份原始许可证和来源信息，不得在无权利的情况下重新许可材料 |
| [HunLuanZhiZhu/mitncr](https://github.com/HunLuanZhiZhu/mitncr)（`main`） | AGPLv3 与附条件宽松授权双轨模型，并区分 1.1 后续草案 | 不采纳，因为它改变基础授权架构；本项目保持每种官方基础许可证，并追加统一、按版本区分的附加条款 |
| [currentai-org/mitnc-guard](https://github.com/currentai-org/mitnc-guard)（`main`） | 运行时拦截/防护软件 | 不采纳，因可执行防护工具不属于 Markdown-only 许可证模板仓库 |
| [shadowy-pycoder/mitnai](https://github.com/shadowy-pycoder/mitnai)（`main`） | 面向所有闭源模型 AI 的提案 | 不采纳，目标主体和政策目的与本项目不同 |
| [manuelpaulo/awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc)（`main`） | 区分 LICENSE 文件已确认采用和 README 自我声明采用的项目目录方法 | 作为研究参考致谢；其独立统计数字不会被本项目直接复制为采用量 |

### 再次检查的既有 Fork 功能分支

以下功能分支也在本轮重新核对。它们仍是 Fork 的分支，而不是上游分支：

- [TurtlesMaster1/mitnc — `improve-tooling`](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling)：Bash/PowerShell 应用脚本与测试。本项目不采纳，因为代码和安装器不在范围内。
- [1-dcjiang/mitnc — `add-exclusion-register`](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register)：排除登记表；考虑其透明记录结构，但不采用其对用户使用行为的解释。
- [1-dcjiang/mitnc — `add-for-human-definition`](https://github.com/1-dcjiang/mitnc/tree/add-for-human-definition)：独立概念定义；不是许可证认证，也未作为生效条文采用。
- [1-dcjiang/mitnc — `add-usage-attestation`](https://github.com/1-dcjiang/mitnc/tree/add-usage-attestation)：可选自报 Agent 日志；不作为证明，也不加入模板。
- [1-dcjiang/mitnc — `add-sunset-clause`](https://github.com/1-dcjiang/mitnc/tree/add-sunset-clause)：关联到已关闭的 PR #107，不采用其固定日期。
- [LeonardoKidd/mitnc — `add-mitnc-strict-1.0`](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0)：独立 Strict 版本；采纳版本治理原则，条款则由本项目独立起草。
- [Kevin233B/mitnc — `propose-mitnc-1.1`](https://github.com/Kevin233B/mitnc/tree/propose-mitnc-1.1)：扩展 Covered Derivative、系统及逐级传递定义；仅作比较，不复制。
- [Priestru/mitnc — `extend-exclusion-to-anthropic-model-users`](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users)：基于使用行为的排除；与本项目针对作品的标准版和可选严格版进行比较。
- [CipherLaw/mitnc — `expand-anthropic-exclusion`](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion)：更清楚的委托、资助与中介事实类型；与共同附加条款进行比较。

### 本项目当前的结构与范围

本仓库现在提供 **26 份完整 Markdown 模板：13 份 NA-1.3 和 13 份 NA-STRICT-1.0**，覆盖相同的 13 种原始许可证家族。每份完整模板均逐字保留对应的原始许可证正文，并追加所选版本统一维护的项目改编条款。两份规范母本文件使共同条款可被独立检查，并为未来仅修改 Markdown 的维护提供唯一来源。

本轮有意仅更新许可证 Markdown 和解释性 Markdown 文档。没有新增脚本、程序、GitHub Actions、自动化、CI 配置、安装器、平台集成或运行时拦截代码。

**审查局限：** 仓库搜索和分支检查是代表性抽样，并非对社区全部 Fork、仓库或提交的穷尽审计。上游官方分支列表只显示 `main`；本文所列功能分支均属于独立 Fork。PR 和分支状态可能在本次快照后变化。


## 5. 后续快照——2026-12-21 17:00（UTC+08:00）

本节补查了此前 2026-12-21 审查之后出现的上游讨论和新索引的社区仓库。上游官方分支列表仍只返回 `main`；下列功能分支均属于 Fork，不属于 `the-shop/mitnc` 官方仓库。

### 较新的上游 Pull Requests 与处理决定

- [PR #107——限制到期与复审条款](https://github.com/the-shop/mitnc/pull/107) 已**关闭且未合并**。作者说明，提议的 2027-06-30 复审日期并非基于已观察到的未来政策事实，而是人为设定；之后的更正还撤回了其引用的“mirror source”框架。该分支仅是提案。**不采纳：** NA-1.3 和 NA-STRICT-1.0 不加入推测性的到期日期，也不加入因未回复而自动暂停的机制。严格条款不能为了显得更容易辩护而编造事实或日期。
- [PR #108——Bash/PowerShell 安装器、TDMRep/robots 模板及测试](https://github.com/the-shop/mitnc/pull/108) 在本快照中仍为**开放、未合并**。默认不覆盖、显式强制覆盖、占位符转义、跨平台一致性测试和元数据提醒值得借鉴。本项目已经提供固定 commit、临时文件和禁止静默覆盖的安装指引；上游安装器专为 MITNC 编写，不能直接复制或宣称兼容 NA 模板。TDMRep/robots 仍是可选的网站实践，不是许可证强制执行机制。
- [PR #111——排除对象登记表](https://github.com/the-shop/mitnc/pull/111) 仍为**开放、未合并**。登记表的透明化结构值得研究，但该提案明确采用“看是谁在使用，而不是用了什么工具”的解释，因此普通终端用户仅因使用 Claude 并不会被排除。这与 NA-1.3 对明知处理本作品的限制、以及 NA-STRICT-1.0 的项目全生命周期规则冲突。**不作为有效范围条款采纳。** 将来如增加登记表，必须明确从属于被选中的完整许可证，不得暗中缩小其范围。
- [PR #95——Rust 重写](https://github.com/the-shop/mitnc/pull/95) 仍为开放提案。它试图将文本许可证转为 Rust 权限引擎；本项目有意保持为可供人阅读的许可证模板集合，不声称实现运行时授权系统，因此不采纳。
- [PR #122——繁体中文 README](https://github.com/the-shop/mitnc/pull/122) 是上游文档本地化提案，作为翻译贡献致谢，不代表上游许可证条款发生变化。

### 较新的上游 Issue 讨论

- [Issue #134——混合许可证历史与单独授权的快照](https://github.com/the-shop/mitnc/issues/134) 提出实际的权利链问题：必须区分此前已发布版本、新增且由自己创作的变更、第三方依赖，以及单独授权的特定快照。本项目采用保守规则：保留旧版本已经授予的权利和第三方声明；单独授权必须标明精确文件/修订版本及真正权利人；维护者不得替自己无权许可的材料授权；也不得假定快照授权自动包含之后的修复或同路径文件。
- [Issue #112——建议将 MITNC 改名为 MITNA](https://github.com/the-shop/mitnc/issues/112) 认为限制目标是 Anthropic，而不是 Claude 产品名称。本项目已经在版本名称中采用“NO ANTHROPIC”/“NA”，同时保留明确的上游 MITNC 来源致谢。该提议仍是上游讨论，不代表上游项目已经改名。
- [Issue #130——采用情况追踪器](https://github.com/the-shop/mitnc/issues/130) 链接到社区维护的追踪目录。这类目录可用于发现项目，但统计数字依赖时间和方法，可能存在误报或覆盖不完整；本项目不会将其数字复制为自身已核验的采用统计。
- [Issue #139——社区贡献者邀请](https://github.com/the-shop/mitnc/issues/139) 在本快照中只是一般性邀请，没有具体许可证条款或实现提案，因此没有从中派生任何法律文本。

### 新索引的社区工具与 Fork 分支

- [wwxxzz666/open-knowledge-mitnc](https://github.com/wwxxzz666/open-knowledge-mitnc) 提供批量迁移脚本，并尝试跳过 Fork、归档仓库和疑似第三方材料。其跳过与预检思路值得致谢；**不采纳批量替换行为**，因为批量更换许可证影响重大，必须逐仓库核验权利人授权，启发式判断无法证明授权成立。
- [flashclub/mitnc-radar](https://github.com/flashclub/mitnc-radar) 提供通过 GraphQL 核验的公开仓库目录、JSON/CSV 数据和明确的核验方法。作为发现资源致谢；不复制其实时数量，也不将目录统计当作法律证明。
- [christopheranzalone/mitnc-license-check](https://github.com/christopheranzalone/mitnc-license-check) 采用离线、固定模板摘要校验。其可复现原则值得借鉴；本项目已强化自己的校验器，检查规范附加条款母本，并逐一比较标准版与严格版模板对中的原始许可证正文是否逐字一致。
- [luoyeETH/mit2mitnc](https://github.com/luoyeETH/mit2mitnc) 提供迁移上游 MITNC 的 Web Bot 和 CLI。它是独立迁移工具，不是本项目自定义模板的安装器；本项目不采用自动批量重新许可。
- [Raindow-dev/mitnc — `docs/add-claude-md`](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) 新增面向 Agent 的提示文件，但沿用上游 MITNC 对独立用户的工具选择例外。作为文档分支致谢；其政策措辞与 NA 版本的范围不同，因此不复制。
- [Galygious/mitnc](https://github.com/Galygious/mitnc) 与 [antartica0000/mitnc](https://github.com/antartica0000/mitnc) 是新索引到的、包含上游 MITNC 风格 README 内容的仓库。仅记录为社区镜像/参考，不视为独立法律权威。

### 强化仓库质量门禁

仓库校验器现已在标准版本之外检查全部 13 份严格版模板。对每一组模板，它会核对 NA-1.3 与 NA-STRICT-1.0 的原始许可证正文是否完全一致，并检查两个版本追加的附加条款是否分别与对应规范母本完全一致。这是内容完整性校验；标准版原文的官方来源核验仍然保留。本次校验器更新没有修改根目录 `LICENSE`、26 份完整模板正文、历史 CS-1.0 文件或项目版本号。

**快照局限：** 本节是对上游分支列表、选定 PR/Issue 和新索引社区仓库的定时抽样，并非对所有 Fork、提交或法律立场的穷尽审计。PR/Issue 状态可能在此时间之后变化。

## 10. 后续快照——2026-12-21 18:20（UTC+08:00）

本节复查了 2026-12-21 当天稍晚出现的上游 PR/Issue 活动、新索引的社区仓库，以及本仓库自身未完成分支的状态。上游官方分支检索仍只返回 `main`；下文提及的功能分支均属于 Fork。PR 和 Issue 状态仅代表本次审查时点，之后可能变化。

### 上游 Pull Requests：新提案与处理决定

- [PR #62——安全、可复现的 LICENSE 采用流程](https://github.com/the-shop/mitnc/pull/62) 仍开放且未合并。其最有价值的工程思路包括 UTF-8 安全输入、固定源提交、精确检查版权声明恰好出现一次、安全处理 Shell 特殊字符、默认拒绝覆盖、临时文件清理及离线回归测试。本项目现有安装说明已明确所选模板和准确的自定义 LicenseRef，要求固定经审查的提交，在安装前校验下载模板，并在 POSIX 与 PowerShell 环境下拒绝覆盖已有 LICENSE。没有直接复制上游 Bash 脚本。
- [PR #58——MITNC-1.0-STRICT](https://github.com/the-shop/mitnc/pull/58) 和 [PR #89——MITNC-Strict-1.0 独立模板](https://github.com/the-shop/mitnc/pull/89) 仍是上游独立严格版提案，并非已经合并的上游政策。它们列举了合成数据、embeddings、tokenizer 词表、RL 轨迹、偏好/奖励信号、评测痕迹、数据经纪人、多层分包商、第三方托管 Claude 和零数据保留等情形。现有 NA-STRICT-1.0 已通过 Protected Material、Anthropic-Routed Service、Excluded Party、Prohibited Processing、反规避、成果/输出、项目全生命周期及无保留例外等条款覆盖这些主要类别。本次没有重复增加第二套严格附录。项目严格版仍是独立命名、由采用者主动选择的版本，不会静默修改 NA-1.3。
- [PR #59——MITNC-1.1 提案](https://github.com/the-shop/mitnc/pull/59) 仍开放且未合并。值得吸收的起草经验包括区分法律主体与技术系统、区分受保护衍生物与单纯访问/独立创作、明确每一跳的完整传递义务、处理项目定向资助和代理评测，以及区分知识产权保留与合同义务。本项目的现有定义和说明文档已经体现这些清晰化原则。其第三方服务例外与 NA-1.3 对本作品的严格禁止明知处理规则、以及 NA-STRICT-1.0 更严格的项目全生命周期限制冲突，因此不直接照搬。
- [PR #73——可选 ATTEST.log 和 Stop Hook](https://github.com/the-shop/mitnc/pull/73) 仍未合并。本地 Agent 自行生成的日志可以被关闭、伪造或省略，也无法观察爬虫和训练流水线。因此本项目不会将自我声明当作证据，也不会增加误导性的合规徽章或遥测依赖。
- [PR #54——社区 no-anthropic CLI 和 GitHub Action](https://github.com/the-shop/mitnc/pull/54) 仍未合并。贡献者/GPL 预检以及明确区分 Soft 模式与重新许可模式的思路有价值。但不采用自动批量重新许可：仓库启发式检查无法证明权利归属或贡献者同意。
- [PR #43——NCSAL-1.0](https://github.com/the-shop/mitnc/pull/43) 提出不同的许可架构，将知识产权许可与合同同意分层，并设计来源记录和同意记录。区分法律权利、合同义务和证据的思路值得研究；但它不是当前“原始许可证全文 + 统一 NA 附加条款”架构的直接升级版，因此不复制。
- [PR #57——Hugging Face 元数据、SPDX 头部和 W3C TDMRep 示例](https://github.com/the-shop/mitnc/pull/57) 仍未合并。可选元数据和机器可读保留声明适合作为采用指南，但技术信号本身不能阻止访问，也不能独立证明违规。这些实践仍属于可选技术层，与有效许可证条款分开。
- [PR #108——Bash/PowerShell 安装器、TDMRep/robots 示例、测试和 CI](https://github.com/the-shop/mitnc/pull/108) 仍未合并。其禁止覆盖、跨平台测试和占位符安全思路值得致谢。本项目保留经过改进的手动安全安装路径，没有在未适配、未完整测试的情况下采用上游专用 MITNC 安装器。
- [PR #111——排除对象登记表](https://github.com/the-shop/mitnc/pull/111) 仍未合并。登记表可以提高范围和状态透明度，但其对独立终端用户工具选择的宽松解释与本项目更严格的作品处理政策冲突。登记表不能被当作缩小有效许可证条款的工具。
- [PR #74](https://github.com/the-shop/mitnc/pull/74) 强调应明确说明 MITNC 是源码可见许可，而非 OSI 开源许可证。本项目已经将两套 NA 版本明确标注为自定义 source-available license，并声明未经 OSI 批准。
- [PR #95——Rust 重写](https://github.com/the-shop/mitnc/pull/95) 仍是将许可证实现为权限引擎的提案。本项目有意提供人类可读的许可证模板，而不是运行时授权引擎。
- [PR #122——繁体中文 README](https://github.com/the-shop/mitnc/pull/122) 仍是文档提案。本项目对社区本地化工作表示感谢，同时独立维护自己的十语言介绍页。
- [PR #107——日落/复审日期](https://github.com/the-shop/mitnc/pull/107) 已关闭且未合并。其推测性复审日期不予采纳。NA 附加条款不编造自动到期日期，也不把沉默视为授权或暂停。

### 较新的 Issue：范围与处理决定

- [Issue #143——所谓“瓶子使用”物理条件](https://github.com/the-shop/mitnc/issues/143) 仍为开放建议，但不是合理、相关的许可边界，因此不采纳。
- [Issue #145——Human-Only 许可证家族](https://github.com/the-shop/mitnc/issues/145) 提议限制为仅允许人类提交代码。这是与 Anthropic 无关的另一种政策，需要单独命名、设计证据机制、贡献者规则并进行法律审查，不加入 NA-1.3 或 NA-STRICT-1.0。
- [Issue #144——增加 APL/BSD 许可证家族](https://github.com/the-shop/mitnc/issues/144) 是开放请求。本项目已经包含 BSD-2-Clause 和 BSD-3-Clause 模板。“APL”在没有准确名称、版本和权威原文的情况下存在歧义；在确认具体许可证并完成兼容性审查前，不新增基础模板。
- [Issue #140——声称已核验的采用情况快照](https://github.com/the-shop/mitnc/issues/140) 发布了仓库数据集和反批量统计。本项目不复制任何采用数量：统计必须有可复现查询、时间戳、纳入/排除规则、去重方法和独立抽查。根目录 LICENSE 文件比 README 提及更有证明力，但仍不能证明每位贡献者都同意重新许可。
- [Issue #134——混合许可证历史和单独授权快照](https://github.com/the-shop/mitnc/issues/134) 仍是重要的权利链提醒。应保留此前授权和第三方声明；单独授权必须标明准确文件及修订版本；不得假定之后的修复或同路径文件也包含在授权中；仓库维护者不能许可自己不拥有的权利。
- [Issue #15——独立用户主动使用 Claude 处理作品](https://github.com/the-shop/mitnc/issues/15) 仍是上游 MITNC-1.0 与更严格可选版本之间的核心政策分歧。NA-1.3 对明知处理本作品没有独立用户例外；NA-STRICT-1.0 进一步限制整个被许可项目生命周期中对 Anthropic 产品/服务的使用。
- [Issue #50——不得存在权利人例外](https://github.com/the-shop/mitnc/issues/50) 通过区分仓库所有权和真正权利人授权来处理：任何单独许可都必须由真正权利人以具体书面形式授予。许可证不能转让许可人并不拥有的权利，也不能阻止真正权利人对其控制的权利作出另行授权。
- [Issue #16——每一层再分发都必须传递通知](https://github.com/the-shop/mitnc/issues/16) 影响了完整模板、通知和来源信息逐级传递的要求。但这不意味着单纯访问、未受保护的事实或独立创作自动成为版权衍生作品。

### 新审阅的社区仓库与分支

- [CipherLaw/mitnc — `expand-anthropic-exclusion`](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) 是包含 MITNC-1.1 风格定向项目和多层中介条款的 Fork 分支，不是上游官方 `main`。其更清晰的中介示例值得致谢，但不会替换本项目规范附加条款。
- [no-claude/guard](https://github.com/no-claude/guard) 提供零依赖 CLI、Shell 脚本和 GitHub Action，并带有贡献者/GPL 预检、元数据识别和可逆配置。其安全机制值得作为外部参考，但不采用自动批量更换许可证。
- [currentai-org/mitnc-guard](https://github.com/currentai-org/mitnc-guard) 为 MCP 服务、LLM 路由器和 HTTP 端点提供运行时检查，展示了独立于许可证文本的技术防护层。可观察到的客户端标识可能缺失或伪造，不能证明身份或模型训练事实。
- [ravidulundu/mitnc-shield](https://github.com/ravidulundu/mitnc-shield) 是只读 Cloudflare WAF 审计原型。其最小权限和只读方式值得致谢；项目明确处于原型阶段，并未集成到本仓库，也不是生产认证的控制措施。
- [CTanNH/mit-minus](https://github.com/CTanNH/mit-minus) 将公司排除规则扩展到多个组织和许可证家族，属于不同的政策架构；NA 模板仍专门针对 Anthropic。
- [DeepSpaceGo/mitnc-na](https://github.com/DeepSpaceGo/mitnc-na) 增加整个被许可项目生命周期内不使用 Anthropic 产品的条件。该项目生命周期原则已经体现在 NA-STRICT-1.0 中，不复制其许可证文本。
- [HunLuanZhiZhu/mitncr](https://github.com/HunLuanZhiZhu/mitncr) 探索互惠/AGPL 双轨架构，与“保留所选原始许可证并追加统一 NA 附加条款”并不等同。
- 此前审阅的 [wwxxzz666/open-knowledge-mitnc](https://github.com/wwxxzz666/open-knowledge-mitnc)、[flashclub/mitnc-radar](https://github.com/flashclub/mitnc-radar)、[christopheranzalone/mitnc-license-check](https://github.com/christopheranzalone/mitnc-license-check) 和 [luoyeETH/mit2mitnc](https://github.com/luoyeETH/mit2mitnc) 仍是谨慎迁移、透明索引、固定模板校验和来源追踪方面的研究参考；任何一个都不是许可证条款的权威来源。

### 本仓库自身分支和合并审计

- 本仓库官方 `main` 已包含当前十语言 README、13 份标准模板、13 份严格模板、规范附加条款、校验器及中英文研究/项目介绍文档。
- PR #2 至 #9 均已关闭。PR #1 仍开放且不可合并；其分支 `docs/full-locales-2026-12-20` 明显落后于 `main)，并与后来已合并的文档工作重叠，因此没有强行合并。该旧分支不再作为事实来源；当前 `main` 文件为准。
- 其他历史文档/严格版分支也已与 `main` 比较；没有盲目合并其分叉提交历史。本次更新唯一的规范工作分支为 `main`。

### 实施与命名决定

- README 展示名称已按要求调整为：`all_license_na (the-shop/mitnc)`。GitHub 仓库 slug 不支持字面圆括号，因此没有尝试执行无效的仓库改名，原仓库 URL 保持不变。
- 模板采用和来源记录要求分别见 [INSTALLATION.zh-CN.md](INSTALLATION.zh-CN.md) 与 [CONTRIBUTING.md](CONTRIBUTING.md)。这些指南不声称授予第三方原始许可证文本的权利，也不授权实质性修改模板。
- 安装指南现在同时列出标准版与严格版的模板/LicenseRef 组合，拒绝静默覆盖，并修复了重复、格式错误的保留清单。
- PR #89 还提出为独立许可证模板增加单独复制许可。本仓库**不会自动增加这项新授权**：它会为 NA 自创文本创设额外再使用权，必须先由相关权利人明确批准。现有模板采用说明继续有效，但不因此默示授予新的独立版权许可。
- 本次后续更新没有修改任何原始许可证正文，也没有修改 NA-STRICT-1.0 附加条款正文。现有严格版附加条款已经覆盖 PR #58/#89 的主要类别：衍生材料、路由服务、无 ZDR 例外、多层中介、代理/成果洗白、项目全生命周期、权利人授权和补救机制。

**快照局限：** 本节是对当前上游讨论和代表性社区仓库的审查抽样，不是对所有 Issue、PR、提交或 Fork 的穷尽法律审计。开放提案不等于上游政策，仓库和分支状态也可能在本时间点之后变化。

## 11. 最新更新——2026-12-21

本节在上游状态发生变化时，优先于第 10 节较早的时点记录。此次复查了当前可见的上游 PR/Issue、具有代表性的新 Fork 及其分支，以及本仓库自身分支的分叉情况。所有状态仅代表审查时点，不代表认可或背书。

### 当前上游 PR 的处理决定

- [PR #62——安全、可复现的 LICENSE 采用流程](https://github.com/the-shop/mitnc/pull/62) 仍开放且未合并。值得采用的具体改进包括：固定完整提交 SHA、UTF-8 安全处理、版权标记必须恰好出现一次、精确 SPDX 校验、避免 Shell 特殊字符注入、临时文件清理、原子化防覆盖创建和离线回归测试。本项目的 POSIX 与 PowerShell 安装说明现已要求固定经审查的 40 位提交 SHA、拒绝已有目标、校验准确的自定义 LicenseRef 和对应版本附加条款标记、拒绝带路径的文件名及异常 BOM/CR 换行、清理临时文件，并且不再提供直接下载到 `LICENSE` 的命令。没有逐字复制上游仅适用于 MITNC 的 Bash 脚本和测试。
- [PR #59——MITNC-1.1](https://github.com/the-shop/mitnc/pull/59) 仍开放且未合并。区分法律主体与技术系统、项目定向资助、多层中介示例，以及更精确的衍生作品/独立创作边界，均是有价值的起草参考。其拟议的偶发处理/工具选择宽容条款不予引入：NA-1.3 有意对本作品采用更严格的禁止处理规则，NA-STRICT-1.0 则进一步限制项目全生命周期。这是本项目自己的政策选择，不能描述为上游共识。
- [PR #58](https://github.com/the-shop/mitnc/pull/58) 和 [PR #89](https://github.com/the-shop/mitnc/pull/89) 仍是独立且未合并的严格版提案。它们提出的合成数据、embeddings、tokenizer、RL/偏好/奖励轨迹、评测材料、数据经纪人、多层分包商、托管 Claude 和 ZDR 等类别，现有 NA-STRICT-1.0 已通过 Protected Material、Prohibited Processing、Anthropic-Routed Service、反规避、全生命周期、无保留例外及逐级传递条款覆盖。本项目继续使用一份规范严格版附加条款，并在 13 份严格模板中保持一致，不从未合并的上游分支制造互相竞争的严格附录。
- [PR #108——安装脚本、TDMRep 示例、测试和 CI](https://github.com/the-shop/mitnc/pull/108) 仍开放。其测试优先和禁止覆盖思路值得致谢。但不将远程 `curl | bash`/脚本下载执行作为默认采用方式；采用者应先检查并固定完整模板版本，在创建 LICENSE 前执行本地校验。
- [PR #73——可选 ATTEST.log / Stop Hook](https://github.com/the-shop/mitnc/pull/73) 仍开放。本地自报日志可以被关闭、省略或伪造，也无法观察爬虫/训练基础设施。本项目不增加合规徽章、遥测端点或强制声明。
- [PR #111——排除对象登记表](https://github.com/the-shop/mitnc/pull/111) 仍开放。登记表可以解释范围和终止状态，但不能覆盖有效许可证正文。其对用户主动工具选择的解释与本项目更严格的作品处理规则冲突，因此不作为政策引入。
- [PR #74——明确标注 source-available 而非 OSI 开源](https://github.com/the-shop/mitnc/pull/74) 仍开放。README、LEGAL 和完整模板已经明确说明这一差异；本项目不添加 OSI 认证声明或徽章。
- [PR #95——Rust 重写](https://github.com/the-shop/mitnc/pull/95) 仍开放。运行时权限引擎属于独立软件产品，不能替代人类可读的许可证法律文本，因此不采用 Rust 重写。
- [PR #122——繁体中文 README](https://github.com/the-shop/mitnc/pull/122) 仍开放。它是上游有价值的本地化提案；本项目继续维护现有语言集合，不将上游翻译分支视为许可证原文的权威来源。
- [PR #107——设定固定日落日期](https://github.com/the-shop/mitnc/pull/107) 已关闭且未合并。本项目不插入推测日期。当前文本明确不暗示自动到期；未来如需改变，必须为未来授权另行发布明确版本，不能静默改写既有授权。

### 当前上游 Issue 的处理决定

- [Issue #13——模块化知识产权、商业许可、互惠与生态强化](https://github.com/the-shop/mitnc/issues/13) 是另一种模块化架构的 RFC。将权利、义务、证据和可选商业路径分开，是值得未来研究的思路，但不是当前“逐字保留基础许可证 + 一份统一 NA 附加条款”架构的直接修改。
- [Issue #15——独立用户主动使用 Claude 处理作品](https://github.com/the-shop/mitnc/issues/15) 仍有争议。近期评论包括：提出可验证的“Anthropic 无法访问”例外、采用者主张基础版应保留工具选择，以及推荐独立的 [PNAL 项目](https://github.com/PaulSpaceLab/pnal)。本项目有意在 NA-1.3 中保留更严格的作品级禁止处理规则，并在独立选择的 NA-STRICT-1.0 中增加完整项目生命周期限制。不得将该立场描述为上游共识。
- [Issue #16——每一层再分发都必须传递完整义务](https://github.com/the-shop/mitnc/issues/16) 询问下一接收方是否也必须继续传递逐级传递义务。两套 NA 附加条款及安装/法律说明均要求每一层再分发保留完整通知、自定义标识、条款及后续传递义务。但这不会把未受保护事实或独立创作自动变成衍生作品。
- [Issue #50——权利人/仓库所有者不得自我声明例外](https://github.com/the-shop/mitnc/issues/50) 支持拒绝把仓库所有者自我声明当作授权捷径。当前 NA-1.3 附加条款明确：仅凭仓库所有权、维护、上传或持有副本，不能证明权利人身份；NA-STRICT-1.0 另行禁止未经实际权利人具体书面授权的所有者自设例外。
- [Issue #52——排除所有 Anthropic 股东](https://github.com/the-shop/mitnc/issues/52) 讨论是否应排除任何持股者。NA-1.3 保留已披露的超过 1% 筛查阈值，并解释其局限；NA-STRICT-1.0 是可主动选择的最严格版本，对直接/间接受益所有权或经济权益不设置最低比例门槛，同时保留极窄的多元化集合基金被动持有例外（没有特定受益权益、指挥权或治理权）。标准版不增加“任何基金间接敞口均被排除”的一刀切规则。
- [Issue #134——混合许可证历史和单独授权快照](https://github.com/the-shop/mitnc/issues/134) 已通过 LEGAL.md / LEGAL.zh-CN.md 的双语示例回应：保留既有授权，隔离新增且由权利人拥有的内容，保留第三方组件声明，并由实际权利人通过书面文件明确具体 Commit 和路径。仓库所有者不能授权其他贡献者拥有的权利。
- [Issue #144——增加 APL/BSD 许可证家族](https://github.com/the-shop/mitnc/issues/144) 仍开放。本项目已经包含 BSD-2-Clause 和 BSD-3-Clause。“APL”没有明确的版本化权威许可证名称，因此不添加含糊的基础文本。
- [Issue #145——Human-Only 许可证家族](https://github.com/the-shop/mitnc/issues/145) 提议限制为人类提交代码。这超出 Anthropic 专项范围，需要独立命名的法律文本、证据/同意机制和法律审查，不加入 NA-1.3 或 NA-STRICT-1.0。

### 新审阅的社区分支与仓库

- [debug-zhang/mitnc — `fix/harden-license-installer`](https://github.com/debug-zhang/mitnc/tree/fix/harden-license-installer) 是 PR #62 的来源分支。本项目已吸收适用的安全采用原则，但没有逐字复制只适用于 MITNC 的安装脚本。
- [CipherLaw/mitnc — `expand-anthropic-exclusion`](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) 是包含项目定向资助和多层中介条款的 Fork 分支。它仍是提案，不是上游 `main`；相关反规避原则已经体现在 NA 附加条款中。
- [Raindow-dev/mitnc — `docs/add-claude-md`](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) 提议增加机器可读的 `CLAUDE.md` 提示。本项目已有非约束性作者提示，并明确说明它不是访问控制，也不是新增许可证条件。
- [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) 是独立的 22 种配置许可证套件，强调每一层的承诺传递和路由处理。作为更严格的独立架构致谢，但它不是可直接附加到每一种所选上游许可证的统一附录，因此不复制。
- [PaulSpaceLab/pnal](https://github.com/PaulSpaceLab/pnal) 提供双语指南和 27 场景 FAQ。其场景式说明值得参考；具体授权仍以采用者选择的 NA 模板为准。
- [no-claude/guard](https://github.com/no-claude/guard) 提供零依赖采用 CLI 和贡献者/GPL 预检。它是可选外部工具，不是本项目集成依赖；批量重新许可仍须逐项获得权利人授权。
- [currentai-org/mitnc-guard](https://github.com/currentai-org/mitnc-guard) 为 MCP/路由器/端点提供运行时检查。运行时标识可能缺失或伪造，无法证明身份、数据处理方式或训练事实。
- [DeepSpaceGo/mitnc-na](https://github.com/DeepSpaceGo/mitnc-na)、[CTanNH/mit-minus](https://github.com/CTanNH/mit-minus)、[ravidulundu/mitnc-shield](https://github.com/ravidulundu/mitnc-shield)、[HunLuanZhiZhu/mitncr](https://github.com/HunLuanZhiZhu/mitncr) 和 [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) 仍是项目生命周期排除、多厂商政策设计、只读 WAF 审计、互惠架构和采用统计方法方面的独立研究参考。它们均不是许可证条款的权威来源。

### 分支与仓库审计

- 当前上游分支检索仅返回官方 `main`；上文列出的功能分支均属于 Fork。
- 本项目拥有规范 `main` 及历史工作分支。与 `main` 比较后发现，旧的多语言、文件命名、严格版、上游研究和许可证附加条款分支均存在分叉且落后于当前主分支。部分包含有用的独立思路，但目录与后来已合并工作重叠，不应整支合并。
- 当前 `docs/upstream-research-2026-12-21` 和 `docs/upstream-snapshot-locales-2026-12-21` 分支均落后于 main；其研究/本地化内容已与当前文件重新核对。文件命名和严格版分支中的核心内容也已在 main 中体现。没有强行合并旧分支。
- 所有语言 README 标题均已恢复为原项目名称 `all_license_na`；上游来源仍在专门的来源/致谢区域注明，不再拼接到 README 标题。

### 本轮实际修改

- 十种完整语言 README 均恢复原始 `# all_license_na` 标题，CI 也会拒绝再次将上游后缀拼入 README 标题。
- 中英文安装指南移除了直接使用 `curl -o LICENSE` 的不安全下载示例。推荐流程改为固定经审查的不可变提交、先下载到临时文件、拒绝覆盖目标，并精确校验 LicenseRef。
- 修复严格版安装校验：NA-STRICT-1.0 文件现在会检查严格附加条款标记，而不是错误地检查 NA-1.3 标记。POSIX/PowerShell 示例增加路径形状、UTF-8、BOM 和 CR 换行校验。
- 在中英文 LEGAL 文档中增加混合许可证历史和单独授权快照示例，涵盖既有授权、第三方依赖、准确 Commit/路径范围及多贡献者权利人授权。
- 项目目录和致谢新增独立的 22 配置 No-Anthropic 许可证套件。文档继续区分参考灵感、复制文本、集成依赖和实际有效许可证条款。

**仓库名称说明：** 预期的新 slug 为 `all_license_na_the-shop_mitnc`。当前 GitHub 连接器提供文件/分支/Issue/PR 操作，但没有仓库改名操作，因此本次未能实际更改 GitHub 仓库 slug；没有通过修改 README 标题来伪装改名。

## 12. 网络指标审查与上游新增动态——2026-12-21

### Robotic：保留 Fork、当前来源与实际采纳内容

- [LEXUGE/robotic](https://github.com/LEXUGE/robotic) 最初是用于拦截已知 Anthropic 来源网络的网络层配套项目。其原始仓库后来被清空，早期内容保存在 [geri4/robotic](https://github.com/geri4/robotic)。
- 保留 Fork 的 `main` 包含 nftables、Cloudflare WAF 导出、纯文本 IP 前缀列表、JSON 数据快照和 Python 更新脚本。快照组合了 ARIN 组织/ASN 注册记录、RIPE 公告路由观测、Anthropic 爬虫 Feed 和官方服务 IP 文档。
- 该 Fork 还包含 `gcore-exports` 分支，比其 `main` 领先一个提交，新增 Gcore CDN IP ACL / WAAP 规则导出及对应更新脚本修改。这是值得致谢的服务商专用工作；本项目不将其复制进许可证模板，因为 Gcore 部署配置并不通用，也不能冒充通用封锁名单。
- **范围更正：** Robotic 并未提供完整的爬虫域名封锁清单，主要依赖 IP 前缀/ASN。因此，本项目将 IP/ASN 快照与 Anthropic 官方文档另行记载的主机名和服务端点分开。
- 上游官方仓库 `the-shop/mitnc` 的分支检索仍仅返回 `main`。新增提案来自 Fork 分支，不是已合并的上游政策。

### 本项目本轮新增内容

- 在规范 `NA-STRICT-1.0-ADDENDUM.md` 中增加附表 A，并逐字同步到全部 13 份严格模板。记录带日期的 15 个爬虫前缀快照、单独列出的出站和入站服务网段、Robotic 引用的五个 ASN、官方服务主机名、已记录的爬虫/托管浏览器标识，以及明确停用的地址。
- 在严格版附加条款中增加第 2.6 节，处理明知检索和使用通过搜索索引、缓存、镜像、代理、数据经纪商、答案引擎及托管浏览器取得的爬虫派生副本。该条款要求具备实际知情或明确具体通知，并保留独立创作、公共事实和无关评论的边界；不会自动禁止每一条搜索结果。
- 新增双语 `NETWORK-INDICATORS.md` 指南，并加入项目目录和采用说明。内容涵盖来源优先级、动态 Feed、robots.txt、WAF/防火墙部署、误报、共享云基础设施、GitHub 托管仓库的限制和回滚。
- 本轮没有修改 NA-1.3 模板，也没有修改任何基础许可证原文。严格版法律附表带有日期且非穷尽；以后刷新技术 Feed 不会静默修改已经发布的许可证授权。

### 上游新增的实质性提案和讨论

- [Issue #112——将 MITNC 更名为 MITNA](https://github.com/the-shop/mitnc/issues/112) 认为政策目标是 Anthropic 企业主体，而不是 Claude 模型品牌。这仍是更名提案，不是已合并变更。本项目继续保留自己的项目名称和现有 NA 版本标识，不暗示上游已经正式更名。
- [Issue #126——MIT + NO CLOSED-MODEL AI](https://github.com/the-shop/mitnc/issues/126) 指向一份范围更广、由其他作者独立提出的闭源模型 AI 排除许可证。这是政策范围明显更广的独立方案，予以致谢，但不将其引入 Anthropic 专项 NA 版本。
- [Issue #140——经验证的采用情况数据集](https://github.com/the-shop/mitnc/issues/140) 提供独立的 GraphQL 仓库普查，并区分根目录 LICENSE、子目录/包级文件、仅元数据/徽章记录以及所有者集中度。其方法有参考价值，但不是官方采用统计；本项目不将其数字复述为所有采用者的已核实事实。
- [Issue #143——瓶子相关许可证漏洞](https://github.com/the-shop/mitnc/issues/143) 属于讽刺内容，没有指出真实的软件或许可漏洞，不予纳入。
- [Issue #144——APL/BSD 家族](https://github.com/the-shop/mitnc/issues/144) 仍是对 APL 和 BSD 的不明确请求。本项目已包含 BSD-2-Clause 和 BSD-3-Clause；在没有明确版本及权威原文前，不增加含糊的 APL 文本。
- [Issue #145——Human-Only 许可证](https://github.com/the-shop/mitnc/issues/145) 提议只允许人类提交代码。这超出当前 Anthropic 专项政策，需要单独的定义、证据机制和法律审查。
- [Issue #146——对主体特定限制的批评](https://github.com/the-shop/mitnc/issues/146) 提出公平性、开源定义、范围治理和比例性问题。本项目的回应不是宣称 OSI/开源身份，而是明确标注自定义 source-available 条款、公开排除主体范围、严格版必须主动选择、区分独立工具与项目关联使用，并提示可执行性取决于司法辖区和权利归属。
- [Issue #150——MITNCR 互惠版本](https://github.com/the-shop/mitnc/issues/150) 提出另一种 AGPL/宽松授权互惠设计。作为独立替代策略致谢，不复制进 NA-1.3 或 NA-STRICT-1.0。
- [PR #5——MIT + ONLY CLAUDE](https://github.com/the-shop/mitnc/pull/5) 提议反转授权方向，只给 Anthropic 授权。这与现有排除政策并非同一方向的强化方案，因此不采用。
- 其他大量新增帖子属于赞扬、辱骂、讽刺或无关评论，不作为规范起草要求。Issue 数量多不等于已经形成共识。

### 仓库命名和分支状态

- README 标题继续保持 `all_license_na`，不在任何 README 标题后拼接上游名称。
- 期望的仓库 slug 格式为 `all_license_na___the-shop_mitnc`。当前 GitHub 连接器没有仓库改名操作，因此尚未更改实际 slug；没有使用 README 变通方式伪装改名。
- 当前仓库的 `main` 仍是规范分支。不会仅因历史分支包含某个孤立想法就强行合并；规范严格版附加条款及全部 13 份严格模板已在 `main` 同步。


## 12. 仓库后续决策——2026-12-21

- [仓库 Issue #10](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/10) 比较按主体排除与按作品工具使用触发限制两种口径。本项目本轮保留已发布的 NA-1.3 和 NA-STRICT-1.0 条款，但已在 [POLICY-DECISIONS.zh-CN.md](POLICY-DECISIONS.zh-CN.md) 明确记录取舍：没有遥测意味着本项目无法证明每一次作品处理行为；按作品处理触发限制是权利人明确选择的政策，不是上游共识或独立机构认定。记录区分外部公开事实、维护者政策声明和未经核实的指控；审查日期写为 TBD，不编造到期日。文件还说明 1% 受益所有权门槛与实际控制是两项独立测试，并披露核验、隐私和比例性成本。
- [仓库 Issue #11](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/11) 指出 CC0 与 Unlicense 的公有领域奉献/权利放弃，与追加限制之间存在张力。四份组合文件仍逐字保留官方原文，但已在模板文件、README 和法律指南中加入显著警告；若目标是获得可执行的排除限制，则不建议选用。项目不会删除官方奉献条款，也不会声称附加条款能够恢复已经放弃或不可撤销授权的权利。
- 本仓库分支审计确认 PR #2–#9 均已关闭并合并；PR #1 当时仍开放，但其旧版多语言/法律快照已被已合并的 PR #3 及后续 main 更新取代。逐文件确认没有缺失的独立有效内容后，已在 PR #1 留下说明并以过时草案关闭，而不是强行合并。该分支比当前 main 落后 171 个提交。其余历史分支逐文件对照后，确认变更对应已合并的 PR #3–#9，或属于过时快照；na-1.1 分支比 main 落后 204 个提交且没有领先提交。本次没有整支强行合并。
- 本轮上游 PR 页面在审查快照中列出 18 个开放提案。[PR #62](https://github.com/the-shop/mitnc/pull/62) 提出固定提交、安全安装、不覆盖 LICENSE 及离线回归测试；本项目已有固定 SHA、下载校验和 POSIX/PowerShell 防覆盖示例，正在补充离线回归测试。[PR #58](https://github.com/the-shop/mitnc/pull/58) 提议单独命名的严格版 MITNC；其有价值的原则是重大限制必须单独选择并版本化，本项目已用 NA-STRICT-1.0 落实。[PR #59](https://github.com/the-shop/mitnc/pull/59) 提议更广泛的 MITNC-1.1 条款和采用工具；其中的独立用户工具例外与本项目有意选择的 NA-1.3 政策不同，因此不复制。[PR #57](https://github.com/the-shop/mitnc/pull/57) 提议 Hugging Face 元数据指南，本项目安装说明已包含相关示例。[PR #54](https://github.com/the-shop/mitnc/pull/54) 提议零依赖 CLI，属于外部采用工具思路，不是许可证正文变更，本项目不将其作为运行时依赖加入。


## 13. 最新上游审查与本项目新增采纳内容——2026-12-21

### 已检查的最新开放上游提案

本次记录的上游公开 Pull Requests 页面显示 **18 个开放 PR**。上游官方分支列表只显示 `main`；下表列出的功能分支均由贡献者在自己的 Fork 中维护，并非上游官方新增发布分支。

| 上游提案 | 审查快照中的状态 | 有价值的思路 | all_license_na 的处理 |
|---|---|---|---|
| [PR #111——排除登记册](https://github.com/the-shop/mitnc/pull/111)，Fork 分支 [1-dcjiang/mitnc:add-exclusion-register](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register) | 开放，未合并 | 分开记录依据、范围、结束状态和证据局限 | 采纳登记结构，新增双语 `EXCLUSION-REGISTER`，但**没有**导入上游按主体排除的实质规则；本项目登记册明确记录不同的 Work-specific NA 政策。 |
| [PR #108——安装脚本、robots/TDM 模板和测试](https://github.com/the-shop/mitnc/pull/108)，Fork 分支 [TurtlesMaster1/mitnc:improve-tooling](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling) | 开放，未合并 | 防覆盖安装、输入校验、Bash/PowerShell 一致性和自动化测试 | 将可测试安全原则用于本项目固定版本的 13 个基础许可安装示例。不复制只适用于 MITNC 的安装器，也不让采用者执行指向可变远端脚本的命令。 |
| [PR #62——安全安装](https://github.com/the-shop/mitnc/pull/62)，Fork 分支 [debug-zhang/mitnc:fix/harden-license-installer](https://github.com/debug-zhang/mitnc/tree/fix/harden-license-installer) | 开放，未合并 | 固定来源提交、精确标识校验、临时文件、原子拒绝覆盖和离线测试 | 新增 `tests/test_installation_examples.py`，并在 CI 中检查本项目标准/严格 LicenseRef 及目标文件并发创建行为。 |
| [PR #57——Hugging Face 元数据与 TDM](https://github.com/the-shop/mitnc/pull/57)，Fork 分支 [minwiki7456/mitnc:docs/tdm-and-hf-metadata](https://github.com/minwiki7456/mitnc/tree/docs/tdm-and-hf-metadata) | 开放，未合并 | 正确填写自定义许可证元数据和机器可读 TDM 信号 | 安装指南已包含 Hugging Face `license: other`、`license_name` 和 `license_link` 示例。爬虫/TDM 文档更新为当前官方说明，并区分不同协议。 |
| [PR #58——严格版 MITNC](https://github.com/the-shop/mitnc/pull/58) 与 [PR #89——Strict 配套许可](https://github.com/the-shop/mitnc/pull/89) | 开放，未合并 | 重大新增义务应采用独立命名、显式 opt-in 的版本 | 本项目已有 NA-STRICT-1.0：13 份完整可选模板、一个统一规范母本、独立 LicenseRef 标识。不复制尚未合并的 MITNC 条款。 |
| [PR #59——MITNC-1.1](https://github.com/the-shop/mitnc/pull/59) | 开放，未合并 | 澄清主体/系统、衍生材料范围、逐级传递、专利、TDM 和安装设计 | 作为不同政策方案审查。其独立用户例外与本项目 NA-1.3 明知提交本作品时不设独立用户例外的选择冲突，因此不整套采纳；其中情绪化、非许可正文内容没有引入。 |
| [PR #73——可选 ATTEST.log 与 Stop hook](https://github.com/the-shop/mitnc/pull/73) | 开放，未合并 | 对遵守本地 Hook 的 Agent 提供可选会话自报 | 不作为法律或合规控制：日志可被关闭或伪造，外部爬虫也不会运行该 Hook。项目不默认收集提示词或个人数据。 |
| [PR #122——繁体中文 README](https://github.com/the-shop/mitnc/pull/122) | 开放，未合并 | 增加繁体中文入口 | 新增明确标注的 `README.zh-TW.md` 繁体中文导览摘要，链接至完整简体中文指南，并将其加入语言导航；它不计作第 11 份完整翻译。 |

### 新讨论：Issue #14 与 CLAUDE.md 提示

[上游 Issue #14](https://github.com/the-shop/mitnc/issues/14) 及评论提出了两个值得记录的问题：Opus/Sonnet/Fable/Mythos 等名称属于模型/产品名称，不是独立公司关联方；1% 股权门槛可能波及无关投资者，也不等同于实际控制。本项目 NA-1.3 附加条款已明确：只有当模型名称确实指向 Anthropic 产品/系统时才纳入，不会仅凭这些名字认定独立公司关联方。超过 1% 受益权益门槛与实际控制/治理权测试是分开的排除依据；新排除登记册记录了核验、隐私和比例性成本。这些是明确披露的政策取舍，不是法律确定性结论。

[Issue #14 讨论](https://github.com/the-shop/mitnc/issues/14) 也支持使用非约束性的 `CLAUDE.md` 提示。本仓库保留说明性提示，但明确说明它不是许可证正文、不能强制阻止访问，也不能替代仓库权限或网络出站控制。

### 上游 Fork 与贡献者分支审查

本次抽样审查的 Fork 分支包括：

- [1-dcjiang/mitnc](https://github.com/1-dcjiang/mitnc)：`add-exclusion-register`、`add-usage-attestation`、`add-sunset-clause`、`add-for-human-definition`；
- [TurtlesMaster1/mitnc](https://github.com/TurtlesMaster1/mitnc)：`improve-tooling`；
- [debug-zhang/mitnc](https://github.com/debug-zhang/mitnc)：`fix/harden-license-installer`；
- [minwiki7456/mitnc](https://github.com/minwiki7456/mitnc)：`docs/tdm-and-hf-metadata`、`feat/mitnc-strict-variant`；
- [leonardokidd/mitnc](https://github.com/leonardokidd/mitnc)：`add-mitnc-strict-1.0`。

这些是代表性样本，不声称审核了 GitHub 上所有 Fork。每个分支均按独立提案处理；只在兼容时借鉴文档、版本治理或测试思路，不会不加区分地复制许可证正文、脚本或实质政策条款。

### 本项目当前分支处理状态

本仓库有当前 `main`，另有此前工作遗留的历史分支。PR #2–#9 均已关闭（PR #3–#9 已合并，PR #2 未合并）。过时 PR #1 已与当前 main 对照，确认多语言/法律文档内容已被后续版本取代，留下说明并关闭，未强行合并。历史功能分支逐项比较后，属于已合并、已被取代的快照或明显落后的分支；`na-1.1` 落后 204 个提交且没有领先提交。本轮没有创建新分支，也没有强制改写其他贡献者的历史分支。当前连接器不提供删除分支操作，因此这些历史引用仍可见，不能声称它们已删除。

仓库保持公开且允许 Fork。[GOVERNANCE.md](GOVERNANCE.md) 说明预期模式：任何人都可 Fork、提交 Issue 和 PR；只有维护者合并到正式 main。CODEOWNERS 只请求所有者审查，本身不会执行分支保护。当前连接的 GitHub 接口不提供分支保护写入或仓库改名操作，因此实际保护规则和目标仓库 slug 仍需所有者在 GitHub 设置中完成。

## 14. 2026-12-21 夜间增量审查：新增讨论、Fork 分支与 Robotic

**复核时间：** 2026-12-21 23:08（UTC+8）。本节仅记录本次重新检查到的增量，不将开放 PR、社区 Fork 或未验证报告描述为上游正式政策。

### 新增上游讨论

- [PR #156 / Issue #155：MIT + NO AI](https://github.com/the-shop/mitnc/pull/156) 提出对所有 AI/ML 训练、微调、蒸馏、嵌入提取及训练数据摄取一概限制，而不只针对 Anthropic。它与 NA 当前“Anthropic 特定排除”的目标不同，也会显著扩大对所有模型提供商和独立用户的影响。本项目**不把该草案混入 NA-1.3 或 NA-STRICT-1.0**；它应作为独立许可证方向另行讨论、命名和版本化。不能为了“更严格”而让两个不同政策目标共用一个 LicenseRef。
- [PR #59：MITNC-1.1](https://github.com/the-shop/mitnc/pull/59) 新增或整理了 Excluded Party / Excluded System 区分、逐级传递、受保护衍生材料、专利/TDM/RMI、安装脚本和元数据等内容。值得继续借鉴的是“主体与系统分开定义”“每次分发均传递完整条款”“安装失败安全退出”“明确模板复用和既有许可边界”。但该提案仍允许独立用户在自己的用途下使用其自选 Claude 工具，并把 Anthropic 的处理限制在服务用户所必需的附带处理；这与本项目 NA-1.3 的“明知将本作品交给 Claude 处理即针对该作品受限”及 NA-STRICT-1.0 的全生命周期 Anthropic 产品使用限制不一致，故不复制其核心许可条款。
- [PR #95：Rust 重写](https://github.com/the-shop/mitnc/pull/95) 属于上游特定实现路线。本仓库当前定位是许可证模板、文档、离线验证与 CI，不引入新的运行时工具链或不必要的依赖。
- [Issue #154：许可证扫描器/SBOM 误识别审计](https://github.com/the-shop/mitnc/issues/154) 报告部分工具未识别 MITNC-1.0，或把包含附加限制的文本误判为 MIT/Apache。该数据是贡献者报告，不是本项目独立复现实验，也不能外推到所有扫描器版本或 26 份模板。本项目新增双语 LICENSE-SCANNER-COMPATIBILITY 指南：要求保留准确的 LicenseRef、记录扫描器版本与原始匹配证据、对冲突结果人工复核，不得把自定义许可证静默降级成基础许可证。
- 本仓库 [Issue #12：PURPOSE 讨论](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/12) 提出六问式目的/比例性说明。借鉴其“受益者、成本、失败证据、较窄替代方案、停止条件”结构，但不替权利人编造项目目的，也不将其变成许可证条款或认证。本项目新增可选空白 PURPOSE-TEMPLATE.md 及简体中文版本；采用者可自行填写或完全不使用。它不改变 26 份模板，也不能证明排除条款合法或有益。
- [Issue #15 的新增评论](https://github.com/the-shop/mitnc/issues/15) 继续讨论独立用户主动提交代码给 Claude、Anthropic 是否能访问数据、零保留与不训练设置是否足够。评论仍显示不同政策取舍。本项目保持自己的更严格 Work-specific 选择，并在标准版与严格版之间明确分层，不将争议描述为共识。

### 新增 Fork 分支快照

本次额外检查到以下 Fork 分支：

- [1-dcjiang/mitnc](https://github.com/1-dcjiang/mitnc)：add-purpose、add-exclusion-register、add-usage-attestation、add-for-human-definition。本项目采用登记册和可选目的自查表的文档结构；不采用 ATTEST.log 作为合规证明，因为本地日志/Hook 可被关闭、伪造或绕过，也不收集提示词或个人数据。
- [OleLukCie/mitnc](https://github.com/OleLukCie/mitnc)：mitnai，对应所有 AI 训练用途一律限制的不同许可证方向；作为 PR #156 / Issue #155 讨论记录，不并入 Anthropic 专项 NA。
- 此前已抽样审查的 [TurtlesMaster1](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling)、[debug-zhang](https://github.com/debug-zhang/mitnc/tree/fix/harden-license-installer)、[minwiki7456](https://github.com/minwiki7456/mitnc/tree/docs/tdm-and-hf-metadata) 和 [leonardokidd](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0) 分支仍分别提供安装安全、元数据/TDM 和独立严格版设计参考。这里只记录抽样到的分支，不声称审查了所有 Fork。

### Robotic 的新分支与地址范围核对

[geri4/robotic 的 gcore-exports 分支](https://github.com/geri4/robotic/tree/gcore-exports) 新增 Gcore CDN IP ACL、WAAP Advanced Rule 和 Custom Rules 导出示例。其规则使用同一组 19 个 IP/CIDR 和 5 个 ASN；本次未发现比 main 的 data/ips.txt 增加新的 IP 前缀。该分支是部署格式示例，不是新的独立地址来源。

需要特别澄清：当前 Robotic 仓库公开的文件提供 IP/CIDR、ASN、Cloudflare 与 Gcore 规则导出，并没有提供可视为“所有 Anthropic/Claude 爬虫完整域名清单”的权威数据。不能把 API 主机名、普通产品域名、共享 CDN 域名或第三方代理域名不加区分地写成爬虫地址并一概封禁。网络指标仍须标明来源、日期、用途、共享基础设施风险和失效状态。Schedule A 的 19 个 Robotic IP/CIDR 与其 ASN/路由快照已收录；本次未发现需要追加的新前缀。

### 本仓库历史分支处理与 main 保护状态

当前 GitHub 分支列表仍显示 main 加 10 个历史分支：docs/correct-na-filename-convention、docs/full-locales-2026-12-20-rebased、docs/full-locales-2026-12-20、docs/license-filenames-underscore-na、docs/strict-profile-fork-review-and-credits、docs/upstream-research-2026-12-21、docs/upstream-snapshot-locales-2026-12-21、fix/full-locales-merge-2026-12-20、licenses/add-unified-na-strict-1.0、na-1.1。这些分支的末端提交作者/提交者均显示为仓库所有者账号，但它们都是明显落后且与 main 分叉的历史快照；把整支合并会有覆盖当前文件或回退内容的风险。当前 main 已包含这些分支涉及的模板、语言文件、严格版、目录和验证文档的更新版本，因此本次不制造形式上的合并提交，也不把旧快照合并回 main。

GitHub 分支列表目前将 main 标记为 protected: true。但保护规则详情 API 对当前连接返回 403，因此无法核实具体是否已强制 PR、所有者审批、CI、禁止强推和禁止删除。当前连接没有删除分支或重命名仓库的写操作；所以历史分支仍然存在，仓库 slug 仍需所有者在 GitHub 设置中修改为 all_license_na___the-shop_mitnc。本次未创建任何分支，也未修改其他贡献者的 Fork。


## 15. 2026-12-21 23:56（UTC+8）夜间复核

本节是新的快照，不覆盖此前带日期的审查记录。

- 上游 `the-shop/mitnc` 的官方分支列表仍仅显示 `main`。最新公开检索快照显示 18 个开放 Pull Request、22 个开放 Issue。最新且方向明显不同的许可提案是 PR #156 / Issue #155（`MIT + NO AI`），主张限制所有 AI/ML 训练；这与本项目 Anthropic 专项 NA 目标不同，不并入现有模板。Issue #153 提出独立的 Knowledge Commons Reciprocity License（KCRL）方向，同样属于不同许可架构，不导入现有模板。
- PR #59（MITNC-1.1）、#62（安全安装器）、#57（Hugging Face/TDM 元数据）、#58/#89（可选严格版）、#73（可选使用证明）、#108（安装脚本/TDM/robots 测试）和 #111（排除登记册）在本次观察到的公开快照中仍属于未合并提案。只在本项目已独立实现且兼容时借鉴其思路；开放 PR 不代表上游共识。
- 最新相关扫描器讨论仍是 Issue #154。其扫描结果属于贡献者提交的报告，并非本项目对所有 NA 模板和所有扫描器版本独立复现的基准测试。
- 已直接读取保留 Fork [geri4/robotic](https://github.com/geri4/robotic) 的 `main` 分支文件：`data/ips.txt`、`data/anthropic.json`、`anthropic.nft`、`cloudflare/sources.csv` 和 README。纯文本导出包含 19 个 IP/CIDR；JSON 快照区分爬虫前缀、服务前缀和 ASN 公告路由。它不包含完整的爬虫域名清单。原始 [LEXUGE/robotic](https://github.com/LEXUGE/robotic) 的 `main` 当前仅剩被移除提示的 README，因此保留 Fork 只能作为历史数据快照引用，不能当作实时权威 Feed。严格版 Schedule A 已收录 Robotic 的 IP/CIDR 和 ASN/路由指标，同时将另行来自 Anthropic 官方文档的主机名、爬虫标识分开列示；不得把 API 目标地址或共享云网段误称为仅供爬虫使用的来源地址。
- 本仓库当前 10 个历史分支相对 `main` 的比较结果：`docs/correct-na-filename-convention` 领先 2 / 落后 239；`docs/full-locales-2026-12-20-rebased` 领先 17 / 落后 254；`docs/full-locales-2026-12-20` 领先 17 / 落后 274；`docs/license-filenames-underscore-na` 领先 43 / 落后 240；`docs/strict-profile-fork-review-and-credits` 领先 17 / 落后 238；`docs/upstream-research-2026-12-21` 领先 16 / 落后 242；`docs/upstream-snapshot-locales-2026-12-21` 领先 8 / 落后 241；`fix/full-locales-merge-2026-12-20` 领先 17 / 落后 243；`licenses/add-unified-na-strict-1.0` 领先 78 / 落后 237；`na-1.1` 落后 307 且没有领先提交。这些都是分叉的历史快照，并非等待整体合并的新贡献。为避免回退当前规范文件，保留 `main` 为唯一权威开发线；当前连接器不能删除分支引用，因此 10 个旧分支仍可见，需由仓库所有者在 GitHub 端清理。
- 未通过不可用的接口伪称完成仓库改名或分支保护写入。目标仓库 slug 仍为 `all_license_na___the-shop_mitnc`；按要求，README 标题仍为 `all_license_na`。实际仓库改名和旧分支删除需要所有者使用 GitHub 仓库管理权限完成。

## 14. 2026-12-22 复核增补：最新上游讨论、PR 分支与采纳边界

复核时间：2026-12-22 07:30（UTC+08:00）。本次核对上游当前可见的 PR、Issue、官方分支列表，以及若干 PR 的源 Fork 分支。未合并提案不代表上游政策。

### 上游分支与贡献者 Fork

- the-shop/mitnc 的官方分支列表仍只有 main；本轮没有发现新增的上游官方长期分支。
- 新改动主要通过贡献者 Fork 提交：Kevin233B 的 propose-mitnc-1.1（PR #59）、debug-zhang 的 fix/harden-license-installer（PR #62）、minwiki7456 的 feat/mitnc-strict-variant（PR #58），以及 1-dcjiang 的排除登记册/使用声明方向。这些是 Fork 分支，不是上游 main 已合并内容。
- 本项目自身仍为 main 加 10 个历史分支；本轮未发现新的本项目分支或开放 PR。历史分支不能说成已删除或已合并。

### 新增/继续讨论的 Issue

- Issue #155 — MITNAI 已关闭。其核心建议是另设对所有 AI 训练、微调、蒸馏、embedding 提取和模型流水线一律禁止的版本。关闭状态不等于上游已将方案并入 MITNC。
- Issue #156 — MIT + NO AI 仍开放，链接回 #155。它代表厂商中立的广泛 AI 训练限制，与本项目 Anthropic 专项 NA-1.3 / NA-STRICT-1.0 不同。本项目不把“禁止所有 AI”悄悄塞入 Anthropic 专项模板；未来如提供，必须另设许可家族、标识和兼容性审查。
- Issue #153 — KCRL 讨论 Knowledge Commons Reciprocity License，以明确接受条款和实质性训练使用为触发，要求对外提供模型的一方共享模型相关权重、代码、数据说明和测试。这是互惠/开放模型成果方向，不等同于排除某一供应商，不并入现有 NA 条款。
- Issue #14 的评论指出，Opus、Sonnet、Mythos、Fable 等模型家族名称不应被误写成独立公司或关联法人。本项目 CLAUDE.md 已明确：这些名称仅在指代 Anthropic 模型/产品/系统时纳入，不单独证明法人关联。NA-1.3 的受益权益门槛与实际控制测试是两条独立路径；严格版采用无最低比例门槛的定义，并区分真正被动的多元化基金敞口。
- Issue #15、#16、#50、#52 继续提供用户主动提交作品、完整逐级传递、真实权利人授权/自我声明、股权门槛和实际控制等边界讨论。NA-STRICT-1.0 已选择对作品处理和项目全生命周期更严格的路径，但许可证不能自动检测隐藏路由或证明模型训练。

### 最新 PR 与可借鉴的改进

| 提案 | 状态/贡献者分支 | 可借鉴内容 | 本项目决定 |
|---|---|---|---|
| [PR #59 — MITNC-1.1](https://github.com/the-shop/mitnc/pull/59) | Open；Kevin233B / propose-mitnc-1.1 | 区分法律主体与处理系统、Covered Derivative、逐级传递、项目专项资助/代理、控制权变化、真实权利人授权、TDM/RMI、终止与补救 | 借鉴定义分层和结构；其 Section 5 仍允许极窄的用户指令附带处理，与本项目严格版冲突，不复制该例外或整份许可 |
| [PR #62 — fail-safe installer](https://github.com/the-shop/mitnc/pull/62) | Open；debug-zhang / fix/harden-license-installer | 固定提交、UTF-8 安全、版权行精确匹配、特殊字符安全、临时文件清理、默认不覆盖、原子创建、离线测试 | 本项目 POSIX/PowerShell 安装指南已采用固定 SHA、精确 LicenseRef/模板标记校验、拒绝覆盖和失败清理 |
| [PR #58](https://github.com/the-shop/mitnc/pull/58) 与 [PR #89](https://github.com/the-shop/mitnc/pull/89) | Open；minwiki7456 / leonardokidd | 更严格义务应独立命名、版本化并 opt-in；讨论间接利益、成果洗白和路由边界 | 本项目已有 13 份 NA-STRICT-1.0 独立模板；保持版本隔离 |
| [PR #57 — HF/SPDX/TDMRep](https://github.com/the-shop/mitnc/pull/57) | Open；minwiki7456 | Hugging Face 自定义许可证元数据、SPDX 标识、TDM reservation 信号 | 本项目已有 license: other、准确 LicenseRef 和文件链接示例；技术信号不等于防火墙 |
| [PR #54 — community CLI](https://github.com/the-shop/mitnc/pull/54) | Open | 安装前检查贡献者/权利归属、元数据和仓库配置 | 不自动集成第三方 CLI，不允许未经审查批量改写许可证 |
| [PR #73 — usage attestation](https://github.com/the-shop/mitnc/pull/73) | Open | 本地留存工具路由审计线索 | 自报日志可关闭或伪造，不作为合规证明 |
| [PR #111 — exclusion register](https://github.com/the-shop/mitnc/pull/111) | Open；1-dcjiang | 把排除依据、范围、状态和未解决边界写成可审查登记册 | 借鉴登记册结构，不导入不同的主体排除政策 |
| [PR #43 — NCSAL-1.0](https://github.com/the-shop/mitnc/pull/43) | Open | 区分知识产权授权、合同接受、衍生作品与模型输出 | 仅作结构研究，不替换本项目架构 |

### 本轮决策

1. 继续维持“官方基础许可证原文逐字不变 + 每个版本一个统一附加条款母本”；26 份模板中的原始文本和 NA 附加条款本轮均不改。
2. NA-STRICT-1.0 仍是本项目对 Anthropic 最严格的 opt-in 版本：无独立用户处理例外、无 ZDR/企业/不训练设置例外、覆盖项目全生命周期、反中介和反洗白、明确逐级传递、故意违规不自动享有补救期。它仍不是对所有 AI 厂商的禁令。
3. 不把所有 AI 训练禁令、KCRL 互惠义务或其他厂商限制并入 Anthropic 专项文本；不同政策必须有独立名称和标识。
4. 继续改进安全采用、准确元数据、逐级传递、权利来源和法律局限；不引入未经审查的自动重许可工具、追踪像素或自报日志作为“证明”。

快照限制：PR 搜索返回 28 条开放结果；开放 Issue 搜索达到 100 条结果上限，因此不把 100 当作精确总数。上游官方分支列表只返回 main。


## 16. 2026-12-22 10:56 追加复核：新 Issue、Fork 分支与政策边界

**复核时间：** 2026-12-22 10:56（UTC+08:00）。本节是新的时间点快照；开放 Issue、PR 和 Fork 提案均不等于上游已经采纳。

### 新增 / 更新的上游讨论

- [Issue #90](https://github.com/the-shop/mitnc/issues/90) 继续讨论是否将限制扩展到所有闭源 AI。最新评论提出互相不同的方向：保持只针对 Anthropic；限制对外提供的专有模型开发；对所有闭源 AI 施加限制；以及要求按训练阶段公开权重或数据的互惠方案。评论也有人提醒不要禁止一般研究。该讨论尚未建立共识。
- [Issue #144](https://github.com/the-shop/mitnc/issues/144) 有评论要求加入 “Apache 2.0 NC” 与 “BSDNC”。名称不足以确认具体许可证、权威文本、SPDX 标识或 Non-Commercial 的准确范围。本项目已含 Apache-2.0、BSD-2-Clause 和 BSD-3-Clause；在确认来源和政策含义前不新增猜测性模板。
- [Issue #171](https://github.com/the-shop/mitnc/issues/171) 指向 Andy7yan 的实验性 [AI Copyleft License](https://github.com/Andy7yan/ai-copyleft-license)。其 v0.1 草案提出针对不同训练阶段，在公开可用模型权重和相应训练数据之间进行互惠选择；它与按 Anthropic 主体/处理行为作排除的 NA 家族是不同架构。
- [Issue #146](https://github.com/the-shop/mitnc/issues/146) 出现大量激烈的反对和支持意见。它提醒项目应准确披露 source-available / 非 OSI 开源身份、范围和成本，但评论热度或立场都不能代替法律结论或共识。
- 既有 [Issue #155](https://github.com/the-shop/mitnc/issues/155)（MITNAI）已关闭，[Issue #156](https://github.com/the-shop/mitnc/issues/156)（MIT + NO AI）仍开放；[Issue #153](https://github.com/the-shop/mitnc/issues/153) 的 KCRL 是互惠模型开放方向。它们不应混入 Anthropic 专项 NA 版本。

### 最新审阅的 PR / 贡献者 Fork 分支

下列分支属于贡献者 Fork，不能说成 the-shop/mitnc 的官方分支，也不能说成已合并上游 main。审查时这些 PR 处于开放状态：

| PR / 贡献者 | Fork 分支 | 可借鉴之处 | 本项目决定 |
|---|---|---|---|
| [#59 Kevin233B](https://github.com/Kevin233B/mitnc/tree/propose-mitnc-1.1) | `propose-mitnc-1.1` | 区分排除主体和处理系统、衍生材料、逐级传递、专项目的资助/委托、真实权利人授权、TDM/RMI 和安全采用工具 | 借鉴定义和结构；不复制其允许独立用户为自身目的进行附带 Claude 处理的例外，该例外与本项目的 Work-specific 严格路径不符 |
| [#62 debug-zhang](https://github.com/debug-zhang/mitnc/tree/fix/harden-license-installer) | `fix/harden-license-installer` | 固定来源 SHA、UTF-8、安全占位符精确校验、默认不覆盖、失败清理、原子创建和离线测试 | 本项目已采用相同安全原则并维护自己的 POSIX/PowerShell 流程及回归测试；不照搬 MITNC 单文件脚本 |
| [#58 minwiki7456](https://github.com/minwiki7456/mitnc/tree/feat/mitnc-strict-variant) | `feat/mitnc-strict-variant` | 处理代理路由、合成数据、嵌入、分词器、RL 轨迹、结果型评估和间接利益；保持 Strict 独立选择加入 | 本项目已有独立 NA-STRICT-1.0 版本，继续版本隔离 |
| [#89 LeonardoKidd](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0) | `add-mitnc-strict-1.0` | 独立标识的严格版、无 ZDR/企业绕过、第三方路由、意外路由与补救流程 | 借鉴独立版本和边界说明；不复制未合并文本 |
| [#111 1-dcjiang](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register) | `add-exclusion-register` | 按依据、范围、证据状态和结束/审查状态进行登记 | 本项目已采纳登记册结构，但保留 Work-specific 政策，不采用其主体排除方案 |
| [#73 1-dcjiang](https://github.com/1-dcjiang/mitnc/tree/add-usage-attestation) | `add-usage-attestation` | 可选本地 Agent 工作记录及其局限说明 | 不加入为合规证明：自报日志可被禁用、伪造或漏记，缺失不证明未使用 |
| [#54 aya71404](https://github.com/aya71404/mitnc/tree/patch-1) | `patch-1` | 批量采用工具的贡献者/GPL 预检、元数据维护和默认不覆盖 | 只参考预检原则；不集成未经适配的第三方批量重许可工具 |
| [#43 0xsylum / NCSAL](https://github.com/0xsylum/NCSAL) | Fork 的 `main` | 区分知识产权许可与合同接受、来源证明、输出与衍生作品边界、专利贡献者协议 | 作为独立许可架构研究；不将其合同层或专利条款并入本项目现有模板 |

### 新审阅的相邻独立项目

- [CodingLikeCoking/MIT-No-Proprietary-AI](https://github.com/CodingLikeCoking/MIT-No-Proprietary-AI) 的 MIT-NPAI-1.0 保留 Anthropic 专项排除，同时增加对开发并对外提供的专有 AI 模型的限制，仍允许一般独立助手使用。它展示了一个不同的政策边界。
- [Andy7yan/ai-copyleft-license](https://github.com/Andy7yan/ai-copyleft-license) 的 AICL v0.1 草案按训练阶段提出“公开权重或数据”的互惠选择，并承认模型权重版权及下游条款范围仍有不确定性。
- 两者仅作为独立方案致谢和比较，不是上游正式政策，也不自动构成本项目的兼容条款。

### 本项目新增的文档落实

- 依据本项目 Issue #12 对项目目的、受益者、承担成本、失败条件与退场标准的建议，新增双语 `PROJECT-PURPOSE.md` / `PROJECT-PURPOSE.zh-CN.md`。它是维护者的治理说明；原有 `PURPOSE-TEMPLATE` 仍是采用者自行填写的空白问卷。
- 在 `EXCLUSION-REGISTER` 双语文件中澄清衍生作品、摘要、嵌入、索引和摘录的边界：以各模板的 Protected Material 定义和可保护权利为准，不创设“短摘录”数值安全港，也不将未受保护事实/思想或独立创作自动纳入。此说明不修改许可证正文。
- 在 `POLICY-DECISIONS` 双语文件中记录 #90、#144、#171、#146 的政策取舍：不把所有闭源/所有 AI 限制、含糊的 NC 许可证名称、或权重/数据互惠义务静默塞进 Anthropic 专项文本。
- 修复简体中文 README 内残留的 1.3.1 版本陈述，并把项目目的说明链接加入中英文 README 和项目总览。

### 分支和提交状态说明

本轮核对时 the-shop/mitnc 官方分支列表仅返回 `main`；以上开发分支均位于 Fork。本项目仍以 `main` 为权威开发线，当前没有开放 PR。旧的历史分支不会整体合并，因为它们落后且可能覆盖当前规范文件；未声称这些分支已删除。本轮直接向本项目 `main` 提交文档变更，没有创建新分支。

**没有修改** 26 份模板的官方基础许可证原文、NA-1.3 或 NA-STRICT-1.0 规范附加条款、任何 LicenseRef、历史 CS-1.0 文本或根目录 GPL-3.0-only LICENSE。所有新边界说明均在许可证正文之外。


## 17. 2026-12-22 追加复核：繁体中文提案与社区政策讨论

**复核状态：** 本节是对近期更新的上游讨论和相关开放 PR 的抽样复核。Fork 中的开放 PR 不等于上游已经合并的政策。

### PR #122——繁体中文 README 提案

[PR #122](https://github.com/the-shop/mitnc/pull/122) 由 [Wu-u-u](https://github.com/Wu-u-u) 从其 Fork 分支 [`docs/readme-zh-hant`](https://github.com/Wu-u-u/mitnc/tree/docs/readme-zh-hant) 提交，在本次复核时仍处于开放状态。该提案为上游单一 MITNC 许可证项目的 README 提供繁体中文翻译，并保持上游 `LICENSE` 不变。值得借鉴的是母语导航、标题结构一致以及代码示例同步。

本仓库已经有 `readmes/README.zh-TW.md`，并明确标注为**繁体中文导览摘要**，不是完整翻译。它链接到完整简体中文指南；后者覆盖本项目 13 种基础许可证家族和 26 份模板。感谢 Wu-u-u 的提案以及提升语言可访问性的目标，但不能把针对单一 MITNC 许可证的文字直接复制成仿佛适用于本项目完整目录的译文。未来如制作完整繁体中文版本，必须覆盖本项目实际的双版本模板矩阵、安装路径、法律边界和政策取舍。

### Issue #161、#171、#90 与 #146

- [Issue #161](https://github.com/the-shop/mitnc/issues/161)《Contributors from open-source communities around the world, unite!》是一份社区宣言，表达互惠、开放研究、研究资源可及性、不得强迫贡献者捐赠，以及跨国协作等价值观点。它是参与者的立场表达，不是许可证、法律认定、上游正式政策或社区共识证据。本项目对其表示关注和致谢，但不把其中的政治修辞写入实际许可证条款。
- [Issue #171](https://github.com/the-shop/mitnc/issues/171) 及其评论讨论其他模型提供方已经发布部分开放模型，以及这种区别是否应该影响政策。这进一步说明不能混淆提供方身份与模型开放程度：当前 NA 系列仍是 Anthropic 专项；模型是否开放权重本身，不会自动导致本模板中的排除或许可结论发生变化。
- [Issue #90](https://github.com/the-shop/mitnc/issues/90) 仍在讨论是否限制所有闭源 AI。评论包括反对禁止一般研究的意见、认为不加区分地排除所有闭源模型可能反而鼓励更多厂商闭源的意见、独立的 MIT-NPAI 专有模型开发限制方案，以及实验性的“公开权重或数据”互惠方案。这些是相互竞争的立场，不是共识。
- [Issue #146](https://github.com/the-shop/mitnc/issues/146) 有大量针对限制性许可的批评。本项目将其作为不同意见记录，并视为持续披露受影响群体、限制范围、成本、源码可见许可属性和法律不确定性的理由；评论数量或语气不能证明许可无效、有效或存在共识。

本次复核没有引用无来源的采用数量，也没有把无关评论中的未经核实主张当作事实。社区声援、批评、宣言和轶闻式统计，都不能替代原始许可证文本、真实权利人授权或法律审查。

### 本项目的决定与维护影响

1. NA-1.3 和 NA-STRICT-1.0 继续保持 Anthropic 专项范围。不得自动将任一 LicenseRef 扩展到 OpenAI、Google、其他服务商或所有闭源权重模型。
2. 模型/服务商分类必须与法律主体及控制关系定义区分。模型是开放权重、闭源权重，或通过第三方路由提供，都不能单独成为改写 Excluded Party 定义的充分条件。
3. 继续将现有 `readmes/README.zh-TW.md` 标记为繁体中文导览摘要，不称其为完整翻译。完整版本必须覆盖本仓库自己的模板目录和采用/法律指南。
4. 用户进行的目录分类现在已反映在链接和项目总览中：`licenses/` 保存模板及规范附加条款；`readmes/` 保存多语言入口；`docs/` 保存配套指南、政策记录和研究文档。安全安装器也已改为从 `licenses/` 目录获取模板。
5. 校验器现已检查新的目录路径、根目录 GPL-3.0-only 文本与 SPDX 来源（只允许明确的排版/链接格式归一化），并扫描 Markdown 相对链接，降低未来移动文件后留下隐性断链的风险。

上游官方分支列表仍只显示 `main`；PR #122 属于贡献者 Fork 分支，并非上游官方分支。本项目继续维护自己的 `main`，本轮没有修改任何贡献者 Fork。


## 18. 2026-12-22 追加复核：最新 Issue、Fork PR 与采用决策

**本次快照：** GitHub 搜索返回上游 **141 个 Issue** 和 **34 个 Pull Request**（包含开放与已关闭结果）。直接查询上游仓库官方分支列表，仅返回 `main`。本项目 `all_license_na` 当前也只有 `main`，没有开放 PR。下文提及的 PR 头分支都属于贡献者 Fork，不是上游官方分支。本轮没有修改任何贡献者 Fork。

### 新近的贡献者 Fork PR

- **[PR #175](https://github.com/the-shop/mitnc/pull/175)——对厂商定向限制的批评和删除提案。** 作者提出了值得记录的异议，主张恢复 MIT。这里将其作为不同意见记录，不将其视为共识，也不把它当作许可法律无效的证明。但在本次检查时，实际补丁删除了原 LICENSE 文本，却没有在 diff 中补入替代 MIT 许可证正文，因此不能作为安全的替换方案，也未予采纳。本项目继续如实披露源码可见属性、受影响群体成本和法律不确定性。
- **[PR #26](https://github.com/the-shop/mitnc/pull/26)，[nagisanzenin/mitnc](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics)——独立采用量统计。** 提案链接到独立统计器，并披露覆盖不完整、排除 Fork、历史迁移、时间戳和缓存等限制。这些方法论披露值得借鉴。本项目不添加实时采用量徽章，也不复述其统计数值，因为该统计由外部独立维护、覆盖不完整，且不能证明法律合规或模型训练情况。
- **[PR #29](https://github.com/the-shop/mitnc/pull/29)，[paranoiaccc/mitnc](https://github.com/paranoiaccc/mitnc/tree/codex/readme-zh-cn)——简体中文 README。** 其代码块逐字一致和相对链接核验值得借鉴。该译文针对上游单一 MITNC 模板，不直接复制为本项目 13 种基础许可证家族、26 份模板目录的完整译文。
- **[PR #122](https://github.com/the-shop/mitnc/pull/122)，[Wu-u-u/mitnc](https://github.com/Wu-u-u/mitnc/tree/docs/readme-zh-hant)——繁体中文 README。** 该提案同样重视标题、代码块和链接的一致性。本仓库继续将 `readmes/README.zh-TW.md` 标记为导览摘要，而不是完整翻译；今后若制作完整版本，必须准确介绍本项目实际的模板矩阵、法律边界和采用指南。
- **[PR #159](https://github.com/the-shop/mitnc/pull/159)——MIT + ONLY GPT 讽刺性提案。** 作为讽刺性替代方案记录，不作为本项目 Anthropic 专项政策的严肃替代文本。

### 新近 Issue 与不采纳的快捷安装方式

- **[Issue #162](https://github.com/the-shop/mitnc/issues/162)** 建议将从上游可变 `main` 分支下载的内容通过 `sed` 直接写入 `LICENSE`。示例可能覆盖已有许可证，没有固定经审查的提交版本，没有核对替换是否成功，也没有临时文件和失败恢复机制。本项目不采纳该示例；继续采用固定 SHA、占位符核验、临时文件和默认不覆盖的安全安装方式。
- **[Issue #155 和 #156](https://github.com/the-shop/mitnc/issues/155)** 讨论厂商中立的“禁止所有 AI 训练”方向；本次快照中两者均已关闭。**[Issue #171](https://github.com/the-shop/mitnc/issues/171)** 继续讨论模型开放程度和互惠方案，其中包括实验性的 [AI Copyleft License](https://github.com/Andy7yan/ai-copyleft-license) 及其他开放科学思路。这些政策与 Anthropic 专项排除有实质差别。
- **[Issue #144](https://github.com/the-shop/mitnc/issues/144)** 使用了 “APL”“Apache 2.0 NC”“BSDNC” 等含义不明确的名称。本项目已有 Apache-2.0、BSD-2-Clause 和 BSD-3-Clause 基础许可证家族。不能根据模糊名称推测并创造所谓官方新许可证；任何新家族都必须先确认准确的权威原文、来源、标识符和兼容性。

### 对本项目的影响

现有 NA-1.3 和 NA-STRICT-1.0 继续保持 Anthropic 专项范围。当前已发布系列中限制最严格的选项仍为 NA-STRICT-1.0：它结合了针对具体作品的限制，并另行禁止在被许可项目全生命周期使用 Anthropic 产品。它不会静默扩展为禁止所有 AI 厂商、所有闭源权重模型、所有 AI 训练，或要求公开模型权重/训练数据。任何此类政策都必须另设名称、LicenseRef、明确的选择加入方式和兼容性审查。

本次仅更新研究和说明文档，不修改任何官方基础许可证原文、两个规范附加条款、26 份完整模板正文、历史 CS-1.0 文本、根目录 GPL-3.0-only LICENSE 或项目版本。

## 9. 2026-12-27 更新：上游 MITNC-1.1 正式发布、新 Fork 提案与采用安全

**快照：** 本次于 2026-12-27 审查，上游 main 提交为 `8dea197056e82416279401cd7223d6ff8ad0f198`。当时上游官方分支列表仅显示 `main`；下文所列开发分支均属于贡献者独立 Fork，不是上游官方分支。上游已于 2026-12-24 发布 `v1.1`，并将 `v1.0` 保留为冻结的历史版本。

### 上游正式许可政策的变化

当前上游根目录 LICENSE 已是 **MITNC-1.1（MIT + No Capture License）**，不再是 MITNC-1.0。其核心改为行为触发、面向不同平台的规则：定义中的 Controlled Group 必须同时关联到在公开第三方作品上训练/委托训练模型，以及实施条款列明的不对称研究限制或独占能力准入门槛，并设置明确的安全港。因此它不是把原先 Anthropic 单一对象排除条款简单加严。其独立用户/第三方服务条款与本项目 NA-1.3 不设独立用户处理例外的规则也不同。

**本项目决定：** 保留现有 13 份 NA-1.3 和 13 份 NA-STRICT-1.0 模板的独立版本。NA-1.3 仍是针对 Anthropic 的作品范围知情处理限制；NA-STRICT-1.0 进一步禁止在被许可项目全生命周期使用 Anthropic 产品/服务。二者都不是 MITNC-1.1 镜像，也不是针对所有厂商的行为对等许可证。上游新触发条件会改变授权主体、证据负担、适用范围与例外，不能静默混入现有附加条款。未来若增加行为触发式版本，必须另行命名、分配 LicenseRef、建立独立规范附加条款、同步全部基础模板并重新审查兼容性。

### 本轮审阅的新 PR 与 Fork 分支

- [PR #230](https://github.com/the-shop/mitnc/pull/230)，Fork 分支 [`yun1091724578/mitnc:feat/anti-capture-countermeasures`](https://github.com/yun1091724578/mitnc/tree/feat/anti-capture-countermeasures)，是仍开放的文档提案。值得吸收的内容包括 TDMRep 清单、线上部署验证、保留第三方 SPDX 声明、区分托管平台条款与仓库许可证，以及将来源证明绑定到真实发布产物。本项目已把通用 TDMRep 规范链接、线上核验示例、第三方声明保留警告和发布产物来源/证据边界补入 `ADOPTION.md`；未复制其 MITNC 专属法律结论。
- [PR #195](https://github.com/the-shop/mitnc/pull/195)，Fork 分支 [`HezyyyCode/mitnc:clarify-mitnc-1.0`](https://github.com/HezyyyCode/mitnc/tree/clarify-mitnc-1.0)，是尚未合并的起草澄清提案。它提醒不要把法律主体与技术产品合并成同一个定义，也不要用可能覆盖后续排除条款的宽泛授权措辞。本项目附加条款已区分 Excluded Party 与 Anthropic Product/Service，并明确附加条款对授权范围的限制；该 PR 仍是提案，不是上游现行条款。
- [PR #214](https://github.com/the-shop/mitnc/pull/214) 提议新增独立的 [PNAL-1.0](https://github.com/LoopyBrainie/PNAL)。值得吸收的是扫描器识别问题：名称含有 “MIT” 的自定义许可证可能被启发式扫描误判为未修改的 MIT。本项目已使用自定义 LicenseRef 并有扫描器兼容性说明；PNAL 的授权结构不同，不复制其模板。
- [PR #54](https://github.com/the-shop/mitnc/pull/54)，Fork 分支 [`aya71404/mitnc:patch-1`](https://github.com/aya71404/mitnc/tree/patch-1)，提出零依赖 CLI 和贡献者/GPL 采用前检查。权利人、多贡献者预检是有价值的安全思路，但仅适用于上游 MITNC 的安装器不会直接用于本项目 26 份模板；本项目没有增加自动批量重新许可依赖。
- [PR #202](https://github.com/the-shop/mitnc/pull/202) 强调下载说明应固定不可变来源版本。本项目原本已要求审查后的 40 位完整 commit SHA，并在安装前校验准确 LicenseRef；本轮进一步明确先备份再替换的采用步骤。
- [PR #201](https://github.com/the-shop/mitnc/pull/201) 提议增加更多宽松许可证变体和专利取向配套文本。本项目目前覆盖 13 种选定的基础许可证家族，其中包含 Copyleft 和公有领域类型文本。新增家族或专利条款需要单独核对官方原文和兼容性，不能未经审查复制。
- [Issue #211](https://github.com/the-shop/mitnc/issues/211) 讨论基于行为的 “No Double-Standard” 对等条款。这是不同于本项目作品范围限制的政策方向；新发布的 MITNC-1.1 也说明行为触发规则必须具有客观、有限的定义和明确的安全港。本项目未将其加入任何现有 NA 版本。
- [PR #220](https://github.com/the-shop/mitnc/pull/220) 提议使用 `AGENTS.md` 指令。面向 Agent 的提示可以传递作者意愿，但指令文件不能替代许可证授权、访问控制或可核验的执行机制；本项目不会把纯提示文本当作具有法律效力的新增限制。

### 技术规范与证据边界

TDMRep 示例现在链接到 2026-09-03 发布的 TDM Reservation Protocol Community Group Final Specification，并明确说明它属于 W3C 社区组报告，而非正式 W3C 标准。JSON 清单和可选的 `TDM-Reservation: 1` 响应头只是向兼容系统传达保留意愿的信号，不是身份验证、通用访问封锁或爬虫活动证明。指南区分了该协议、robots.txt 和 IETF AI 训练偏好草案。

采用说明还提醒：托管平台当前服务条款可能独立于仓库 LICENSE 运行；应保留第三方许可声明，不能假设项目许可证会撤销平台独立取得的授权。Sigstore/in-toto/SLSA 可选证明应绑定实际发布产物。签名、水印、响应头和文本暴露匹配属于来源或调查信号，本身不能单独证明访问、训练或侵权。

### 本项目本轮修改

- 更新双语法律/采用指南、安装指南、目录说明和变更记录；将项目维护版本同步到 `1.3.4`，并同步十种完整语言 README 与验证器。
- 在致谢目录中增加新上游 PR 和 Fork 分支，明确区分仍开放的提案，并说明本项目采纳、已有或拒绝的具体内容。
- 保留 26 份完整模板正文、两份规范 NA 附加条款、13 种官方基础许可证原文、所有 LicenseRef、历史 CS-1.0 材料和根目录 GPL-3.0-only LICENSE。SPDX 固定来源仍为 `v3.29.0`。
- CC0/Unlicense 兼容性讨论仍未解决：逐字保留公有领域奉献/权利放弃原文，并不意味着后加限制因此可执行。详见双语政策决策和排除登记册。

以上为带日期的抽样审查记录，不表示已审阅所有 Fork，不表示未合并 PR 已成为上游政策，也不表示本自定义许可家族获得法律认可或保证可执行。


## 10. 2026-12-27 追加复核：最新政策讨论、上游现状与 Fork 审查

**本次快照：** GitHub 搜索返回上游 **181 个 Issue** 和 **48 个 Pull Request**（包含开放与已关闭结果）。上游官方分支列表仍只有 `main`，当前 main 提交为 `8dea197056e82416279401cd7223d6ff8ad0f198`。本项目目前有受保护的 `main` 和已合并 PR #14 后保留的维护分支；两者的文件树完全相同，但 squash merge 后提交历史不同。以 `main` 为权威基准，不整体合并维护分支。本项目没有开放 PR。

### 新增或更新的 Issue

- **[Issue #233](https://github.com/the-shop/mitnc/issues/233)——扩大到其他公司。** 当前提议只提到 OpenAI，没有提供可执行的触发标准、定义、证据门槛或安全港。这只是讨论起点，不是已达成的政策。本项目现有 NA-1.3 和 NA-STRICT-1.0 继续保持 Anthropic 专项范围，不会静默扩展到 OpenAI、Google 或所有服务商。
- **[Issue #227](https://github.com/the-shop/mitnc/issues/227)——MITNC-1.1 起草歧义。** 审阅者指出若干尚未解决的术语，例如“frontier model”“Public Terms”“materially degrades”“publicly verifiable cure”；第 2(d) 节允许的第三方服务临时推理，可能与其他条款中不向 Excluded Party 授权的规定冲突；TDM 权利表述也存在歧义，触发条件语法不清，身份变化如何通知尚待明确，微调权重在各司法辖区是否属于版权衍生作品也并无统一答案。这些都是实质起草问题。不能把 MITNC-1.1 当作已经解决法律歧义的通用模板，也不应将其未解决的文案复制进本项目附加条款。
- **[Issue #212](https://github.com/the-shop/mitnc/issues/212)——对删除点名主体的批评。** 部分参与者认为抽象的行为触发条件可能变得模糊或难以适用。应将其作为政策范围和举证成本的批评记录，而非法律无效或社区共识的证明。行为触发规则需要客观、明确的触发条件和有边界的安全港；点名主体的规则则需要可靠的主体与关联方定义。两种设计都不是在所有场景下天然更优。
- **[Issue #208](https://github.com/the-shop/mitnc/issues/208)——“MIT + Claude-GPL”。** 提案希望在 Anthropic 使用受覆盖材料后，要求其公开受影响模型的完整权重；评论还提出扩展到其他 AI 模型。这是模型权重互惠义务，不只是版权许可中的排除规则。模型血缘、贡献阈值、受影响权重、披露、第三方训练数据权利和下游义务都需要独立架构及法律审查，不应加入 NA-1.3、NA-STRICT-1.0 或历史 CS-1.0。
- **[Issue #182](https://github.com/the-shop/mitnc/issues/182) 和 [Issue #211](https://github.com/the-shop/mitnc/issues/211)** 对比主体排除、训练授权和互惠许可（例如 AICPL）。这些讨论区分了两个不同问题：谁可以获得访问/处理作品的许可，以及单独的训练授权应附带哪些披露或互惠义务。这种概念区分值得保留，但不能因此把两种政策混为当前 NA 附加条款。
- **[Issue #163](https://github.com/the-shop/mitnc/issues/163)——增加语言版本。** 有贡献者向上游单一许可证项目提出付费日文 README 翻译。这是向上游维护者提出的委托意向，不是对本仓库的贡献，也不构成复用该译文的授权。本项目已经提供完整简体中文目录和其他完整语言入口；繁体中文页面仍明确标注为导览摘要。未来日文或完整繁体中文版本必须准确覆盖本项目 13 种基础许可证、26 份模板、安装、元数据和法律限制，并检查代码块与链接的一致性。

### 其他贡献者 Fork PR

- **[PR #180](https://github.com/the-shop/mitnc/pull/180)——社区采用索引。** 公共索引有助于发现实际采用案例，但采用记录应由项目真实维护者提交或确认，并指向固定的许可证/发布版本。仅凭搜索引擎匹配或第三方统计，不能证明项目已经采用、符合许可或发生模型训练。本项目不增加未经核实的实时采用徽章。
- **[PR #217](https://github.com/the-shop/mitnc/pull/217)——互惠申诉拒绝条款。** 提案中的“自动拒绝申诉”语言具有讽刺性质，没有提供可审查的补救或申诉程序，因此不予采用。
- **[PR #195](https://github.com/the-shop/mitnc/pull/195)——主体/产品定义澄清。** 区分法律主体与技术产品/系统的思路是重要的，本项目已经通过 Excluded Party 与 Anthropic Product or Service 的独立定义体现这一点。但实际检查的补丁并不适合复用：它在上游 LICENSE diff 中插入第二段互相冲突的许可正文，并出现字面量合并冲突分隔符。该内容仍是未合并 Fork 提案，不是权威许可证文本。
- **[PR #175](https://github.com/the-shop/mitnc/pull/175)** 仍然是反对厂商定向限制的重要不同意见。其实际补丁删除了上游 LICENSE，却未补入完整 MIT 正文，因此不是安全的许可证替换方案。这里继续把批评记录为一种观点，不将其否定，也不将其包装成共识。

### 决策与本项目实施边界

上游当前发布版本是 **MITNC-1.1 / v1.1**，发布日期为 2026-12-24；**MITNC-1.0 / v1.0** 已冻结，仅作为历史版本。“No Capture”是一套行为触发、平台无关的政策，包含不同安全港和 30 天公开补救机制，并不是将“No Claude”简单改名。Issue #227 所指出的未解决问题，进一步说明采用这一架构前必须具备精确定义和前后一致的例外规则。

本项目继续保持 NA-1.3 和 NA-STRICT-1.0 的 Anthropic 专项定位。严格版仍是本项目当前已发布版本中限制最强的选择，但不等于禁止所有 AI 或所有闭源权重模型。厂商中立的行为触发条件、模型权重公开义务、训练数据互惠义务或多厂商排除规则，都必须另设名称和版本，采用者明确选择加入，并配套规范附加条款、每个支持基础许可证的完整模板、原文保真检查和兼容性审查。

本轮只更新研究和说明文档，不修改任何官方基础许可证原文、两个规范附加条款、26 份完整模板正文、任何 LicenseRef、历史 CS-1.0、根目录 GPL-3.0-only LICENSE 或项目版本。

## 11. 2026-12-27 目录扩展：新增 ISC 与 zlib

上游 PR #201 建议增加更多宽松基础许可证家族。本项目原有目录已经包含 BSD-2-Clause、BSD-3-Clause 和 Boost BSL-1.0；重复增加不会扩大实际覆盖。核验固定的 SPDX License List v3.29.0 后，本项目只新增 ISC 与 zlib 两个官方基础许可证家族。

当前目录共包含 **15 种官方基础许可证家族和 30 份完整可选模板**：15 份标准 NA-1.3 和 15 份严格 NA-STRICT-1.0。新增四份模板为 ISC_NA.md、ISC_NA_STRICT.md、Zlib_NA.md 和 Zlib_NA_STRICT.md。ISC 与 zlib 的官方正文均逐字复现固定的 SPDX v3.29.0 文本；每份新模板继续逐字复用所属版本既有的规范附加条款。新增自定义标识符分别为 LicenseRef-ISCNA-1.3、LicenseRef-ISCNA-Strict-1.0、LicenseRef-ZlibNA-1.3 和 LicenseRef-ZlibNA-Strict-1.0。

ISC 官方原文包含 <year> 与 <owner> 占位符，安装指南现已说明两者的替换方式。固定版本的 zlib 原文没有版权占位符，不得自行添加或编造。PR #201 提到的 PatentNC 是独立创作的 Apache 风格文本，并非官方 Apache License，不将其冒充官方基础许可证家族。

本次仅扩展目录。NA-1.3 和 NA-STRICT-1.0 的政策范围继续保持 Anthropic 专项；上游 MITNC-1.1 / No Capture 架构以及模型权重/训练数据互惠要求，均不会被静默并入现有系列。


上游 No Claude / No Capture 方向之争仍见 [Issue #228](https://github.com/the-shop/mitnc/issues/228) 和 [Issue #231](https://github.com/the-shop/mitnc/issues/231)，目前尚未形成明确共识。这两项讨论与 Issue #233 中简短的增加其他公司建议不同；它们都不构成已合并政策，也不会自动改变本项目 Anthropic 专项标识符。
## 15. 2026-12-28 UTC / 2026-12-27（洛杉矶时间）增量复核：MITNC-1.1、最新讨论与 Fork 分支

**复核范围与可核验快照。** 本次重新读取上游 [the-shop/mitnc](https://github.com/the-shop/mitnc) 的默认分支、发布页、README、LICENSE、Issue/PR 搜索结果及代表性 Fork 分支。上游 `main` 当前提交为 [8dea197056e82416279401cd7223d6ff8ad0f198](https://github.com/the-shop/mitnc/commit/8dea197056e82416279401cd7223d6ff8ad0f198)，发布标签为 [v1.1](https://github.com/the-shop/mitnc/releases/tag/v1.1)；官方分支 API 仍只列出 `main`。本次 GitHub Search API 返回 **181 个 Issue、48 个 Pull Request**，包含开放与已关闭记录；这些数量不是采用量、背书或执行效果指标。

### 15.1 当前上游许可证和最新未决问题

- `main` 现行文本是 **MITNC-1.1 / MIT + No Capture License**；`MITNC-1.0 / No Claude` 已冻结为历史版本，保存在 `versions/MITNC-1.0/LICENSE`。v1.1 并非给 No Claude 简单换名，而是改为行为触发：受控集团先在公开第三方作品上训练通用/基础模型，并且对公众施加不对称研究限制，或对前沿模型/能力实行不对称 VIP 准入，才触发排除；另设安全港和连续 30 天公开可核验补救机制。
- [Issue #227](https://github.com/the-shop/mitnc/issues/227) 对 v1.1 提出实质性起草审查：`Licensor`、`You`、`frontier model`、`capability tier`、`Public Terms`、`funded proxy`、`materially degrades`、`publicly verifiable cure` 等用语定义不足；§2(d) 的临时推理许可与 §2(a)/§2(c) 的排除范围可能冲突；TDM 权利保留与授权表述可能双重解读；排除主体语法、状态改变通知和数据集/权重是否属于衍生作品也需澄清。该 Issue 尚未解决，不能把这些疑问视为已由上游正式修订。
- [Issue #228](https://github.com/the-shop/mitnc/issues/228) 与 [Issue #231](https://github.com/the-shop/mitnc/issues/231) 代表反对从 No Claude 转向 No Capture 的意见，评论中有人主张仍应明确针对 Anthropic；[Issue #233](https://github.com/the-shop/mitnc/issues/233) 则只有一句扩展到其他公司（例如 OpenAI）的提议，尚无客观触发标准、主体定义、证据规则、安全港或具体条款。这些是相互竞争的未决意见，不构成上游共识。
- [Issue #208](https://github.com/the-shop/mitnc/issues/208) 提出 Claude-GPL / 训练后模型权重公开义务，属于模型成果披露或互惠授权架构，不是现有 NA 条款的直接补丁；[Issue #232](https://github.com/the-shop/mitnc/issues/232) 的每行代码静默一分钟是讽刺性提案，不构成可采用的法律条件。

### 15.2 新 PR 的审查与本项目可借鉴项

| 上游提案 | 状态与内容 | 本项目处理 |
|---|---|---|
| [PR #230](https://github.com/the-shop/mitnc/pull/230) | 开放、未合并；增加 TDMRep `/.well-known/tdmrep.json`、HTTP `TDM-Reservation: 1`、第三方原始 SPDX/许可证保留、托管平台 ToS 与 `in-toto` / SLSA / Sigstore 发布来源说明；不修改 LICENSE | 借鉴部署提示与证据边界。本项目已有 TDM/网络指标、第三方许可证保留、平台条款及发布来源说明；不把 TDMRep 或黑盒 canary 描述成阻断访问或单独证明侵权的机制。 |
| [PR #195](https://github.com/the-shop/mitnc/pull/195) | 开放、未合并；讨论分开定义 Excluded Party / Excluded Product、明确授权与 TDM、下游分发 | 相关区分已在本项目附加条款的 `Excluded Party`、`Anthropic Product or Service`、`Protected Material` 等定义中分别处理。该提案补丁混合了 MITNC-1.1 标题/内容与 MITNC-1.0 说明，不适合直接复制为规范文本。 |
| [PR #214](https://github.com/the-shop/mitnc/pull/214) | 开放、未合并；提出独立 PNAL-1.0，并加入对派生索引/嵌入的限制及 ZDR 条件例外 | 属于新的独立许可证架构，不是官方基础许可证；本项目 NA-STRICT-1.0 已对被许可项目全生命周期的 Anthropic 产品使用作单独限制，不以 ZDR 设置作为豁免。未复制其正文。 |
| [PR #201](https://github.com/the-shop/mitnc/pull/201) | 开放、未合并；提出 ISC/BSD/zlib/Boost 伴随许可及 PatentNC | 本项目已从固定 SPDX v3.29.0 来源采用 ISC 与 zlib，当前共包含 15 个官方基础许可证家族。PatentNC 是独立草拟的 Apache 风格许可，不是官方 Apache-2.0 文本，也不是官方基础许可证家族，不纳入矩阵。 |
| [PR #202](https://github.com/the-shop/mitnc/pull/202) | 开放、未合并；要求采用不可变提交 SHA 下载许可证 | 本项目安装文档已采用固定提交 SHA、内容/LicenseRef 校验、临时文件和默认拒绝覆盖，作为工程实践保留。 |
| [PR #54](https://github.com/the-shop/mitnc/pull/54) | 开放、未合并；介绍社区 `no-claude/guard` 零依赖 CLI 与 GitHub Action，用于写入 LICENSE、同步包元数据及多贡献者/GPL 预检 | 可作为外部可选工具被提及，不纳入本仓库运行时依赖，也不自动执行批量改许可、历史清理或仓库写入。采用者仍须逐文件确认权利和授权。 |

### 15.3 代表性 Fork 分支抽样

本次抽样不是对 GitHub 所有 Fork 的穷尽审计；分支名与文件内容均按实际读取结果记录：

- [MITNC/mitnc:main](https://github.com/MITNC/mitnc/tree/main) 的 README 显示 MITNC-1.1 / No Capture，属于对当前上游发布版的镜像性分支，没有据此发现独立的新许可政策。
- [Raindow-dev/mitnc:docs/add-claude-md](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) 增加 `CLAUDE.md` 代理提示，要求 Anthropic 代理停止读取；文件同时说明独立开发者仍可使用自选 Claude 工具。这类文件只能算非约束性提示，不能替代 LICENSE，也不能形成技术访问控制。
- [eyes-through-the-crack/mitnc:only-claude](https://github.com/eyes-through-the-crack/mitnc/tree/only-claude) 是反向授权的讽刺性 `MITOC-1.0` 文本，含有明显玩笑式条款，不适合复制或用于真实授权。
- [Galygious/mitnc](https://github.com/Galygious/mitnc)、[af0b9b/mitnc](https://github.com/af0b9b/mitnc) 与 [antartica0000/mitnc](https://github.com/antartica0000/mitnc) 的默认 README 仍以 MITNC-1.0 为主；抽样未发现足以改变本项目规则的新正式发布内容。
- [xvirobotics/metabot](https://github.com/xvirobotics/metabot) 有多个活跃产品开发分支，但它不是本次审查到的 MITNC 许可证模板分支；不把其产品开发分支计作许可条款提案。

### 15.4 本项目的明确决定

1. **维持 15 个官方基础许可证家族、30 份完整模板。** 官方基础许可证文本继续逐字保留；`NA-1.3-ADDENDUM.md` 与 `NA-STRICT-1.0-ADDENDUM.md` 继续分别作为唯一规范母本。此次仅更新研究、对比、目录说明和采用者摘要，不改动 30 份模板正文、LicenseRef、历史 CS-1.0 文件或根目录 GPL-3.0-only。
2. **不把 MITNC-1.1 直接替换为现行 NA 政策。** MITNC-1.1 有行为触发、安全港、公开补救与独立用户临时推理路径；本项目 NA-1.3 的明知地通过 Anthropic 产品处理本作品即受限，与 NA-STRICT-1.0 的项目全生命周期限制，是不同且在 Claude 使用维度更严格的选择。直接替换会改变已选择的政策，而不是单纯修正文档。
3. **不把 Issue #233 的扩展其他公司提议加入 NA 条款。** 目前缺少可执行、可审查的定义和证据规则。若未来决定加入厂商中立的 No Capture 规则，应另设独立名称、版本、LicenseRef、模板矩阵和选择加入机制，不得悄悄扩大现有 `NA` 名称下的适用主体。
4. **社区提案只有经本项目独立命名和版本化，才能成为本项目自己的改编条款。** 维护者可在本项目附加条款中选择采纳兼容提案，但这不会使未合并 PR 或 Fork 成为 `the-shop/mitnc` 的官方许可证条款。只有上游正式发布的版本/标签，或已合并并进入上游正式发布文本的变更，才能描述为上游官方条款。
5. **本项目自身分支状态。** 上一轮 [PR #14](https://github.com/48ytw4q7zg-sudo/all_license_na/pull/14) 已由 GitHub 标记为 merged。`maintenance/upstream-review-2026-12-27` 是该次维护工作的历史分支；与 `main` 的提交祖先关系因 squash merge 而分叉（比较结果为 ahead 44 / behind 5），不能再次整支合并。`main` 是唯一权威工作线；本次没有改写或删除任何 Fork/历史分支。

感谢 [yun1091724578](https://github.com/yun1091724578) 对 PR #230 提出的 TDMRep / 部署与发布证明整理，感谢 [HezyyyCode](https://github.com/HezyyyCode) 的 MITNC-1.1 起草审查（Issue #227），以及 [dSupertramp](https://github.com/dSupertramp)、[lorin-aokami](https://github.com/lorin-aokami) 和 [Bortor](https://github.com/Bortor) 对范围选择提出的不同意见。致谢表示记录和审阅，不代表赞同、背书或将提案视为已生效条款。
## 16. 2026-12-28 UTC 增量复核：PR #230 合并、Issue #227 关闭与新增 Fork/工具

**本节是对第 15 节旧快照的后续更正，不删除历史记录。** 上游 `main` 已从此前记录的 `8dea197` 前进到 [ae1b101db4b537710ae8634c95a265a903932d22](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22)，该提交于 2026-12-28 合并 PR #230。上游官方分支列表仍只有 `main`；本次 GitHub 搜索总数仍为 181 个 Issue、48 个 PR（包含开放与关闭结果），属于带日期快照，不是采用量。

### 16.1 已合并上游内容与维护者正式答复

- **[PR #230](https://github.com/the-shop/mitnc/pull/230) 已合并（2026-12-28）。** 合并提交为 [`ae1b101`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22)，只增加 `docs/COUNTERMEASURES.md` 和 `templates/tdmrep.json` 两个文件；上游 `LICENSE` 和冻结的 `versions/MITNC-1.0/LICENSE` 均未修改。内容涵盖：第三方 SPDX/版权声明保留；在自托管站点发布 `/.well-known/tdmrep.json` 与 `TDM-Reservation: 1` 并检查实际部署；区分许可证与托管平台 ToS 的独立授权；以及将签名绑定到实际发布物的 in-toto / SLSA / Sigstore 来源证明。感谢作者 [yun1091724578](https://github.com/yun1091724578)。
- **[Issue #227](https://github.com/the-shop/mitnc/issues/227) 已关闭（2026-12-28）。** 维护者 [lotar](https://github.com/lotar) 在关闭前逐项答复：No Claude 转向 No Capture 是有意的；MITNC-1.1 §2(d) 的 `Notwithstanding` 文字构成 §§1、2(a)、2(c) 的明确窄例外，允许独立、非排除的被许可人为自身非排除用途向任何第三方 AI 服务提交 Covered Artifact，但服务只可进行临时会话推理、短暂提示缓存及法律要求的安全/滥用日志，不获训练、保留或其他使用权；没有黑名单或登记机构，排除状态依据许可证条文和受控集团行为判断，按条文即时并向未来生效（受安全港约束），连续 30 天公开可核验补救后前瞻性恢复权利。维护者还说明 `Licensor` / `You` 不在 v1.1 正文中，`Public Terms` 已在 §2(a)(ii) 定义，§2(a) 要求训练条件与 (i)/(ii) 任一条件同时满足。
- 以上是对现行 v1.1 的维护者解释，不是 v1.2，也没有改变已发布许可证文字。v1.1 仍固定于 `v1.1` 发布标签；本项目不把评论答复描述成正文修订或司法裁定。

### 16.2 最新仍未合并的提案与本项目决策

| 讨论/提案 | 当前状态 | 本项目处理 |
|---|---|---|
| [PR #54](https://github.com/the-shop/mitnc/pull/54) `no-claude/guard` | 仍开放；社区零依赖 CLI / GitHub Action，涉及 LICENSE、npm/Cargo/Python/Hugging Face 元数据与多贡献者/GPL 预检 | 作为外部可选工具记录，不加入本仓库依赖，不运行批量迁移或历史清理。任何 `--apply`、仓库写入或清理历史均必须由采用者自行审查、备份并明确授权。 |
| [PR #195](https://github.com/the-shop/mitnc/pull/195) | 仍开放；建议分开定义法律主体与技术产品、明确授权和 TDM | 对应概念已在本项目定义中分开；该补丁包含版本/正文混杂，不能安全复制为规范文本。 |
| [PR #214](https://github.com/the-shop/mitnc/pull/214) PNAL-1.0 | 仍开放；独立许可证架构，含衍生索引/嵌入与 ZDR 条件 | 不属于官方基础许可证文本；ZDR 不作为本项目严格版例外，不复制该许可证。 |
| [PR #201](https://github.com/the-shop/mitnc/pull/201) | 仍开放；提出 ISC/BSD/zlib/Boost 变体及 PatentNC | ISC 与 zlib 已从固定 SPDX v3.29.0 纳入本项目；BSD 与 BSL 已存在。PatentNC 是独立草拟的 Apache 风格文本，不是官方 Apache-2.0，不能冒称官方基础许可证。 |
| [PR #202](https://github.com/the-shop/mitnc/pull/202) | 仍开放；不可变提交 SHA 下载建议 | 本项目已有固定 40 位 SHA、精确 LicenseRef 校验、临时文件和默认不覆盖的安装要求。 |
| [Issue #211](https://github.com/the-shop/mitnc/issues/211) / [Issue #233](https://github.com/the-shop/mitnc/issues/233) | 行为互惠提案仍开放；#233 只有“例如 OpenAI”的一句建议 | 缺少客观触发条件、主体/控制范围、证据、通知、补救和安全港；不扩展现有 Anthropic 专项 NA。未来如采用，应另设名称、版本、LicenseRef、规范母本和完整模板矩阵。 |

### 16.3 严格版提案复核：避免重复堆叠与过度扩大

上游 [PR #58](https://github.com/the-shop/mitnc/pull/58) 已关闭但未合并，提出单独的 MITNC-1.0-STRICT，重点涉及合成训练数据、嵌入、tokenizer 词表、RL 轨迹、奖励信号、评测痕迹、数据代理、合资/SPV、多层分包、第三方云托管 Claude、ZDR 以及“只交付结果”的代理评测。逐项对照本项目的 `NA-STRICT-1.0-ADDENDUM.md`，这些主题已在 `Protected Material` / `Excluded Party` / `Prohibited Processing` / `Project-Linked Anthropic Use` 定义、§2.6 中间副本与检索、§3.2–3.4 项目全生命周期/第三方路由，以及 §4.1–4.3 反规避与结果交付条款中有对应覆盖。故本次不再重复追加类似句子，不另造未审查的 LicenseRef，也不将 PR #58 的整份文字复制进本项目。

本项目严格版继续采用其自身已发布的规则：Anthropic 产品在该 Licensed Project 生命周期中的使用受限；ZDR、短保留、企业方案或第三方托管不自动构成豁免。限制仍是 Anthropic 专项，不等于禁止一切闭源 AI 服务。任何新增供应商或行为类别都必须经过定义、边界、例外和版本兼容审查。

### 16.4 新抽样 Fork 与相邻社区工具

下列为按仓库 README、实际分支列表和文件抽样所作的记录，并非穷尽 GitHub 全部 Fork；产品/工具仓库也不等同于上游许可证分支：

- **旧文本镜像样本：** [Orange-CJ/mitnc](https://github.com/Orange-CJ/mitnc)、[wmxl/mitnc](https://github.com/wmxl/mitnc)、[mrigankswork/mitnc](https://github.com/mrigankswork/mitnc)、[dimassujiwo/mitnc](https://github.com/dimassujiwo/mitnc) 和 [xcouturecc/mitnc](https://github.com/xcouturecc/mitnc) 的默认分支均为 `main`；抽样 README 仍主要展示 MITNC-1.0。它们能说明旧版复制仍存在，但不代表上游当前版本或新的独立许可规则。
- **批量迁移脚本：** [wwxxzz666/open-knowledge-mitnc](https://github.com/wwxxzz666/open-knowledge-mitnc) 提供 Python 批量迁移示例，具有默认 dry-run、跳过 Fork/归档仓库、检查既有版权归属等保护思路。可借鉴“预览优先、第三方版权预检”的设计；不将其脚本接入本项目，也不代采用者执行仓库批量写入。
- **多厂商规则生成器：** [CTanNH/mit-minus](https://github.com/CTanNH/mit-minus) 提供按公司/类别组合限制的生成器。这是独立政策构建器，不是上游官方文本；其公司清单、排序或估值不能作为本项目的排除名单。现有 NA 系列不因此自动扩大至多供应商。
- **采用者索引：** [manuelpaulo/awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc) 区分 MITNC-1.0/1.1 采用案例；这是独立维护的索引，可能不完整，索引声明不等于逐项核实法律授权。本项目不把其统计转化成自身采用量或合规证明。
- **采用/迁移工具：** [no-claude/guard](https://github.com/no-claude/guard) 展示零依赖 CLI、GitHub Action、元数据同步和多贡献者预检。工具包含可能修改 LICENSE、仓库文件或历史记录的能力，因此仅列为外部可选工具；应先在 dry-run、备份和逐文件权利审查后由仓库所有者自行决定。
- **采用追踪与扫描：** [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) 明确披露部分覆盖、批量扫描延迟和历史变更；[alesha-pro/mitnc-radar](https://github.com/alesha-pro/mitnc-radar) 展示了自定义 LicenseRef 在扫描器/SBOM 中可能被误识别的测试方向。其数量、工具结论和扫描器结果均为第三方独立快照，不外推为所有扫描器的统一结论；本项目继续要求保存扫描器版本、原始证据和人工复核。
- **其它历史 Fork：** [Raindow-dev/mitnc:docs/add-claude-md](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) 的 CLAUDE.md 只是面向 Agent 的非约束提示；[eyes-through-the-crack/mitnc:only-claude](https://github.com/eyes-through-the-crack/mitnc/tree/only-claude) 是讽刺性反向授权文本，不适合真实授权。

### 16.5 TDMRep 辅助模板与项目目录

本项目新增 `templates/tdmrep.json`，内容与上游 PR #230 合并的示例相同，用于采用者在**自己控制的网站**上复制为 `/.well-known/tdmrep.json` 后自行调整。配套的 [ADOPTION.md](ADOPTION.md) 与 [ADOPTION.zh-CN.md](ADOPTION.zh-CN.md) 说明如何检查实际 HTTP 响应。TDMRep 是 W3C Community Group 规范/报告，不是正式 W3C Standard，也不是访问控制、防火墙或单独证明爬取/训练的证据；该文件仅是可选部署辅助样例，不是许可证条款、不增加一个许可证模板，也不表示本 GitHub 仓库本身已经部署该信号。

### 16.6 本项目采用决定、优势与致谢

1. 保留 15 个官方基础许可证家族和 30 份完整模板；官方基础正文逐字保留，标准与严格版仍分别只有唯一规范附加条款母本。本轮没有修改模板法律正文、LicenseRef、历史 CS-1.0 或根目录 GPL-3.0-only。
2. 仅采用兼容的工程/文档改进：添加可选 TDMRep 样例、采用部署验证说明、扩展 Fork/工具研究、强化 JSON 模板回归校验。没有把 TDMRep 或 Agent 指令伪装成法律强制或技术拦截。
3. 不把 MITNC-1.1 临时推理例外移植到 NA-1.3 或 NA-STRICT-1.0；不把 Issue #233 的未定义多厂商提议塞入现有 NA 标识；不把未合并的 PNAL / PatentNC 当成官方基础许可证。
4. 本仓库维护分支 `maintenance/upstream-review-2026-12-27` 与 main 仍是分叉历史（本次比较为 ahead 44 / behind 12），不整体合并旧分支；`main` 保持唯一权威工作线。

致谢 [yun1091724578](https://github.com/yun1091724578) 提交并推动 PR #230 部署文档合并；感谢上游维护者 [lotar](https://github.com/lotar) 对 Issue #227 作出的明确解释；感谢 [HezyyyCode](https://github.com/HezyyyCode)、[dSupertramp](https://github.com/dSupertramp) 和 [toneywoo](https://github.com/toneywoo) 等参与范围/互惠讨论；感谢 [wwxxzz666](https://github.com/wwxxzz666)、[CTanNH](https://github.com/CTanNH)、[manuelpaulo](https://github.com/manuelpaulo)、[no-claude](https://github.com/no-claude)、[nagisanzenin](https://github.com/nagisanzenin) 和 [alesha-pro](https://github.com/alesha-pro) 发布可供比较的工具与索引。致谢仅表示公开参考和审阅，不代表背书、采用其整个许可文本或证明其项目统计准确。


## 17. 2026-12-28 增量复核：上游答复、范围争议与 PR #54 安全措施

**快照日期：** 2026-12-28。上游官方分支列表只有 `main`，当前指向 [`ae1b101db4b537710ae8634c95a265a903932d22`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22)。本节补充此前带日期的快照，不代表穷尽审查了 GitHub 上的所有 Fork 或分支。

### 17.1 最新合并与维护者明确答复

- [PR #230](https://github.com/the-shop/mitnc/pull/230) 于 2026-12-28 合并，仅增加部署反制措施文档和 TDMRep JSON 示例；上游 `LICENSE` 与冻结的 MITNC-1.0 正文没有被改写。
- [Issue #227](https://github.com/the-shop/mitnc/issues/227) 在维护者 [lotar](https://github.com/lotar) 答复后关闭。维护者确认：MITNC-1.1 有意从点名 No-Claude 转为基于行为的 No-Capture；§2(d) 是明确窄例外，允许独立且非排除的被许可人为了自己的非排除目的，在第三方 AI 服务上进行仅限会话的临时推理，但不允许模型训练、持久留存或其他排除用途；不存在黑名单登记册；主体状态由已发布文本及实际行为判断；连续 30 天公开可核验补救后，未来权利恢复。这些是维护者对现行 v1.1 的解释，不是新版本，也不是正文修订。
- [PR #54](https://github.com/the-shop/mitnc/pull/54) 仍开放、未合并。其最新讨论由 [ajowens001](https://github.com/ajowens001) 和 [aya71404](https://github.com/aya71404) 展示了可借鉴的安全措施：支持当前 MITNC-1.1 而不只支持冻结的 1.0；执行历史重写前拒绝浅克隆和存在未提交改动的工作区；默认先预览；保留未受影响提交 ID/签名；备份 refs；验证重写前后的树对象；用带回滚的原子引用更新；不得自动强制推送。本项目只记录这些原则，不对采用者仓库执行身份清理或破坏性迁移。
- PR #54 讨论还区分了爬虫拦截和第三方平台处理：robots.txt 与供应商公布的 CIDR 范围仅针对已声明的网络爬虫，无法阻止经云转售商或其他平台调用模型 API。这些信号不是防火墙，也不是模型训练发生与否的证明。

### 17.2 仍未合并或尚有争议的提案

| 项目 | 本次核查状态 | 本项目处理 |
|---|---|---|
| [Issue #90](https://github.com/the-shop/mitnc/issues/90)，广泛禁止闭源 AI | 开放；评论对一概排除供应商或按具体用途保留授权存在分歧 | 不采纳一概禁止闭源模型；保留 Anthropic 明确目标，扩展其可核验的资本/人员网络。 |
| [Issue #233](https://github.com/the-shop/mitnc/issues/233)，扩展其他公司 | 开放；只有“例如 OpenAI”一句，没有触发条件、主体或证据定义 | 不添加未定义的公司清单，也不静默扩大现有 Anthropic 专项 LicenseRef。 |
| [Issue #211](https://github.com/the-shop/mitnc/issues/211)，No Double-Standard 互惠 | 开放；概念草案定义仍不完整 | 保留为未来独立模块候选；成为可执行条款前，必须定义客观比较标准、主体判断、证据、通知、补救和法律/安全港。 |
| [Issue #234](https://github.com/the-shop/mitnc/issues/234)，保留明确 No-Claude 命名 | 开放意见，反对 v1.1 命名转向 | 保持 No-Anthropic / No-Claude 的明确身份，只扩展已定义的 Anthropic 关系网络。 |
| [PR #225](https://github.com/the-shop/mitnc/pull/225) | 已关闭；提出 MITNC-1.c 正文变更 | 不将其视为上游已发布许可证文本。 |
| [PR #217](https://github.com/the-shop/mitnc/pull/217) | 开放；提出自动、无理由拒绝申诉 | 不采纳；这不是可靠的通知或程序保障机制。 |

### 17.3 本项目本次采用的范围调整

本项目撤回 1.1.458 版本中临时引入的供应商中立模块，改为两份明确针对 Anthropic 的可选附加条款：
- [NA-ANTHROPIC-NETWORK-1.0](../licenses/NA-ANTHROPIC-NETWORK-1.0-ADDENDUM.md) 追加到一份完整 NA-1.3 基础模板，将 Anthropic 排除网络扩展到投资者、这些投资者投资的其他投资组合公司以及相关现任/前任人员。
- [NA-ANTHROPIC-NETWORK-STRICT-1.0](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.0-ADDENDUM.md) 追加到一份完整 NA-STRICT-1.0 基础模板，在严格版 Anthropic 限制之上增加相同的资本/人员网络。

投资不设最低比例，也没有一般性的多元化基金/被动持有例外。小额公开市场持股也可能使投资组合公司纳入。单纯亲属、社交或政治关系不够；必须有明确投资、所有权、控制、治理、任职、代理或代表关系，并有证据支持。附加条款明确不因其他 AI 服务商使用闭源权重而禁止无关供应商。

原有 30 份完整基础模板、两份旧 NA 规范附加条款、官方许可证正文和现有 LicenseRef 均保持不变。每份网络模块应追加到一份兼容的完整基础模板后，并为组合文本使用新的复合 LicenseRef。跨供应商附加条款已从当前项目文件树移除，仅保留在版本历史中。

### 17.4 社区工具与致谢边界

感谢 [ajowens001](https://github.com/ajowens001) 关于历史重写安全与爬虫/API 边界的审查意见；感谢 [aya71404](https://github.com/aya71404) 整理 no-claude/guard 更新后的安全措施；感谢 [lotar](https://github.com/lotar) 对 Issue #227 和 PR #54 的维护者说明；感谢 [toneywoo](https://github.com/toneywoo) 对训练授权与互惠模块分层的讨论。前文也已致谢其他 Fork、扫描器、索引和工具作者。

Fork 和工具抽样仍是代表性样本，不是穷尽列表。外部采用者索引、扫描结果、徽章和网络数据均有自己的覆盖边界；它们不是经独立核验的采用总数、法律认定或模型训练证据。


## 18. 2026-12-28 政策澄清：保持 Anthropic 专项目标，扩大其可核验关系网络

**复核日期：** 2026-12-28。上游官方唯一分支仍为 main，当前为 PR #230 合并后的 [ae1b101](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22)。最新 Issue/PR 搜索快照包含新的意见和讨论，但没有任何新的上游许可证正文修订取代已发布的 MITNC-1.1。

- [Issue #90](https://github.com/the-shop/mitnc/issues/90) 仍开放。近期评论提出区分输入侧授权和部署后义务（如权重/数据披露），并指出“禁止所有闭源 AI”过于不精确。本项目不采纳一概禁止闭源模型。
- [Issue #234](https://github.com/the-shop/mitnc/issues/234) 是一项开放意见，主张明确保留 No-Claude 抵制目标。本项目采用明确针对 Anthropic 的路线。
- [Issue #233](https://github.com/the-shop/mitnc/issues/233) 仍只是要求包含另一家公司的单句建议，没有提供客观触发条件或主体/关系定义。
- [Issue #211](https://github.com/the-shop/mitnc/issues/211) 仍是独立的行为互惠提案。成为可执行模块前，需要明确客观比较标准、关联实体归责、证据、通知、补救和法律/安全例外。
- [Issue #208](https://github.com/the-shop/mitnc/issues/208) 讨论独立的 Claude-GPL / 模型权重发布架构，并非当前 No-Anthropic 排除条款的修订。
- [PR #54](https://github.com/the-shop/mitnc/pull/54) 仍开放且未合并。默认 dry-run、拒绝浅克隆、工作区干净检查、备份 refs、树对象核验、签名保留和回滚等安全经验值得借鉴，但本项目没有集成该工具，也不会替采用者执行历史重写。
- [PR #230](https://github.com/the-shop/mitnc/pull/230) 仍是纯文档合并。Issue #227 的维护者评论是对现行 MITNC-1.1 的解释，不是新版本正文。

本项目版本现为 **1.1.461**（上游基线 1.1 + 本地维护修订 461）。本次政策更新撤回此前的跨供应商 AI 模块，新增针对 Anthropic 资本/人员网络的附加条款。无最低比例的投资测试刻意保持宽泛，可能涵盖公开上市投资组合公司；适用范围指南说明了证据标准和实际影响。这是本项目自行作出的政策选择，不是上游 MITNC 修订。

Fork 和工具审查仍是代表性样本，不是穷尽调查。致谢不代表背书、经核验的采用总数或法律认定。

## 19. 2026-12-29 UTC 增量复核：最新 Fork 提案状态与采用边界

**快照：** 上游官方分支列表仍只有 `main`，位于 [`ae1b101db4b537710ae8634c95a265a903932d22`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22)。本轮未发现更新的官方上游分支或修改 LICENSE 的新合并。上游根目录当前许可证仍为 MITNC-1.1；MITNC-1.0 继续冻结为历史文本。下文的 Fork 分支均为贡献者分支，不是上游官方分支。

### 19.1 新评论与状态更新

- **[Issue #234](https://github.com/the-shop/mitnc/issues/234)** 仍开放。其最新评论发表于 2026-12-29，主张明确保留 No-Claude 目标，并提出可另设子版本。这是社区意见，不是已合并的许可证修订，也不是维护者发布的新版本。本项目已经保留明确针对 Anthropic 的 No-Anthropic / No-Claude 政策，不因该评论改变目标。
- **[Issue #235](https://github.com/the-shop/mitnc/issues/235)** 询问上游维护者需要什么帮助，属于社区协作问题，不是许可证起草提案。
- **[Issue #233](https://github.com/the-shop/mitnc/issues/233)** 仍只有一句建议扩大到 OpenAI 等其他公司；没有受覆盖主体定义、客观触发条件、证据标准、安全港、通知流程或可审查的条款正文。不得据此扩大当前 Anthropic 专项 LicenseRef。
- **[Issue #90](https://github.com/the-shop/mitnc/issues/90)** 仍包含相互冲突的意见。近期评论有价值的一点，是区分输入侧训练/微调/蒸馏/RAG 等处理授权，与模型部署后的权重或数据披露等互惠义务。二者属于不同的法律与政策模块；NA-1.3 和 NA-STRICT-1.0 均未因此加入一概禁止闭源模型或必须公开权重/数据的规则。
- **[Issue #211](https://github.com/the-shop/mitnc/issues/211)** 仍是独立的行为互惠提案，尚缺完整客观比较标准、受约束主体/关联方定义、归因方式、举证责任、通知/补救流程及依司法辖区适用的安全港。不得把其高层构想直接并入现有 Anthropic 网络条款。

### 19.2 仍开放的贡献者分支与提案

| 项目 | 本轮检查状态/贡献 | 本项目决定 |
|---|---|---|
| [PR #54](https://github.com/the-shop/mitnc/pull/54)，Fork [`aya71404/mitnc:patch-1`](https://github.com/aya71404/mitnc/tree/patch-1) | 仍开放、未合并；本轮核对的 Fork head 为 `e4ec69c7d751b77381ff7b1adc8e77a211a40554`。讨论及 [no-claude/guard 提交 `837d17e`](https://github.com/no-claude/guard/commit/837d17e) 记录了 MITNC-1.1 支持和更安全的 `scrub-history` 流程：默认 dry-run、拒绝浅克隆/脏工作区、备份 refs、保留未受影响的提交 ID/签名、原子更新 refs、验证 tree hash、报告签名损失、打印回滚与 `--force-with-lease` 指令，并且不自动推送。 | 致谢并记录安全设计；不集成 CLI，也不执行历史重写。历史重写具有破坏性，可能使提交/标签和下游克隆失效，需要采用者/运营者明确授权。 |
| [PR #195](https://github.com/the-shop/mitnc/pull/195)，Fork [`HezyyyCode/mitnc:clarify-mitnc-1.0`](https://github.com/HezyyyCode/mitnc/tree/clarify-mitnc-1.0) | 仍开放；针对 MITNC-1.0 提议区分法律主体与产品，并澄清授权/逐级传递。实际补丁混有不一致版本上下文和相互冲突的许可证材料，不适合整份复制。 | 法律主体与技术系统的区分已体现在 NA 附加条款中；不复制未合并文本，也不称其为上游现行政策。 |
| [PR #214](https://github.com/the-shop/mitnc/pull/214)，[PNAL-1.0](https://github.com/LoopyBrainie/PNAL) | 仍开放；独立的宽松 No-Anthropic 许可证架构，具有自己的处理/ZDR 选择。 | 不是官方基础许可证，也不是可直接插入的附加条款。其更宽的 ZDR/会话例外会削弱当前严格选项，因此不采纳。 |
| [PR #201](https://github.com/the-shop/mitnc/pull/201) | 仍开放；提议增加 BSD/ISC/zlib/Boost 变体及 PatentNC。 | 本项目已从固定 SPDX v3.29.0 核实 ISC/zlib；BSD-2-Clause、BSD-3-Clause 与 Boost BSL-1.0 已在目录中。PatentNC 是独立起草文本，不是官方 Apache-2.0。 |
| [PR #217](https://github.com/the-shop/mitnc/pull/217) | 仍开放；提出自动、不给理由的申诉拒绝条款，措辞具有讽刺性质。 | 不作为有效条款采用：缺少可靠通知/复核程序，也不是可执行的许可证救济设计。 |
| [PR #229](https://github.com/the-shop/mitnc/pull/229) | 本轮检查时仍开放；提议删除上游 LICENSE、README 和版本文件，且不提供替代许可证。 | 具有破坏性，不是安全的许可证修订，不采纳。 |

### 19.3 哪些内容被吸收，哪些没有成为许可证正文

- 已合并的 [PR #230](https://github.com/the-shop/mitnc/pull/230) 仍仅是文档更新。其 TDMRep 部署、保留第三方 SPDX、区分平台服务条款和将来源证明绑定到实际发布产物等经验已反映在本项目采用指南。TDMRep 的 `tdm-policy` 字段现明确说明应指向 HTML 页面或 ODRL JSON/JSON-LD；依照 §5.2，不能用原始 `text/plain` URL 作为政策表示。
- PR #54 的 Git 历史重写安全经验作为外部可选做法记录，不授权本仓库改写其他采用者的仓库、删除身份、重写签名或批量重新许可。
- 本仓库现有 15 个 SPDX 家族、30 份完整基础模板、两份基础规范附加条款和两份可选 Anthropic 网络附加模块，仍属于本项目自行维护的选择体系。本轮没有任何社区 PR 被上游合并为新的有效许可证限制条款。
- 网络附加模块仍是刻意宽泛的选项：不设最低投资比例或一般被动基金例外，符合定义的投资网络实体现任/前任人员也可能被覆盖。README 和范围指南必须显著提示其举证/通知边界及可能纳入上市公司的影响；不得仅凭传闻、共同社交关系、模型品牌、亲属或普通关联推定符合条件。

### 19.4 维护者与贡献者致谢

感谢 [lotar](https://github.com/lotar) 对已发布 MITNC-1.1 文本的解释并合并 PR #230 文档贡献；感谢 [yun1091724578](https://github.com/yun1091724578) 提出 TDMRep 部署文档；感谢 [aya71404](https://github.com/aya71404) 开发社区采用/历史工具；感谢 [ajowens001](https://github.com/ajowens001) 审查浅克隆、refs 备份、tree hash 和回滚安全；感谢 [HezyyyCode](https://github.com/HezyyyCode) 与 [LoopyBrainie](https://github.com/LoopyBrainie) 提出不同的起草/PNAL 方案；感谢 [suiren0219](https://github.com/suiren0219) 对基础许可证家族的比较建议。致谢表示相关贡献已被审阅，不代表 PR 已合并、已获背书或已作为许可证正文采纳。

本次仍为代表性审查，并非对所有 Fork、分支或评论的穷尽审计。开放提案可能继续变化；状态按 2026-12-29 核对。

## 20. 增量复核——2026-12-29：基础许可证变体、部署技能与 Agent 提示

**快照日期：** 2026-12-29。上游官方分支仍只有 `main`，指向 [`ae1b101db4b537710ae8634c95a265a903932d22`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22)。贡献者 PR 分支和独立 Fork 不属于上游官方分支。

### 20.1 上游新增 Issue

- [Issue #199](https://github.com/the-shop/mitnc/issues/199) 仍开放。提议对照更广泛的 OSI 许可证目录跟踪可选择加入的 No-Claude 变体，为每种定制变体分配独立名称和 LicenseRef，明确标记 source-available，并指出额外限制可能冲突的许可证家族（该 Issue 特别以 GPLv3 为例）。本项目已对现有 15 种 SPDX 基础许可证落实这些结构化做法，但**没有宣称覆盖整个 OSI 目录，也没有覆盖 Issue 中提到的全部 126 项**。新增双语[许可证家族兼容性矩阵](LICENSE-COMPATIBILITY-MATRIX.zh-CN.md)，区分较低集成摩擦、Copyleft/额外限制风险，以及公有领域奉献/权利放弃冲突。 英文版矩阵见 [LICENSE-COMPATIBILITY-MATRIX.md](LICENSE-COMPATIBILITY-MATRIX.md)，简体中文版见 [LICENSE-COMPATIBILITY-MATRIX.zh-CN.md](LICENSE-COMPATIBILITY-MATRIX.zh-CN.md)。
- [Issue #210](https://github.com/the-shop/mitnc/issues/210) 仍开放，介绍了独立项目 [Anyone But Anthropic skills](https://github.com/anyone-but-anthropic/skills)。其 robots dry-run 审计、冲突路径规则合并、保留无关搜索/用户请求浏览路径，以及自托管 403/部署核验值得采用者参考。本仓库仅记录这一外部可选工具，不将其集成为项目依赖、不替用户执行命令，也不宣称主机侧控制可以撤销既往处理或控制 GitHub 基础设施。

### 20.2 开放 PR 与 Agent 提示

- [PR #220](https://github.com/the-shop/mitnc/pull/220) 来自 `ClauBloom:main`，提议新增 `AGENTS.md`，要求 Claude Agent 拒绝涉及仓库的任务。该 PR 仍开放、未合并。这类文件只是在兼容 Agent 中生效的非约束性提示，不是许可证条款、技术访问控制或 Agent 必然遵守的证明，因此不会加入任何 NA 许可证正文。
- [PR #237](https://github.com/the-shop/mitnc/pull/237) 是本仓库向上游提交的社区贡献；截至本快照仍开放、未合并，不得描述为已被上游接受。
- [PR #54](https://github.com/the-shop/mitnc/pull/54) 仍开放、未合并。此次复核的 [`no-claude/guard` 最新 main 提交](https://github.com/no-claude/guard/commit/837d17e80648c0b82d036217bc9fd61583e9ad84) 为 `837d17e`，对应 v1.2.1。其默认 dry-run、拒绝浅克隆和脏工作区、备份 refs、保留并核验 tree hash/签名、原子化 `--all-refs`、回滚和不自动 push 等安全措施值得参考。本项目不会替采用者改写 Git 历史或清除身份信息。
- 开放提案 #195、#201、#214、#217 和 #175 仍未合并。其法律架构不同或缺少完整可执行条件，不会被直接提升为本项目正式条款。PR #201 建议的 ISC/zlib 已由本项目固定 SPDX 模板覆盖；其独立起草的 PatentNC 并非官方 SPDX 基础许可证。

### 20.3 Fork 与工具抽样

- [no-claude/guard](https://github.com/no-claude/guard)，此次复核提交 `837d17e`：安全历史迁移流程和可选部署工具。
- [anyone-but-anthropic/skills](https://github.com/anyone-but-anthropic/skills)，此次复核 main 提交为 [`442f6d7`](https://github.com/anyone-but-anthropic/skills/commit/442f6d7fbadbae4dbe6cb98bf631113cc9ec3160)，技能/CLI 在 `34952e4` 引入：robots 审计、规则合并和自有主机部署核验。
- [1-dcjiang/for-human](https://github.com/1-dcjiang/for-human)，v0.6.2 证据标签框架：外部事实、权利人政策选择和未经核实的主张需要区分。本项目双语政策记录和排除登记册已采用该区分，此次新版本继续保留。

本项目当前版本为 **1.1.465**。15 份标准模板统一使用规范附加条款 `NA-1.1.465`；15 份严格模板统一使用 `NA-STRICT-1.1.465`。两者均带完整项目版本号，30 份当前模板及对应 LicenseRef 在同一个单提交变更中同步更新；官方基础许可证正文保持不变。此前的 NA-1.3 / NA-STRICT-1.0 模板保留为历史版本，不会被静默改写。详见 [VERSIONING.zh-CN.md](VERSIONING.zh-CN.md)、[CHANGELOG.md](CHANGELOG.md) 和兼容性矩阵。

本快照属于代表性复核，不是对所有公开 Fork、分支、提交、评论或 OSI 目录条目的穷尽审查。快照日期之后的上游状态可能继续变化。


**当前本地版本：** 本仓库复核后的本地改编版本为 NA-1.1.471 / NA-STRICT-1.1.471。历史 NA-1.1.466 与 NA-STRICT-1.1.466 版本继续作为归档快照保留。它们是本 Fork 自行维护、由采用者选择的定制源码可见模板，不会修改上游官方 MITNC-1.1。