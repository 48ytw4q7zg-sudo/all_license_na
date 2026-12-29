# 基础许可证家族兼容性与采用矩阵

**当前模板版本：** NA-1.1.465 与 NA-STRICT-1.1.465  
**官方基础文本快照：** SPDX License List v3.29.0

本矩阵是采用风险提示，不是对任何组合在所有司法辖区均可执行或兼容的认证。每份完整模板都是自定义的 source-available 许可证：逐字复现官方基础许可证正文，再追加本项目编写的限制条款。完整模板必须使用自身的 `LicenseRef-` 标识，不能只用上游 SPDX 标识描述。

## 按许可证家族逐项说明

| 基础许可证 | 当前完整模板 | 评估 | 主要采用风险 |
| --- | --- | --- | --- |
| MIT | `MIT_NA.md`、`MIT_NA_STRICT.md` | 集成摩擦相对较低，但仍属自定义许可证 | 仅用于许可方有权控制的权利；不得把组合文本简称为 MIT。 |
| BSD-2-Clause / BSD-3-Clause | 对应的 `*_NA.md` 与 `*_NA_STRICT.md` | 集成摩擦相对较低，但仍属自定义许可证 | 逐字保留所有原始声明、条件和免责声明；BSD-3-Clause 的禁止背书条款继续适用。 |
| ISC | `ISC_NA.md`、`ISC_NA_STRICT.md` | 集成摩擦相对较低，但仍属自定义许可证 | 保留原始声明和免责声明，并使用完整自定义 LicenseRef。 |
| zlib | `Zlib_NA.md`、`Zlib_NA_STRICT.md` | 集成摩擦相对较低，但仍属自定义许可证 | 逐字保留原始修改源码和署名条件。 |
| BSL-1.0 | `BSL-1.0_NA.md`、`BSL-1.0_NA_STRICT.md` | 需要专项审查 | 保留原始 Additional Use Grant、Change Date 和 Change License 机制；新增限制可能影响预期用途。 |
| Apache-2.0 | `Apache-2.0_NA.md`、`Apache-2.0_NA_STRICT.md` | 较高审查要求 | 保留专利授权、专利终止条款、NOTICE 要求和所有定义。不得称组合文本为标准 Apache License，也不得假定所有 Apache 依赖均可在该组合下重新许可。 |
| GPL-2.0-only / GPL-3.0-only / AGPL-3.0-only | 对应的 `*_NA.md` 与 `*_NA_STRICT.md` | **兼容性高风险** | 额外限制可能与 Copyleft 授权、下游接收者自由及不得施加进一步限制的规则冲突。这些是独立的自定义 source-available 文本，不是 GPL/AGPL 合规替代品。没有全部相关权利人的授权并经过专项法律审查，不要将其用于第三方 GPL/AGPL 作品。 |
| LGPL-2.1-only | `LGPL-2.1_NA.md`、`LGPL-2.1_NA_STRICT.md` | **兼容性高风险** | 额外限制可能妨碍 LGPL 的重新链接、反向工程和下游接收者权利。不得假定普通 LGPL 链接或组合程序兼容。 |
| MPL-2.0 / EPL-2.0 | 对应的 `*_NA.md` 与 `*_NA_STRICT.md` | **兼容性高风险** | 文件级/组件级 Copyleft、附加条款规则和下游分发条件都需要专项分析。组合 LicenseRef 不是原版 MPL/EPL。 |
| CC0-1.0 / Unlicense | `CC0-1.0_NA.md`、`CC0-1.0_NA_STRICT.md`、`Unlicense_NA.md`、`Unlicense_NA_STRICT.md` | **不建议以可执行排除为目标时采用** | 公有领域奉献和权利放弃原文仍保持不变。已经放弃、奉献或不可撤销授予的权利，可能无法再受新增限制约束；追加条款不能恢复这些权利。 |

## 不得违反的采用规则

1. **只许可自己拥有或获授权的权利。** 仓库所有者、维护者、雇主、上传者或账号持有人，不会仅凭身份自动成为仓库内所有文件的权利人。
2. **不要覆盖第三方或混合许可证材料。** 对 vendored 代码、依赖、生成文件和贡献保留现有声明及许可证，除非实际权利人授权变更。
3. **只选择一份完整的当前模板。** 不要再次追加规范附加条款，不要把 NA-1.1.465 与 NA-STRICT-1.1.465 叠加，也不要把当前版本与历史 NA-1.2 + CS-1.0 文件混用。
4. **官方原文逐字保留。** 项目校验器对照固定 SPDX 来源，并验证每个版本的 15 份模板均使用一份逐字一致的规范附加条款。
5. **使用完整自定义标识符。** 保留模板中完整的 `LicenseRef-`。不得把组合文本描述为原版 MIT、Apache、GPL、BSD、CC0、Unlicense、MPL 或 EPL。
6. **限制更严格，不代表必然可执行。** 更严格的文字会扩大明示的合同限制，但不能恢复已经放弃的权利，不能在需要同意的情况下约束未接受合同的人，也不能识别所有访问者、阻止公开访问或证明模型训练。

历史文件 `MITna-cs.md` 与 `NA-CS-1.0-addendum.md` 保留为 NA-1.2 + CS-1.0 历史材料。它们不属于当前 30 份模板矩阵，不得静默升级，也不得追加到当前模板。

采用前另请阅读 [LEGAL.zh-CN.md](LEGAL.zh-CN.md)、[POLICY-DECISIONS.zh-CN.md](POLICY-DECISIONS.zh-CN.md)、[STRICT-PROFILE.zh-CN.md](STRICT-PROFILE.zh-CN.md) 以及所选完整模板。
