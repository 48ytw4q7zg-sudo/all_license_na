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

- 根目录 [LICENSE](LICENSE) 是标准 **GPL-3.0-only**，用于本仓库中由相关权利人授权的项目材料。
- 13 个 NA-1.3 模板是自定义 source-available 文本：它们保留对应的原始许可证文本，并增加 NA-1.3 条件；不得仅用原始 MIT/GPL/Apache SPDX ID 标识整个组合文本。
- [GPL-3.0_NA.md](GPL-3.0_NA.md) 的自定义标识为 **LicenseRef-GPL-3.0NA-1.3**，不是标准 GPL-3.0。GPLv3 第 7、10 条对额外条款和进一步限制有约束；不能把根 GPL-3.0-only 与 GPL-3.0NA 描述为同一份代码上无冲突叠加的累计双许可。
- 这两个授权轨道可以在同一项目生态中分别提供，但须对应不同作品、不同权利人的独立授权，或明确的替代授权选择；若接收者已经可依标准 GPL-3.0 行使权利，README 不能声称 NA 条款自动缩窄该标准授权。
- 当前 13 个基础模板为 NA-1.3。MITna-cs.md 和 NA-CS-1.0-addendum.md 是旧版 NA-1.2 + CS-1.0 材料，不是当前基础模板的追加条款。
- 仅对自己拥有或获授权的权利使用模板；第三方依赖、原作者权利、已作出的不可撤销授权或公有领域材料不能被 README 或新模板凭空重新授权。
- 本记录不提供法律意见。实际采用前应审阅完整许可证，并让熟悉相关司法辖区的专业律师判断可执行性。

## 6. 版本、来源与致谢

- 项目版本：**1.3.1**（三个以点号分隔的数字；本次文档更新不改变版本）。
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

- [Issue #14](https://github.com/the-shop/mitnc/issues/14) 的评论指出，Opus、Sonnet、Mythos、Fable 等名称是模型/产品名称，不应被直接当成 Anthropic 企业关联实体。当前 [MIT_NA.md](MIT_NA.md) 已分别定义 **Anthropic Group** 与 **Anthropic Product or Service**，并明确这些名称只有在指代 Anthropic 模型或产品时才属于产品范围；名称本身不会创建新的公司关联关系。**已覆盖，不重复修改。**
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
