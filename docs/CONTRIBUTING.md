# 参与贡献 / Contributing to all_license_na

**项目范围：** 本仓库是一个官方许可证 Markdown 改编模板库。用户自行选择其中一份完整模板，并将其作为自己作品的许可证使用。本项目不提供运行时软件、面向采用者执行的安装器或技术拦截器。贡献范围包括许可证正文与配套文档，以及仅用于本仓库自身验证的测试、校验脚本和 GitHub Actions CI；这些 QA 工具不得被宣传为访问阻断功能。

**最重要的两条规则：**

1. 每份模板中的 **Original License Text 必须与对应官方/权威来源逐字一致**。不得改写、删节、重新格式化后造成文本变化，也不得擅自替换官方版权、专利、免责声明或条件。
2. **项目改编条款按版本统一维护。** 13 份 NA-1.3 模板必须逐字使用 [NA-1.3-ADDENDUM.md](../licenses/NA-1.3-ADDENDUM.md) 的完整内容；13 份 NA-STRICT-1.0 模板必须逐字使用 [NA-STRICT-1.0-ADDENDUM.md](../licenses/NA-STRICT-1.0-ADDENDUM.md) 的完整内容。不得按基础许可证家族私自增加、删除或改写共同条款。

本项目由采用者自行选择完整许可证。NA-1.3 与 NA-STRICT-1.0 是两个不同的选择，不是同一副本上的累计条款。

## 1. 允许的贡献范围

| 贡献 | 是否接受 | 要求 |
|---|---|---|
| 修正许可证 Markdown 中的排版、链接或错字 | 接受 | 不得改变官方原文或改编条款的法律含义 |
| 新增一种基础许可证家族的完整模板 | 接受 | 官方原文逐字核实，并追加所选版本的规范附加条款 |
| 修订共同改编条款 | 接受审查 | 必须修改该版本的唯一规范母本，并在同一变更中同步全部 13 份模板 |
| README、法律边界、贡献说明、目录、致谢及研究记录 | 接受 | 必须准确、可核验，不得夸大法律效力或虚构背书 |
| 本仓库自身的校验脚本、离线测试和 CI 工作流 | 接受审查 | 仅限验证许可证原文、统一附加条款、文档和安全安装示例；不得收集不必要的个人数据或访问内容 |
| 面向采用者的运行时程序、自动安装器、爬虫拦截器、平台/服务部署集成 | **不在本项目范围内** | 本项目是许可证模板与文档库，不是执行工具或网络防火墙 |

## 2. 必须保留的来源和作者归属

复制、改编或再分发本项目的 NA 模板文本时，应按所选完整模板的归属及逐级传递条款保留必要信息。项目统一归属说明为：

```text
Based on all_license_na: https://github.com/48ytw4q7zg-sudo/all_license_na
Author of this NA edition: Qxw
Upstream concept: MIT + NO CLAUDE / NO ANTHROPIC licensing approach, The Shop — https://github.com/the-shop/mitnc
```

同时必须：

- 保留官方基础许可证的完整原文、版权声明、专利条款、条件和免责声明；
- 保留所选版本的完整共同附加条款、独立自定义 `LicenseRef-` 和来源信息；
- 保留原始许可证的权利人信息，不得把原文作者写成本项目作者；
- 不得宣称 SPDX、OSI、上游 The Shop 或本项目以外的组织认可或审查了定制组合文本；
- 不得把 NA-1.3 的附加条款追加到 NA-STRICT-1.0，反之亦然；
- 历史 NA-1.2 + CS-1.0 仅保留为独立历史选择，不得混入当前两套模板。

## 3. 新增或修改模板的步骤

1. 在自己的 Fork 中创建分支。任何人都可以公开 Fork、提交 Issue，并通过 Pull Request 提交改进；不需要获得本仓库 main 的直接写入权限。
2. 从 SPDX License List 或原始许可证维护方的权威发布来源，确定确切的基础许可证和文本版本。
3. 选择对应版本：NA-1.3 或 NA-STRICT-1.0。两者只能选择其一。
4. 复制对应完整模板的结构，**不得修改官方原文区段**。
5. NA-1.3 模板必须完整追加 [NA-1.3-ADDENDUM.md](../licenses/NA-1.3-ADDENDUM.md)；NA-STRICT-1.0 模板必须完整追加 [NA-STRICT-1.0-ADDENDUM.md](../licenses/NA-STRICT-1.0-ADDENDUM.md)。不得家族化改写，也不得只挑选其中部分条款。
6. 使用唯一且准确的自定义 `LicenseRef-`。完整组合文本不得仅用原始 SPDX 标识代替。
7. 同步更新英文和简体中文许可证矩阵、项目目录说明、法律边界说明及致谢（仅在确有新增来源时）。
8. 提交 Markdown 文件变更并发起 Pull Request，明确列出：官方原文来源、文本版本/来源日期、使用的规范附加条款、原文未改动的核验结果，以及新增的自定义标识。

## 4. 修改共同附加条款的规则

### NA-1.3

[NA-1.3-ADDENDUM.md](../licenses/NA-1.3-ADDENDUM.md) 是 13 份 NA-1.3 模板的规范母本。任何对 NA-1.3 改编条款的修改，都必须先更新该母本，再将完全相同的完整文本同步到 13 份 NA-1.3 模板。

### NA-STRICT-1.0

[NA-STRICT-1.0-ADDENDUM.md](../licenses/NA-STRICT-1.0-ADDENDUM.md) 是 13 份 NA-STRICT-1.0 模板的规范母本。任何对严格版共同条款的修改，都必须先更新该母本，再将完全相同的完整文本同步到 13 份严格模板。

不得只修改 MIT、GPL、Apache、BSD、CC0 或其他某一种基础家族的共同条款副本。若确实需要不同政策，应另行命名新版本、新的 `LicenseRef-` 和独立完整模板集，而不是在某一份模板中偷偷加入额外限制。

## 5. 法律与来源边界

- 仅对自己拥有或获授权许可的权利采用模板。
- 仓库所有者、维护者、上传者、员工、雇主或贡献者，不会仅因其身份自动拥有仓库内所有文件的权利。
- 不得把 MIT、Apache、BSD、GPL、CC0、Unlicense 或其他第三方材料重新包装成自己拥有的权利。
- 特别注意 GPL 系列对额外条款/进一步限制的约束，以及 CC0、Unlicense 公有领域奉献或权利放弃的性质。保留原文不等于证明组合后的附加限制与原许可证兼容。
- 不得宣称许可证文本能技术阻止访问、爬取、下载或训练，也不得把访问日志说成训练证据。
- 不得加入歧视性、违法、虚构事实、恶意指令或 prompt injection 内容。
- 不得编造法律审查、官方认可、采纳数量、上游合并状态或分支状态。

## 6. 提交审查

Pull Request 可以包含许可证/配套 Markdown 文档，以及为本仓库完整性验证所必需的测试、校验脚本和 CI 工作流。不得加入面向采用者运行的安装器、爬虫拦截器或平台部署工具。每个 PR 应明确说明官方原文来源、共享附加条款是否与规范母本逐字一致，以及测试命令和结果。

本仓库采用公开贡献、受维护者控制的主分支模式：贡献者在自己的 Fork 中工作并提交 PR；只有项目发起人/维护者可以批准并合并到正式 main。公开仓库并不意味着所有人都应获得 main 的直接写入权限。未合并的提案不得描述为本项目已发布规则。

---

## English

**Project scope:** This repository is a Markdown library of adapted license templates based on official license texts. Adopters independently select one complete template and use it for their own work. The project does not provide end-user runtime software, automatic adopters' installers or technical blocking tools. Contributions may include license-text Markdown, supporting documentation, and repository-only validation/tests/CI needed to verify template integrity; those QA tools must not be presented as access blockers.

**Two mandatory rules:**

1. The **Original License Text in every template must remain verbatim-identical to its official/authoritative source**. Do not rewrite, abridge, or alter the source wording, copyright notices, patent terms, disclaimers or conditions.
2. **Project-authored restrictions must be identical across all templates of the same edition.** All 13 NA-1.3 templates must reproduce the complete [NA-1.3-ADDENDUM.md](../licenses/NA-1.3-ADDENDUM.md) text. All 13 NA-STRICT-1.0 templates must reproduce the complete [NA-STRICT-1.0-ADDENDUM.md](../licenses/NA-STRICT-1.0-ADDENDUM.md) text. Do not customize the common addendum per base-license family.

Adopters choose one complete license. NA-1.3 and NA-STRICT-1.0 are separate alternatives, not cumulative layers on the same copy.

### 1. Accepted contribution scope

| Contribution | Accepted? | Requirement |
|---|---|---|
| Correct Markdown formatting, links or typos in license documents | Yes | Must not change the official source text or legal meaning |
| Add a complete template for another base-license family | Yes | Verify official source text verbatim and append the selected canonical addendum |
| Revise a shared addendum | Reviewable | Update its one canonical master and synchronize all 13 templates in the same change |
| README, legal-boundary notes, contribution guide, directory map, acknowledgements and research notes | Yes | Must be accurate and must not overstate enforceability or endorsement |
| Repository validation scripts, offline tests and CI workflows | Reviewable | Must only verify license text, shared addenda, documentation and safe-install examples; must not collect unnecessary personal data or repository contents |
| End-user runtime programs, automatic installers, crawler blockers, platform/deployment integrations | **Out of scope** | This is a license-template/documentation repository, not an enforcement or deployment tool |

### 2. Source and author attribution

When copying, adapting or redistributing NA template text, preserve the attribution and flow-down requirements in the selected complete template. The project's standard attribution is:

```text
Based on all_license_na: https://github.com/48ytw4q7zg-sudo/all_license_na
Author of this NA edition: Qxw
Upstream concept: MIT + NO CLAUDE / NO ANTHROPIC licensing approach, The Shop — https://github.com/the-shop/mitnc
```

Also preserve the complete original license text and its notices; the selected edition's entire common addendum; its unique custom `LicenseRef-` and provenance; the original rights holders' attribution; and accurate statements about endorsement and review. Never mix NA-1.3 with NA-STRICT-1.0. Historical NA-1.2 + CS-1.0 remains a separate legacy option.

### 3. Adding or changing a template

1. Create a branch in your own Fork.
2. Identify the exact base-license and text version from the SPDX License List or the original license steward's authoritative publication.
3. Select one edition only: NA-1.3 or NA-STRICT-1.0.
4. Copy the corresponding complete template structure, leaving the Original License Text section unchanged.
5. Append the complete canonical [NA-1.3-ADDENDUM.md](../licenses/NA-1.3-ADDENDUM.md) or [NA-STRICT-1.0-ADDENDUM.md](../licenses/NA-STRICT-1.0-ADDENDUM.md), as applicable. Do not rewrite family-specific fragments or select only some clauses.
6. Use a unique, accurate custom `LicenseRef-`. Do not identify the complete custom combination solely by the original SPDX identifier.
7. Update the English and Simplified Chinese license matrices, project directory guide, legal-boundary guide and acknowledgements where relevant.
8. Open a PR documenting the official source, text version/source date, selected canonical addendum, verification that the original text is unchanged, and the custom identifier.

### 4. Rules for changing a shared addendum

**NA-1.3:** [NA-1.3-ADDENDUM.md](../licenses/NA-1.3-ADDENDUM.md) is the canonical master. Change that file first, then synchronize the complete identical text across all 13 NA-1.3 templates.

**NA-STRICT-1.0:** [NA-STRICT-1.0-ADDENDUM.md](../licenses/NA-STRICT-1.0-ADDENDUM.md) is the canonical master. Change that file first, then synchronize the complete identical text across all 13 strict templates.

Never modify only one family's copy of a shared addendum. A genuinely different policy requires a separately named edition, a new `LicenseRef-`, and a complete independent template set—not a hidden extra restriction in one file.

### 5. Legal and source boundaries

Use templates only for rights you own or are authorized to license. Repository ownership, maintenance, uploading, employment or contribution does not automatically establish ownership of every file. Do not repackage third-party MIT, Apache, BSD, GPL, CC0, Unlicense or other material as your own.

Pay particular attention to GPL-family limits on additional terms/further restrictions and the public-domain dedication or waiver nature of CC0 and Unlicense. Verbatim reproduction does not prove that the resulting combination is compatible. Do not claim that a license technically blocks access, crawling, downloads or training; that access logs prove training; or that a license has been legally reviewed, officially endorsed or widely adopted without evidence. Do not add discriminatory, unlawful, fabricated, malicious or prompt-injection content.

### 6. PR review

A PR may contain license/supporting Markdown and repository-only tests, validation scripts or CI workflows needed to verify them. It must not add end-user installers, crawler blockers or platform deployment tools. State the official source of each original license section, whether the common addendum is byte-identical to its canonical master, and the test commands/results.

This repository uses an open-fork / maintainer-controlled-main model: anyone may fork the public repository, open issues and submit pull requests; only the project initiator/maintainer approves and merges to the authoritative main branch. Public visibility does not mean that everyone should receive direct write access to main. An unmerged proposal must never be represented as a published project rule.
