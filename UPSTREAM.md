# 上游审查、分支比较与致谢

审查日期：2026-12-20。原始上游：[the-shop/mitnc](https://github.com/the-shop/mitnc)。本项目：[all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na)。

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
- [GPL-3.0na.md](GPL-3.0na.md) 的自定义标识为 **LicenseRef-GPL-3.0NA-1.3**，不是标准 GPL-3.0。GPLv3 第 7、10 条对额外条款和进一步限制有约束；不能把根 GPL-3.0-only 与 GPL-3.0NA 描述为同一份代码上无冲突叠加的累计双许可。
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
