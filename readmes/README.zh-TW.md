**語言 / Language：** [English](../README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md)

# all_license_na

**提供 15 個原始授權家族、共 30 份可選的完整改編範本：15 份 NA-1.1.468，以及 15 份更嚴格的 NA-STRICT-1.1.468。每份範本保留相應原始授權正文，並附加本專案統一維護的條款。**

**專案版本：** 1.1.468（前兩段跟隨上游基線 1.1，第三段 468 為本專案截至該提交的完整 Git 提交總數）。既有 30 份完整基礎範本與其 LicenseRef 不變。新增的可選[Anthropic 投資網絡附加條款](../licenses/NA-ANTHROPIC-NETWORK-1.1.468-ADDENDUM.md)將範圍擴展至 Anthropic 投資者、這些投資者的其他投資組合公司，以及相關實體的現任/前任人員；另有[嚴格網絡附加條款](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.468-ADDENDUM.md)供 NA-STRICT-1.1.468 基礎版本選用。投資不設最低比例，一些上市投資組合公司可能因此納入；純粹親屬或社交關係不單獨觸發。其他與 Anthropic 無關的閉源 AI 廠商不會只因閉源而被禁止。採用前請閱讀[適用範圍與投資網絡決策](../docs/AI-SCOPE-AND-RECIPROCITY.zh-CN.md)，保留完整基礎正文並使用新的複合 LicenseRef。

**投資網絡邊界：** 不設最低投資比例，也沒有一般性的被動基金例外；小額合格持股可能使投資組合公司（包括上市公司）納入。相關網絡的現任/前任人員亦可能被涵蓋，但只有親屬或社交關係並不足以觸發。

**上游更新（2026-12-29）：** 上游官方分支仍只有 `main`，位於 `ae1b101`；PR #230 僅合併部署/TDMRep 文件，沒有修改 LICENSE。Issue #227 已在維護者解釋 MITNC-1.1 後關閉。PR #54 仍開放，其 `no-claude/guard` 歷史重寫工具採用預設 dry-run、ref 備份、原子更新、tree hash/簽名核驗與回滾；本專案不整合該工具，也不自動重寫採用者歷史。Issue #234 有社群意見主張明確保留 No-Claude；Issue #90、#211、#233 及 PR #195、#201、#214、#217 均未形成可直接併入現有條款的完整規則。詳見[上游研究記錄](../docs/UPSTREAM.md)。

**1.1.466 條款更新：** 統一附加條款更明確處理明知安排的僅交付結果代理與衍生評測信號；其範圍僅限涉及 Work / Protected Material 的明知行為及權利人實際擁有或控制的權利，不推定所有輸出都受版權保護或歸權利人所有。

本專案延伸自 [the-shop/mitnc](https://github.com/the-shop/mitnc) 的 NO CLAUDE / NO ANTHROPIC 授權構想，獨立維護，並不代表上游背書。

> **重要：** NA 範本是自訂的 source-available 授權，不是未修改的標準 MIT、Apache、GPL、BSD、CC0 或 Unlicense，也不是 OSI 認可的開源授權。請使用範本中的完整 `LicenseRef-` 識別碼，不要只標示原始 SPDX 識別碼。

## 選擇授權版本

每個作品只選擇一份完整範本，不要把 NA-1.1.468 和 NA-STRICT-1.1.468 疊加在同一份作品副本上。

- **NA-1.1.468（標準改編版）：** 限制明知地透過 Anthropic / Claude 產品或服務存取或處理受授權作品；不設獨立使用者自行提交本作品的例外。限制針對該作品，不會因與作品無關的 Claude 使用而永久排除某個人。
- **NA-STRICT-1.1.468（可選嚴格版）：** 除上述作品處理限制外，還禁止在被授權專案的規劃、設計、開發、程式碼審查、建置、測試、部署、執行、託管、維護和支援生命週期中使用 Anthropic 產品或服務。其受益所有權定義不採用 NA-1.1.468 的 1% 最低門檻。

## 15 個原始授權家族

涵蓋 MIT、Apache-2.0、BSD-2-Clause、BSD-3-Clause、BSL-1.0、CC0-1.0、EPL-2.0、AGPL-3.0、GPL-2.0、GPL-3.0、LGPL-2.1、MPL-2.0、Unlicense、ISC 和 zlib。

- [完整 30 份授權範本與 LicenseRef 對照表（簡體中文）](README.zh-CN.md)
- [NA-1.1.468 統一附加條款](../licenses/NA-1.1.468-ADDENDUM.md)
- [NA-STRICT-1.1.468 統一附加條款](../licenses/NA-STRICT-1.1.468-ADDENDUM.md)
- [安裝與替換指南（簡體中文）](../docs/INSTALLATION.zh-CN.md)

## 特別相容性警告：CC0 與 Unlicense

CC0-1.0 和 Unlicense 原文包含公有領域奉獻或權利放棄內容。後加的 NA 條款不能被假定為恢復已放棄的權利，或縮減先前已不可撤銷授予的權限。四份相關組合範本仍保留原始正文供對照，但**不建議在目標是取得可執行排除限制時使用**。本專案不會刪改官方原文來掩蓋這項風險。

## 登記、政策與技術邊界

- [排除登記冊：範圍、依據、證據狀態與審查狀態](../docs/EXCLUSION-REGISTER.zh-CN.md)
- [政策決策與授權相容性風險](../docs/POLICY-DECISIONS.zh-CN.md)
- [法律範圍與相容性說明](../docs/LEGAL.zh-CN.md)
- [網路指標與爬蟲部署說明](../docs/NETWORK-INDICATORS.zh-CN.md)
- [上游 Issues、PR、Fork 研究與致謝](../docs/UPSTREAM.md)
- [專案目錄、差異化優勢與社群致謝](../docs/PROJECT-OVERVIEW.zh-CN.md)
- [貢獻與 main 分支治理](../docs/GOVERNANCE.md)

## 使用與貢獻

範本僅能用於你擁有相關權利或已獲授權的作品。請保留完整原始授權、統一附加條款、自訂 LicenseRef、作者與來源聲明；安裝前核對第三方依賴和既有不可撤銷授權。

本倉庫為公開儲存庫，任何人都可 Fork、提交 Issue 或提出 Pull Request。請從自己的 Fork 建立修改並提交 PR；`main` 是正式基準，需由專案維護者審查。請勿直接修改或要求外部使用者取得主分支寫入權限。

**專案版本：** 1.1.468 · **NA 改編作者：** Qxw · **上游：** [the-shop/mitnc](https://github.com/the-shop/mitnc)

本文件為繁體中文導覽摘要；各範本的實際條款以所選完整授權檔案為準，不構成法律意見。


現行規範附加條款使用完整專案版本號 1.1.468；每次提交都必須同步更新兩份規範母本、30 份完整模板及 LicenseRef。請先閱讀[基礎授權相容性矩陣](../docs/LICENSE-COMPATIBILITY-MATRIX.zh-CN.md)。
