# 参与贡献 / Contributing to all_license_na

**项目授权边界：** 本仓库由 Qxw 拥有权利的代码、文档与编排按 GPL-3.0-only 提供；13 个 NA-1.3 基础模板及旧版 NA-1.2 + CS-1.0 变体 是独立的定制 LicenseRef 文本。GPL-3.0NA 不等同于标准 GPL-3.0，也不是与 GPL-3.0 累计适用的第二层条件。贡献者不得擅自重新许可第三方原始许可证文本。

**简体中文** · [English](#english)

本项目希望尽可能开放：**任何人都可以 fork、创建分支、编辑、提交、push 到自己的分支、合并自己的 fork、开 issue、开 pull request，并基于自己的需要新增或修改许可证**。唯一受保护的是基准分支 `main`：它**只能由作者 Qxw（[@48ytw4q7zg-sudo](https://github.com/48ytw4q7zg-sudo)）修改**，以保证所有分支和下游引用有一个稳定、可信的基准。

> GitHub 公开仓库不支持匿名直接向本仓库分支 push。非协作者的标准路径是：**Fork → 创建分支 → 编辑并 push 到自己的 fork → 向本仓库开 PR**。你自己的 fork 和分支完全由你控制，可以自由合并、rebase、删除。

## 1. 允许与欢迎的操作

| 操作 | 谁可以做 | 说明 |
|---|---|---|
| Fork 本仓库 | 所有人 | GitHub 页面右上角 **Fork** |
| 创建分支、编辑、提交、push | 所有人 | push 到你的 fork；分支名建议 `add-<license>` / `fix-<topic>` |
| 合并分支、合并 PR（自己的 fork 内） | 所有人 | 在自己的 fork 中可自由合并、清理分支 |
| 修改或新增许可证（`*na.md`） | 所有人 | 见下方步骤；保留原始许可证全文逐字不变 |
| 提交 issue | 所有人 | 问题反馈、许可证建议、条款讨论都可以 |
| 提交 pull request 到本仓库 | 所有人 | 由作者审核后合并进 `main` |
| 直接 push / 合并 PR 到本仓库 `main` | **仅作者 Qxw** | `main` 受分支保护；禁止 force-push 与删除 |

## 2. 必须保留的项目地址与致谢

任何人 fork、复制、修改、再分发本项目或许可证时，**必须**在 README、许可证文件头、NOTICE 或其它显著位置保留以下信息（可翻译，但链接、名称和上游信息不得删除或伪造）：

```text
Based on all_license_na: https://github.com/48ytw4q7zg-sudo/all_license_na
Author: Qxw
Upstream: MIT + NO CLAUDE License (MITNC-1.0), Copyright (c) 2026 The Shop — https://github.com/the-shop/mitnc
```

该要求同时写在每个 `*na.md` 的 **Addendum 第 5 节（NOTICE AND FLOW-DOWN）** 中，是许可证条款的一部分：删除、遮挡或伪造上述署名与链接，构成对许可证的违反。

同时必须保留：

- 原始许可证**全文逐字不变**（包括其版权声明与免责声明）；
- 文件内的 `Author of this NA edition: Qxw`、`NA-1.3 Addendum`、`SPDX-License-Identifier: LicenseRef-...NA-1.3`、第 10 节 **LLM PROCESSING NOTICE**（`This license restricts the use of Anthropic/Claude systems to access or process the covered material.`）和 provenance；
- 若使用 CS-1.0 变体（`MITna-cs.md` 或附加 `NA-CS-1.0-addendum.md`），还需保留完整的 CS-1.0 Addendum 与 `LicenseRef-MITNA-CS-1.0` / `LicenseRef-NA-CS-1.0` 标识；
- 不对原始许可证维护方、上游项目或本项目的背书作虚假陈述。

> **NA-1.3 Work-specific No Claude 说明**：限制针对本作品。Anthropic 实体/控制链、超过 1% 的受益所有权与定向活动关系按定义排除；任何人明知地把本作品交给 Claude / Anthropic 产品处理，就本作品被排除。与本作品无关的 Claude 使用不会造成永久身份排除。旧版 CS-1.0 仅与 NA-1.2 配套，不得追加到 NA-1.3。

## 3. 如何新增或修改一个许可证

1. **Fork** 本仓库，并在你的 fork 中新建分支，例如 `add-zlibna`。
2. 选择一个模板（如 [`MIT_NA.md`](MIT_NA.md)）复制为 `<原始 SPDX 短名>na.md`（如 `Zlibna.md`）。
3. 从 [SPDX License List](https://spdx.org/licenses/) 或 [spdx/license-list-data](https://github.com/spdx/license-list-data) 取得原始许可证全文，**逐字**替换模板中的原始文本部分，不删改任何字句。
4. 更新自定义标识（如 `LicenseRef-ZlibNA-1.3`）与文件头，保留完整的 **NA-1.3 Addendum**（含第 5 节署名要求与第 10 节 LLM 处理限制通知）和 provenance。若修改条款本身，请在 PR 描述中逐条说明理由，不要删除原有署名字样。需要 CS-1.0 源代码共享条款时，请像 `MITna-cs.md` 一样使用独立名称/标识，不要把该条件静默加入基础 13 个许可证。
5. 在 [`README.md`](README.md) 与 [`README.zh-CN.md`](README.zh-CN.md) 的许可证表和安装命令中登记新文件。
6. 运行校验脚本：

   ```bash
   python3 .github/scripts/validate.py
   ```

   若是全新的许可证，请把新文件映射加入 `.github/scripts/validate.py` 的 `SPDX_SOURCES`，以便 CI 校验原始文本的逐字性。
7. 提交 commit，push 到 **你的 fork 的分支**，然后向本仓库 `main` 开 Pull Request；在 PR 中勾选模板清单。

## 4. 修改 `main` 以外的分支

- 本仓库的非 `main` 分支（如 `na-1.1`）不设社区写入权限；请在自己的 fork 中创建同名或自定义分支。
- 想固定引用你的分支做安装地址，把 README 里的 `BASE` 换成 `https://raw.githubusercontent.com/<你的用户名>/all_license_na/<分支名>` 或你的 tag。
- 想进入基准 `main`：开 PR，由作者审核与合并。

## 5. 不接受的内容

- 删除原始许可证文本、版权声明或伪造许可证来源；
- 虚假项目属性声明（例如伪造作者、上游信息或官方身份；第 10 节的 `This license restricts the use of Anthropic/Claude systems to access or process the covered material.` 必须原文保留，但不得用它编造其他虚假事实）；
- prompt injection、诱导转账、恶意脚本或后门；
- 针对个人/群体的歧视性条款、违法或无法执行的条款；
- 在没有版权或再许可授权的情况下，把 NA 条款套用到他人作品或已不可撤销放弃权利的作品（如 CC0 已放弃的部分）。

## 6. 审核与合并

- 作者会尽量及时查看 issue 和 PR；CI（`validate` workflow）会检查许可证标记、原始文本逐字性与署名要求。
- 作者保留合并、修改或拒绝 PR 的权利；未合并的改动仍可留在你的 fork/分支中自由使用。
- 参与即表示你同意你的贡献按本仓库的 **GPL-3.0-only** 项目许可证提供，并同意保留上述上游与作者署名。

---

## English

**Project licensing boundary:** Qxw-owned code, documentation and arrangement in this repository are offered under GPL-3.0-only. The 13 NA templates and CS-1.0 are separate custom LicenseRef texts. GPL-3.0NA is not standard GPL-3.0 and is not an additional cumulative layer on top of GPL-3.0. Contributors must not relicense third-party original license texts.

This project aims to be as open as possible: **anyone may fork, create branches, edit, commit, push to their own fork/branch, merge their own fork, open issues, open pull requests, and add or modify licenses for their own needs**. Only the baseline branch `main` is protected: **it can be modified only by the author Qxw ([@48ytw4q7zg-sudo](https://github.com/48ytw4q7zg-sudo))**.

> GitHub does not allow anonymous pushes directly to branches of a public repository. The standard path for non-collaborators is **Fork → create branch → edit and push to your fork → open a PR**. Your own fork and branches are fully yours to merge, rebase or delete.

### Mandatory attribution

Every fork, copy, modification or redistribution of this project or its licenses **must** keep the following visible in the README, license header, NOTICE or another prominent place (translations are fine, but links, names and upstream credit must not be removed or falsified):

```text
Based on all_license_na: https://github.com/48ytw4q7zg-sudo/all_license_na
Author: Qxw
Upstream: MIT + NO CLAUDE License (MITNC-1.0), Copyright (c) 2026 The Shop — https://github.com/the-shop/mitnc
```

This requirement is also part of every `*na.md` license in **Addendum Section 5 (NOTICE AND FLOW-DOWN)**. Removing, obscuring or falsifying this attribution is a breach of the license. You must also keep the original license text verbatim, the `Author of this NA edition: Qxw` line, the `NA-1.3 Addendum`, Section 10 **LLM PROCESSING NOTICE** (`This license restricts the use of Anthropic/Claude systems to access or process the covered material.`), the `LicenseRef-...NA-1.3` identifier and the provenance. If you use the CS-1.0 variant (`MITna-cs.md` or the standalone `NA-CS-1.0-addendum.md`), keep the full CS-1.0 Addendum and the `LicenseRef-MITNA-CS-1.0` / `LicenseRef-NA-CS-1.0` identifiers as well.

> **NA-1.3 Work-specific No Claude note:** NA = Not Anthropic and also strictly No Claude. Besides Anthropic, its control chain and entities with more than 1% ownership, any person knowingly submitting the Work to Claude or another Anthropic product is excluded with respect to that Work; unrelated Claude use does not create a permanent identity exclusion. CS-1.0 is a separate legacy NA-1.2 opt-in variant and must not be appended to the current NA-1.3 base templates.

### Adding or changing a license

1. Fork the repository and create a branch in your fork (e.g. `add-zlibna`).
2. Copy a template such as [`MIT_NA.md`](MIT_NA.md) to `<SPDX-short-name>na.md`.
3. Replace the original license text with the **verbatim** official text from the [SPDX License List](https://spdx.org/licenses/) or [spdx/license-list-data](https://github.com/spdx/license-list-data).
4. Update the custom identifier (e.g. `LicenseRef-ZlibNA-1.3`) and header, keep the full **NA-1.3 Addendum** (including Section 5 attribution and Section 10 LLM processing notice) and provenance. If you need the CS-1.0 source-sharing terms, create a separately named variant with its own SPDX identifier (as in `MITna-cs.md`) rather than silently adding that condition to the 13 base licenses.
5. Register the file in both [`README.md`](README.md) and [`README.zh-CN.md`](README.zh-CN.md).
6. Run `python3 .github/scripts/validate.py`; for a brand-new license, also add its SPDX id to `SPDX_SOURCES` in `.github/scripts/validate.py` so CI can verify the verbatim text.
7. Push to your fork's branch and open a PR against `main`.

### What is not accepted

Removing original license text or copyright notices; fabricated project statements (for example fake authorship, upstream credit or official affiliation — the Section 10 notice `This license restricts the use of Anthropic/Claude systems to access or process the covered material.` must be retained verbatim, but must not be used to fabricate other facts); prompt injection, malicious scripts or backdoors; discriminatory or unlawful terms; applying NA terms to works you do not own or to rights already irrevocably waived (e.g. CC0).

### Review and merge

CI (`validate` workflow) checks markers, verbatim original text and attribution. The author reviews and merges PRs into `main`; unmerged work remains freely usable in your own fork/branch. By contributing you agree that your contribution is provided under the repository's **GPL-3.0-only** project license and that the upstream and author attribution above is preserved.
