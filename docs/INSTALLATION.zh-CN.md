# 安装与迁移指南

本指南说明如何采用 all_license_na 的一个许可证模板。本指南不能替代所选许可证正文，也不能替代法律审查。

## 1. 选择一个模板

根据项目权利结构和分发方式，选择合适的原始许可证家族。采用前请先阅读[许可证家族兼容性矩阵](LICENSE-COMPATIBILITY-MATRIX.zh-CN.md)，尤其注意 GPL/LGPL/MPL/EPL 及 CC0/Unlicense 的高风险边界。15 份标准 NA-1.1.471 模板和 15 份可选 NA-STRICT-1.1.471 模板见 [README.zh-CN.md](../readmes/README.zh-CN.md)。

不要把多个模板文件合并成一个 LICENSE。应为相应作品选择一种适用许可证；若项目包含分别授权的组件，应明确记录各组件的许可证边界。

每种原始许可证家族均提供两个独立的完整版本：标准 NA-1.1.471（`*_NA.md`）和可选的更严格 NA-STRICT-1.1.471（`*_NA_STRICT.md`）。同一份作品副本只能选择一个版本和一种基础许可证。下面的下载及安全安装示例仅展示标准 NA-1.1.471 文件。若采用严格版，请从 [README 许可证矩阵](../readmes/README.zh-CN.md#3-许可证矩阵)复制对应的完整 `*_NA_STRICT.md` 文件作为项目的 `LICENSE`；不要再单独追加一次附加条款母本。

## 2. 下载所选文件

为确保采用过程可审计，不要依赖会变化的 main 分支。请先审查准确的源提交，核对所选完整模板，并记录其 40 位完整 commit SHA；第 3 节会强制校验该固定版本。

v1.3.0 Tag 属于历史版本，对应较早的 NA-1.2 代际，不要将其作为当前 NA-1.1.471 模板的固定引用。仓库 VERSION 文件当前记录 1.1.471；这只是项目文档/维护版本，不代表已经存在 v1.1.471 Git Tag 或 GitHub Release。

不要使用 `curl -o LICENSE` 直接下载到 LICENSE：这种方式可能截断或替换已有文件。请改用第 3 节的故障安全安装脚本。在脚本中，从[标准版矩阵](../readmes/README.zh-CN.md#3-许可证矩阵)或[严格版矩阵](../readmes/README.zh-CN.md#3-许可证矩阵)中只选择一个文件名，并填写其对应的准确自定义 `LicenseRef-`。安装脚本会拒绝覆盖已有目标、固定经审查的完整 commit SHA、校验下载文件和版本标记，并且只有校验通过后才创建目标文件。


## 3. 安全安装：不静默替换已有文件

对于兼容 POSIX 的 shell，以下示例会先下载到目标目录中的临时文件，再通过硬链接创建 LICENSE；只有目标文件尚不存在时才会成功：

~~~bash
set -eu

REVISION="<reviewed-40-character-commit-sha>"  # 固定为你已审查的完整提交 SHA
case "$REVISION" in
  *[!0-9a-f]*|'') echo "REVISION 必须是完整的小写十六进制提交 SHA。" >&2; exit 1 ;;
esac
if [ "${#REVISION}" -ne 40 ]; then
  echo "REVISION 必须恰好包含 40 个十六进制字符。" >&2
  exit 1
fi

BASE="https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/$REVISION/licenses"
# 只选择以下一组。标准版：
FILE="MIT_NA.md"
EXPECTED_LICENSE_REF="LicenseRef-MITNA-1.1.471"

# 或者改为更严格的版本（二者不能叠加）：
# FILE="MIT_NA_STRICT.md"
# EXPECTED_LICENSE_REF="LicenseRef-MITNA-Strict-1.1.471"
case "$FILE" in
  ""|*/*|*\\*|*..*)
    echo "FILE 必须是模板文件名，不能是路径。" >&2
    exit 1
    ;;
  *_NA.md|*_NA_STRICT.md) ;;
  *)
    echo "FILE 必须指向一份完整 NA 模板。" >&2
    exit 1
    ;;
esac

DEST="LICENSE"        # 也可以使用 LICENSE.md

if [ -e "$DEST" ] || [ -L "$DEST" ]; then
  echo "拒绝覆盖已有文件：$DEST" >&2
  exit 1
fi

TMP="$(mktemp "./.license-download.XXXXXX")"
trap 'rm -f "$TMP"' EXIT

curl -fsSL "$BASE/$FILE" -o "$TMP"
python3 - "$TMP" "$EXPECTED_LICENSE_REF" <<'PY'
from pathlib import Path
import re
import sys

path = Path(sys.argv[1])
expected = sys.argv[2]
if not expected.startswith("LicenseRef-") or any(ch.isspace() for ch in expected):
    raise SystemExit("Expected LicenseRef must be a non-empty custom identifier.")
raw = path.read_bytes()
if raw.startswith(b"\xef\xbb\xbf") or b"\r" in raw:
    raise SystemExit("下载的模板包含非预期的 BOM 或 CRLF 换行。")
try:
    text = raw.decode("utf-8")
except UnicodeDecodeError as exc:
    raise SystemExit(f"下载的模板不是有效 UTF-8：{exc}")

identifiers = re.findall(
    r"^SPDX-License-Identifier:\s*(\S+)\s*$", text, flags=re.MULTILINE
)
if identifiers != [expected]:
    raise SystemExit(
        f"预期恰好一个 SPDX 标识 {expected!r}；实际发现 {identifiers!r}。"
    )
edition_marker = (
    "NA-STRICT-1.1.471 Addendum"
    if expected.endswith("Strict-1.1.471")
    else "NA-1.1.471 Addendum"
)
for marker in ("Author of this NA edition: Qxw", edition_marker):
    if marker not in text:
        raise SystemExit(f"下载文件缺少必需标记：{marker}")
PY
chmod 644 "$TMP"

if ln "$TMP" "$DEST"; then
  rm -f "$TMP"
  trap - EXIT
  echo "已将 $FILE 安装为 $DEST"
else
  echo "无法创建 $DEST；目标可能已存在，或当前环境不支持硬链接。" >&2
  exit 1
fi
~~~

如果环境不支持硬链接，请下载到单独的临时路径、检查下载结果、再次确认目标文件不存在，然后使用操作系统支持的“不覆盖”方式将文件移动到目标位置。

PowerShell 示例：

~~~powershell
$REVISION = "<reviewed-40-character-commit-sha>"
if ($REVISION -notmatch '^[0-9a-f]{40}$') {
    throw "REVISION 必须是 40 个字符的小写十六进制提交 SHA。"
}
$Base = "https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/$REVISION/licenses"
$File = "MIT_NA.md"
$ExpectedLicenseRef = "LicenseRef-MITNA-1.1.471"
# 若采用严格版，必须同时修改这两个值：
# $File = "MIT_NA_STRICT.md"
# $ExpectedLicenseRef = "LicenseRef-MITNA-Strict-1.1.471"
$Destination = "LICENSE"

if ($File -notmatch '^[A-Za-z0-9.-]+_NA(_STRICT)?\.md$') {
    throw "File 必须是完整模板文件名，不能是路径。"
}
if ($ExpectedLicenseRef -notmatch '^LicenseRef-[A-Za-z0-9.-]+$') {
    throw "ExpectedLicenseRef 必须是自定义 LicenseRef 标识。"
}
if (Test-Path -LiteralPath $Destination) {
    throw "拒绝覆盖已有文件：$Destination"
}

$Temporary = Join-Path $PWD (".license-download-" + [guid]::NewGuid().ToString("N") + ".tmp")
try {
    Invoke-WebRequest -Uri "$Base/$File" -OutFile $Temporary
    $Bytes = [System.IO.File]::ReadAllBytes($Temporary)
    if ($Bytes.Length -ge 3 -and $Bytes[0] -eq 0xEF -and $Bytes[1] -eq 0xBB -and $Bytes[2] -eq 0xBF) {
        throw "下载模板包含非预期的 UTF-8 BOM。"
    }
    if ([Array]::IndexOf($Bytes, [byte]13) -ge 0) {
        throw "下载模板包含非预期的 CR 换行。"
    }
    $StrictUtf8 = [System.Text.UTF8Encoding]::new($false, $true)
    $TemplateText = $StrictUtf8.GetString($Bytes)
    $Ids = [regex]::Matches($TemplateText, '(?m)^SPDX-License-Identifier:\s*(\S+)\s*$')
    if ($Ids.Count -ne 1 -or $Ids[0].Groups[1].Value -ne $ExpectedLicenseRef) {
        throw "下载文件没有包含预期的唯一 SPDX LicenseRef。"
    }
    $ExpectedAddendum = if ($ExpectedLicenseRef -match 'Strict-1\.1\.467$') { "NA-STRICT-1.1.471 Addendum" } else { "NA-1.1.471 Addendum" }
    if ($TemplateText -notlike "*Author of this NA edition: Qxw*" -or $TemplateText -notlike "*$ExpectedAddendum*") {
        throw "下载文件缺少预期的 NA 版本标记。"
    }
    if (Test-Path -LiteralPath $Destination) {
        throw "下载期间目标文件已出现；拒绝覆盖。"
    }
    Move-Item -LiteralPath $Temporary -Destination $Destination -NoClobber
}
finally {
    if (Test-Path -LiteralPath $Temporary) {
        Remove-Item -LiteralPath $Temporary
    }
}
~~~

## 4. 替换版权占位符

只有原始许可证文本明确要求填写的地方才需要替换占位符。

- MIT、BSD-2-Clause 和 BSD-3-Clause：替换相应的年份及版权人占位符。
- Apache-2.0：替换附录中表示年份和版权所有者的占位符。
- ISC：替换原始许可证正文中的 `<year>` 和 `<owner>` 两个占位符。
- zlib：固定版本的官方原文没有版权占位符；应按发布内容完整保留。
- GPL、AGPL、LGPL、EPL、MPL、BSL、CC0 和 Unlicense：按照具体文件的说明处理；如果原文没有占位符，只能在你确实拥有相应权利的范围内添加自己的版权声明。

Python UTF-8 安全编辑示例：

~~~python
from pathlib import Path

path = Path("LICENSE")
text = path.read_text(encoding="utf-8")

replacements = {
    "<year>": "2026",
    "<owner>": "YOUR NAME OR ORGANIZATION",
    "<copyright holders>": "YOUR NAME OR ORGANIZATION",
    "[yyyy]": "2026",
    "[name of copyright owner]": "YOUR NAME OR ORGANIZATION",
}
changed = False
for placeholder, replacement in replacements.items():
    if placeholder in text:
        text = text.replace(placeholder, replacement)
        changed = True

if not changed:
    print("未找到可识别的占位符；该模板无需替换占位符。")

path.write_text(text, encoding="utf-8")
~~~

不同许可证使用的占位符名称并不相同。运行替换脚本前应先检查所选文件，不要假设所有模板都包含相同的占位符。

## 5. 保留完整许可证和来源信息

### 只替换你有权许可的作品所适用的许可证

采用模板是一项明确的许可证选择与替换决定，不是把 NA 附加条款直接追加到现有 LICENSE 后面。确认你拥有相关权利或已获得许可后，选择一份完整模板，并将该完整文件作为受覆盖作品的许可证。替换前应制作带日期的旧 LICENSE 备份，并记录迁移决定。仓库安全安装示例会有意拒绝覆盖已有 LICENSE；请先将旧文件移至备份位置，再安装已经审查的模板。不得删除或覆盖第三方、vendored、fork 或单独授权组件的版权声明、SPDX 标识和 LICENSE 文件。对于多作者或混合许可证项目，应先取得必要的贡献者授权并保留各组件原本的许可边界；不能仅凭 GitHub 仓库所有权推定你拥有全部权利。

不得删除或改写：

- 完整的原始许可证文本；
- 所选版本的完整附加条款（NA-1.1.471 或 NA-STRICT-1.1.471）；
- 完整模板中准确的自定义 LicenseRef 标识；
- LLM PROCESSING NOTICE；
- 作者和上游署名；
- 来源信息与逐级传递通知。

如果使用历史 CS-1.0 变体，必须保留其完整且独立的文本和通知。不得将历史 NA-CS-1.0 附录追加到当前 NA-1.1.471 基础模板。

仅对你拥有相关权利或获得授权许可的作品使用模板。不要删除或替换第三方依赖项附带的许可证声明。

## 6. 包管理器元数据

这些模板属于定制许可证。不要在元数据中填写 MIT 或 GPL-3.0-only 等标准 SPDX 标识，并把完整的定制模板伪装成对应的标准许可证。 本节示例使用标准 MIT NA-1.1.471 标识。采用 NA-STRICT-1.1.471 时，必须填写所选严格模板文件头中印出的准确 `LicenseRef-...Strict-1.1.471`，不得沿用 NA-1.1.471 标识。

### npm / Node.js / TypeScript — package.json

~~~json
{
  "license": "SEE LICENSE IN LICENSE"
}
~~~

### Rust — Cargo.toml

~~~toml
license-file = "LICENSE"
~~~

使用 license-file 时应删除 license 字段；Cargo 将这两个字段视为互斥配置。

### Python — pyproject.toml（PEP 639）

~~~toml
license = "LicenseRef-MITNA-1.1.471"
license-files = ["LICENSE"]
~~~

请将该标识替换为你所选模板中的准确 LicenseRef 值。

### Maven — pom.xml

~~~xml
<licenses>
  <license>
    <name>MITNA-1.1.471</name>
    <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md</url>
  </license>
</licenses>
~~~

根据你选择的模板，替换名称和 URL。

### Hugging Face Hub — 模型卡

Hugging Face 模型卡支持声明自定义许可证元数据。自定义许可证应将 `license` 设为 `other`，再提供完整的自定义名称和许可证文件链接：

~~~yaml
---
license: other
license_name: LicenseRef-MITNA-1.1.471
license_link: LICENSE
---
~~~

请将 `LicenseRef-MITNA-1.1.471` 替换为所选模板的准确标识和名称，并确保该 Hub 仓库中的 `LICENSE` 文件包含完整的定制许可证文本。不要把完整 NA 模板标记成普通的 `mit`、`apache-2.0` 或其他上游 SPDX 许可证，因为自定义 NA 条款也是完整许可证的一部分。请参阅 [Hugging Face 模型卡许可证元数据指南](https://huggingface.co/docs/hub/en/model-cards#specifying-a-license)。

### Go 及其他生态

在源码分发包中保留完整 LICENSE 文件，并在项目文档中写明完整的定制许可证名称和 LicenseRef 标识。其他元数据字段请遵循对应生态当前的规范。

## 7. 可选徽章

MITNA-1.1.471 示例：

~~~markdown
[![License: MITNA-1.1.471](https://img.shields.io/badge/License-MITNA--1.1.471-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md)
~~~

徽章仅用于导航，不能替代实际许可证文件或准确的包元数据。

## 8. 发布前检查

发布前请确认：

1. 所选基础模板与项目预期的授权模式一致。
2. 已阅读完整原始许可证文本及 NA 附加条款。
3. 你拥有或有权许可所有纳入范围的权利。
4. 已检查包元数据、通知和第三方依赖。
5. 已记录下载文件所依据的、经过审查的 commit SHA。
6. 对重要或商业用途已请合格法律专业人士审阅。

可选的自托管 TDM 通知及其他技术实践见 [ADOPTION.zh-CN.md](ADOPTION.zh-CN.md)。授权范围和兼容性边界见 [LEGAL.zh-CN.md](LEGAL.zh-CN.md)。
) { "NA-STRICT-1.1.471 Addendum" } else { "NA-1.1.471 Addendum" }
    if ($TemplateText -notlike "*Author of this NA edition: Qxw*" -or $TemplateText -notlike "*$ExpectedAddendum*") {
        throw "下载文件缺少预期的 NA 版本标记。"
    }
    if (Test-Path -LiteralPath $Destination) {
        throw "下载期间目标文件已出现；拒绝覆盖。"
    }
    Move-Item -LiteralPath $Temporary -Destination $Destination -NoClobber
}
finally {
    if (Test-Path -LiteralPath $Temporary) {
        Remove-Item -LiteralPath $Temporary
    }
}
~~~

## 4. 替换版权占位符

只有原始许可证文本明确要求填写的地方才需要替换占位符。

- MIT、BSD-2-Clause 和 BSD-3-Clause：替换相应的年份及版权人占位符。
- Apache-2.0：替换附录中表示年份和版权所有者的占位符。
- GPL、AGPL、LGPL、EPL、MPL、BSL、CC0 和 Unlicense：按照具体文件的说明处理；如果原文没有占位符，只能在你确实拥有相应权利的范围内添加自己的版权声明。

Python UTF-8 安全编辑示例：

~~~python
from pathlib import Path

path = Path("LICENSE")
text = path.read_text(encoding="utf-8")

replacements = {
    "<year>": "2026",
    "<owner>": "YOUR NAME OR ORGANIZATION",
    "<copyright holders>": "YOUR NAME OR ORGANIZATION",
    "[yyyy]": "2026",
    "[name of copyright owner]": "YOUR NAME OR ORGANIZATION",
}
changed = False
for placeholder, replacement in replacements.items():
    if placeholder in text:
        text = text.replace(placeholder, replacement)
        changed = True

if not changed:
    print("未找到可识别的占位符；该模板无需替换占位符。")

path.write_text(text, encoding="utf-8")
~~~

不同许可证使用的占位符名称并不相同。运行替换脚本前应先检查所选文件，不要假设所有模板都包含相同的占位符。

## 5. 保留完整许可证和来源信息

不得删除或改写：

- 完整的原始许可证文本；
- 所选版本的完整附加条款（NA-1.1.471 或 NA-STRICT-1.1.471）；
- 完整模板中准确的自定义 LicenseRef 标识；
- LLM PROCESSING NOTICE；
- 作者和上游署名；
- 来源信息与逐级传递通知。

如果使用历史 CS-1.0 变体，必须保留其完整且独立的文本和通知。不得将历史 NA-CS-1.0 附录追加到当前 NA-1.1.471 基础模板。

仅对你拥有相关权利或获得授权许可的作品使用模板。不要删除或替换第三方依赖项附带的许可证声明。

## 6. 包管理器元数据

这些模板属于定制许可证。不要在元数据中填写 MIT 或 GPL-3.0-only 等标准 SPDX 标识，并把完整的定制模板伪装成对应的标准许可证。 本节示例使用标准 MIT NA-1.1.471 标识。采用 NA-STRICT-1.1.471 时，必须填写所选严格模板文件头中印出的准确 `LicenseRef-...Strict-1.1.471`，不得沿用 NA-1.1.471 标识。

### npm / Node.js / TypeScript — package.json

~~~json
{
  "license": "SEE LICENSE IN LICENSE"
}
~~~

### Rust — Cargo.toml

~~~toml
license-file = "LICENSE"
~~~

使用 license-file 时应删除 license 字段；Cargo 将这两个字段视为互斥配置。

### Python — pyproject.toml（PEP 639）

~~~toml
license = "LicenseRef-MITNA-1.1.471"
license-files = ["LICENSE"]
~~~

请将该标识替换为你所选模板中的准确 LicenseRef 值。

### Maven — pom.xml

~~~xml
<licenses>
  <license>
    <name>MITNA-1.1.471</name>
    <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md</url>
  </license>
</licenses>
~~~

根据你选择的模板，替换名称和 URL。

### Hugging Face Hub — 模型卡

Hugging Face 模型卡支持声明自定义许可证元数据。自定义许可证应将 `license` 设为 `other`，再提供完整的自定义名称和许可证文件链接：

~~~yaml
---
license: other
license_name: LicenseRef-MITNA-1.1.471
license_link: LICENSE
---
~~~

请将 `LicenseRef-MITNA-1.1.471` 替换为所选模板的准确标识和名称，并确保该 Hub 仓库中的 `LICENSE` 文件包含完整的定制许可证文本。不要把完整 NA 模板标记成普通的 `mit`、`apache-2.0` 或其他上游 SPDX 许可证，因为自定义 NA 条款也是完整许可证的一部分。请参阅 [Hugging Face 模型卡许可证元数据指南](https://huggingface.co/docs/hub/en/model-cards#specifying-a-license)。

### Go 及其他生态

在源码分发包中保留完整 LICENSE 文件，并在项目文档中写明完整的定制许可证名称和 LicenseRef 标识。其他元数据字段请遵循对应生态当前的规范。

## 7. 可选徽章

MITNA-1.1.471 示例：

~~~markdown
[![License: MITNA-1.1.471](https://img.shields.io/badge/License-MITNA--1.1.471-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md)
~~~

徽章仅用于导航，不能替代实际许可证文件或准确的包元数据。

## 8. 发布前检查

发布前请确认：

1. 所选基础模板与项目预期的授权模式一致。
2. 已阅读完整原始许可证文本及 NA 附加条款。
3. 你拥有或有权许可所有纳入范围的权利。
4. 已检查包元数据、通知和第三方依赖。
5. 已记录下载文件所依据的、经过审查的 commit SHA。
6. 对重要或商业用途已请合格法律专业人士审阅。

可选的自托管 TDM 通知及其他技术实践见 [ADOPTION.zh-CN.md](ADOPTION.zh-CN.md)。授权范围和兼容性边界见 [LEGAL.zh-CN.md](LEGAL.zh-CN.md)。
) {
        throw "File must be a plain complete-template filename, not a path."
    }
    $Bytes = [System.IO.File]::ReadAllBytes($Temporary)
    if ($Bytes.Length -ge 3 -and $Bytes[0] -eq 0xEF -and $Bytes[1] -eq 0xBB -and $Bytes[2] -eq 0xBF) {
        throw "Downloaded template has an unexpected UTF-8 BOM."
    }
    $RawAscii = [System.Text.Encoding]::ASCII.GetString($Bytes)
    if ($RawAscii.Contains("`r")) {
        throw "Downloaded template has unexpected CR line endings."
    }
    $StrictUtf8 = New-Object System.Text.UTF8Encoding($false, $true)
    $TemplateText = $StrictUtf8.GetString($Bytes)
    $Ids = [regex]::Matches($TemplateText, '(?m)^SPDX-License-Identifier:\s*(\S+)\s*$')
    if ($Ids.Count -ne 1 -or $Ids[0].Groups[1].Value -ne $ExpectedLicenseRef) {
        throw "下载文件没有包含预期的唯一 SPDX LicenseRef。"
    }
    $ExpectedAddendum = if ($ExpectedLicenseRef -match 'Strict-1\.0    if (Test-Path -LiteralPath $Destination) {
        throw "下载期间目标文件已出现；拒绝覆盖。"
    }
    Move-Item -LiteralPath $Temporary -Destination $Destination -NoClobber
}
finally {
    if (Test-Path -LiteralPath $Temporary) {
        Remove-Item -LiteralPath $Temporary
    }
}
~~~

## 4. 替换版权占位符

只有原始许可证文本明确要求填写的地方才需要替换占位符。

- MIT、BSD-2-Clause 和 BSD-3-Clause：替换相应的年份及版权人占位符。
- Apache-2.0：替换附录中表示年份和版权所有者的占位符。
- GPL、AGPL、LGPL、EPL、MPL、BSL、CC0 和 Unlicense：按照具体文件的说明处理；如果原文没有占位符，只能在你确实拥有相应权利的范围内添加自己的版权声明。

Python UTF-8 安全编辑示例：

~~~python
from pathlib import Path

path = Path("LICENSE")
text = path.read_text(encoding="utf-8")

replacements = {
    "<year>": "2026",
    "<owner>": "YOUR NAME OR ORGANIZATION",
    "<copyright holders>": "YOUR NAME OR ORGANIZATION",
    "[yyyy]": "2026",
    "[name of copyright owner]": "YOUR NAME OR ORGANIZATION",
}
changed = False
for placeholder, replacement in replacements.items():
    if placeholder in text:
        text = text.replace(placeholder, replacement)
        changed = True

if not changed:
    print("未找到可识别的占位符；该模板无需替换占位符。")

path.write_text(text, encoding="utf-8")
~~~

不同许可证使用的占位符名称并不相同。运行替换脚本前应先检查所选文件，不要假设所有模板都包含相同的占位符。

## 5. 保留完整许可证和来源信息

不得删除或改写：

- 完整的原始许可证文本；
- 所选版本的完整附加条款（NA-1.1.471 或 NA-STRICT-1.1.471）；
- 完整模板中准确的自定义 LicenseRef 标识；
- LLM PROCESSING NOTICE；
- 作者和上游署名；
- 来源信息与逐级传递通知。

如果使用历史 CS-1.0 变体，必须保留其完整且独立的文本和通知。不得将历史 NA-CS-1.0 附录追加到当前 NA-1.1.471 基础模板。

仅对你拥有相关权利或获得授权许可的作品使用模板。不要删除或替换第三方依赖项附带的许可证声明。

## 6. 包管理器元数据

这些模板属于定制许可证。不要在元数据中填写 MIT 或 GPL-3.0-only 等标准 SPDX 标识，并把完整的定制模板伪装成对应的标准许可证。 本节示例使用标准 MIT NA-1.1.471 标识。采用 NA-STRICT-1.1.471 时，必须填写所选严格模板文件头中印出的准确 `LicenseRef-...Strict-1.1.471`，不得沿用 NA-1.1.471 标识。

### npm / Node.js / TypeScript — package.json

~~~json
{
  "license": "SEE LICENSE IN LICENSE"
}
~~~

### Rust — Cargo.toml

~~~toml
license-file = "LICENSE"
~~~

使用 license-file 时应删除 license 字段；Cargo 将这两个字段视为互斥配置。

### Python — pyproject.toml（PEP 639）

~~~toml
license = "LicenseRef-MITNA-1.1.471"
license-files = ["LICENSE"]
~~~

请将该标识替换为你所选模板中的准确 LicenseRef 值。

### Maven — pom.xml

~~~xml
<licenses>
  <license>
    <name>MITNA-1.1.471</name>
    <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md</url>
  </license>
</licenses>
~~~

根据你选择的模板，替换名称和 URL。

### Hugging Face Hub — 模型卡

Hugging Face 模型卡支持声明自定义许可证元数据。自定义许可证应将 `license` 设为 `other`，再提供完整的自定义名称和许可证文件链接：

~~~yaml
---
license: other
license_name: LicenseRef-MITNA-1.1.471
license_link: LICENSE
---
~~~

请将 `LicenseRef-MITNA-1.1.471` 替换为所选模板的准确标识和名称，并确保该 Hub 仓库中的 `LICENSE` 文件包含完整的定制许可证文本。不要把完整 NA 模板标记成普通的 `mit`、`apache-2.0` 或其他上游 SPDX 许可证，因为自定义 NA 条款也是完整许可证的一部分。请参阅 [Hugging Face 模型卡许可证元数据指南](https://huggingface.co/docs/hub/en/model-cards#specifying-a-license)。

### Go 及其他生态

在源码分发包中保留完整 LICENSE 文件，并在项目文档中写明完整的定制许可证名称和 LicenseRef 标识。其他元数据字段请遵循对应生态当前的规范。

## 7. 可选徽章

MITNA-1.1.471 示例：

~~~markdown
[![License: MITNA-1.1.471](https://img.shields.io/badge/License-MITNA--1.1.471-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md)
~~~

徽章仅用于导航，不能替代实际许可证文件或准确的包元数据。

## 8. 发布前检查

发布前请确认：

1. 所选基础模板与项目预期的授权模式一致。
2. 已阅读完整原始许可证文本及 NA 附加条款。
3. 你拥有或有权许可所有纳入范围的权利。
4. 已检查包元数据、通知和第三方依赖。
5. 已记录下载文件所依据的、经过审查的 commit SHA。
6. 对重要或商业用途已请合格法律专业人士审阅。

可选的自托管 TDM 通知及其他技术实践见 [ADOPTION.zh-CN.md](ADOPTION.zh-CN.md)。授权范围和兼容性边界见 [LEGAL.zh-CN.md](LEGAL.zh-CN.md)。
) { "NA-STRICT-1.1.471 Addendum" } else { "NA-1.1.471 Addendum" }
    if ($TemplateText -notlike "*Author of this NA edition: Qxw*" -or $TemplateText -notlike "*$ExpectedAddendum*") {
        throw "下载文件缺少预期的 NA 版本标记。"
    }
    if (Test-Path -LiteralPath $Destination) {
        throw "下载期间目标文件已出现；拒绝覆盖。"
    }
    Move-Item -LiteralPath $Temporary -Destination $Destination -NoClobber
}
finally {
    if (Test-Path -LiteralPath $Temporary) {
        Remove-Item -LiteralPath $Temporary
    }
}
~~~

## 4. 替换版权占位符

只有原始许可证文本明确要求填写的地方才需要替换占位符。

- MIT、BSD-2-Clause 和 BSD-3-Clause：替换相应的年份及版权人占位符。
- Apache-2.0：替换附录中表示年份和版权所有者的占位符。
- GPL、AGPL、LGPL、EPL、MPL、BSL、CC0 和 Unlicense：按照具体文件的说明处理；如果原文没有占位符，只能在你确实拥有相应权利的范围内添加自己的版权声明。

Python UTF-8 安全编辑示例：

~~~python
from pathlib import Path

path = Path("LICENSE")
text = path.read_text(encoding="utf-8")

replacements = {
    "<year>": "2026",
    "<owner>": "YOUR NAME OR ORGANIZATION",
    "<copyright holders>": "YOUR NAME OR ORGANIZATION",
    "[yyyy]": "2026",
    "[name of copyright owner]": "YOUR NAME OR ORGANIZATION",
}
changed = False
for placeholder, replacement in replacements.items():
    if placeholder in text:
        text = text.replace(placeholder, replacement)
        changed = True

if not changed:
    print("未找到可识别的占位符；该模板无需替换占位符。")

path.write_text(text, encoding="utf-8")
~~~

不同许可证使用的占位符名称并不相同。运行替换脚本前应先检查所选文件，不要假设所有模板都包含相同的占位符。

## 5. 保留完整许可证和来源信息

不得删除或改写：

- 完整的原始许可证文本；
- 所选版本的完整附加条款（NA-1.1.471 或 NA-STRICT-1.1.471）；
- 完整模板中准确的自定义 LicenseRef 标识；
- LLM PROCESSING NOTICE；
- 作者和上游署名；
- 来源信息与逐级传递通知。

如果使用历史 CS-1.0 变体，必须保留其完整且独立的文本和通知。不得将历史 NA-CS-1.0 附录追加到当前 NA-1.1.471 基础模板。

仅对你拥有相关权利或获得授权许可的作品使用模板。不要删除或替换第三方依赖项附带的许可证声明。

## 6. 包管理器元数据

这些模板属于定制许可证。不要在元数据中填写 MIT 或 GPL-3.0-only 等标准 SPDX 标识，并把完整的定制模板伪装成对应的标准许可证。 本节示例使用标准 MIT NA-1.1.471 标识。采用 NA-STRICT-1.1.471 时，必须填写所选严格模板文件头中印出的准确 `LicenseRef-...Strict-1.1.471`，不得沿用 NA-1.1.471 标识。

### npm / Node.js / TypeScript — package.json

~~~json
{
  "license": "SEE LICENSE IN LICENSE"
}
~~~

### Rust — Cargo.toml

~~~toml
license-file = "LICENSE"
~~~

使用 license-file 时应删除 license 字段；Cargo 将这两个字段视为互斥配置。

### Python — pyproject.toml（PEP 639）

~~~toml
license = "LicenseRef-MITNA-1.1.471"
license-files = ["LICENSE"]
~~~

请将该标识替换为你所选模板中的准确 LicenseRef 值。

### Maven — pom.xml

~~~xml
<licenses>
  <license>
    <name>MITNA-1.1.471</name>
    <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md</url>
  </license>
</licenses>
~~~

根据你选择的模板，替换名称和 URL。

### Hugging Face Hub — 模型卡

Hugging Face 模型卡支持声明自定义许可证元数据。自定义许可证应将 `license` 设为 `other`，再提供完整的自定义名称和许可证文件链接：

~~~yaml
---
license: other
license_name: LicenseRef-MITNA-1.1.471
license_link: LICENSE
---
~~~

请将 `LicenseRef-MITNA-1.1.471` 替换为所选模板的准确标识和名称，并确保该 Hub 仓库中的 `LICENSE` 文件包含完整的定制许可证文本。不要把完整 NA 模板标记成普通的 `mit`、`apache-2.0` 或其他上游 SPDX 许可证，因为自定义 NA 条款也是完整许可证的一部分。请参阅 [Hugging Face 模型卡许可证元数据指南](https://huggingface.co/docs/hub/en/model-cards#specifying-a-license)。

### Go 及其他生态

在源码分发包中保留完整 LICENSE 文件，并在项目文档中写明完整的定制许可证名称和 LicenseRef 标识。其他元数据字段请遵循对应生态当前的规范。

## 7. 可选徽章

MITNA-1.1.471 示例：

~~~markdown
[![License: MITNA-1.1.471](https://img.shields.io/badge/License-MITNA--1.1.471-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md)
~~~

徽章仅用于导航，不能替代实际许可证文件或准确的包元数据。

## 8. 发布前检查

发布前请确认：

1. 所选基础模板与项目预期的授权模式一致。
2. 已阅读完整原始许可证文本及 NA 附加条款。
3. 你拥有或有权许可所有纳入范围的权利。
4. 已检查包元数据、通知和第三方依赖。
5. 已记录下载文件所依据的、经过审查的 commit SHA。
6. 对重要或商业用途已请合格法律专业人士审阅。

可选的自托管 TDM 通知及其他技术实践见 [ADOPTION.zh-CN.md](ADOPTION.zh-CN.md)。授权范围和兼容性边界见 [LEGAL.zh-CN.md](LEGAL.zh-CN.md)。


## 9. 可选的 Anthropic 投资网络附加条款

现有 30 份完整基础模板保持不变。权利人可以选择将一份 Anthropic 网络扩展追加到匹配的基础版本：

- [NA-ANTHROPIC-NETWORK-1.1.471](../licenses/NA-ANTHROPIC-NETWORK-1.1.471-ADDENDUM.md) 必须追加到一份完整 NA-1.1.471 模板。
- [NA-ANTHROPIC-NETWORK-STRICT-1.1.471](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.471-ADDENDUM.md) 必须追加到一份完整 NA-STRICT-1.1.471 模板。

两个模块针对 Anthropic、其直接/间接投资者、这些投资者的其他投资组合公司，以及定义中的现任/前任网络人员。投资不设最低比例，也没有一般性的被动基金例外。它们不会仅因其他 AI 服务商使用闭源权重而禁止该服务商。

采用步骤：

1. 在固定且经过审查的 commit SHA 上下载一份完整兼容的基础模板。
2. 从同一审查版本下载匹配的 Anthropic Network Addendum 全文，并追加在整个基础模板之后；不得改动官方 Original License 正文或现有规范 NA 附加条款。
3. 将基础模板原有的单个 SPDX-License-Identifier 替换为独立的复合 LicenseRef。例如：LicenseRef-MITNA-1.1.471-ANTHROPIC-NETWORK-1.1.471 或 LicenseRef-MITNA-Strict-1.1.471-ANTHROPIC-NETWORK-STRICT-1.1.471。包元数据和通知中也必须使用同一个标识。
4. 保留所有版权声明、第三方许可证通知、来源信息及逐级传递条款。组合条款仅适用于你拥有或获得授权许可的权利。
5. 仔细审查无最低比例的投资规则：投资者持有上市公司的一小部分权益，也可能使该公司被纳入。检查贡献者授权、Copyleft 附加限制、公有领域 CC0/Unlicense 冲突及下游义务；重要项目应取得适用于具体法域的专业法律意见。

不要同时堆叠两个网络模块。标准模块追加到 NA-1.1.471；严格模块追加到 NA-STRICT-1.1.471。两者都不是独立许可证，也不是禁止所有闭源 AI 的规则。采用前请阅读[适用范围与投资网络决策](AI-SCOPE-AND-RECIPROCITY.zh-CN.md)。


## 12. 安全替换项目中已有的 LICENSE

本仓库提供可复制到采用者自己项目中的完整文件；它不会远程修改采用者的仓库。替换已有 `LICENSE` 前，应在版本控制中保留原文件，并检查其 Git 历史、现有声明、贡献者、vendored 代码、依赖项和分别授权的目录。确认采用者作为实际权利人或获授权代表，对每一项受影响权利均有许可权限。不要仅因自己管理仓库，就对第三方依赖、贡献者材料、生成产物或混合许可证仓库进行批量重新许可。

从 `licenses/` 中只选择一份完整模板（标准版或严格版、一个基础许可证家族），先复制为 `LICENSE.new` 等临时文件，审阅完整差异后，再通过单独审查的提交替换项目 `LICENSE`。绝不要直接下载覆盖现有文件；使用上文固定版本、拒绝覆盖的安装脚本，或其他会拒绝已有目标的原子流程。仅修改原始许可证确实要求采用者填写的版权占位符，以及明确标注为供采用者填写的自定义元数据。不得改写官方/原始许可证正文或统一附加条款。保留第三方版权通知和许可证文件。包元数据、SBOM 与文档中均应使用所选模板印出的完整自定义 `LicenseRef-`，不要仅用上游 SPDX 标识描述组合文本。