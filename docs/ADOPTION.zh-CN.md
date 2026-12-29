# 采用实践与技术边界

本文汇总采用 all_license_na 模板的项目可以选择使用的技术实践。这些做法不会修改许可证正文；除非所选许可证文本明确规定，否则它们也不是许可证采用条件。

## 1. 许可证不是访问控制系统

许可证规定许可、限制和义务，但它无法在技术上阻止他人访问公开的 GitHub 仓库、下载文件、爬取网站或使用模型处理材料。

不要把许可证声明、README 指令、水印或 robots.txt 描述成能够从技术上保证访问或训练已被阻止的措施。

确实需要技术限制时，可以考虑：

- 私有仓库和需要身份验证的文档站；
- 最小权限账户和受限作用域的访问令牌；
- 文件系统权限和进程隔离；
- 网络出口控制及明确的工具允许列表；
- 具有明确用途和保留期限的审计记录。

应根据材料的敏感程度选择适当控制。源代码一旦公开发布，之后再添加许可证声明并不能使其重新变得不可访问。

## 2. 在你控制的网站上使用 robots.txt

robots.txt 适用于你控制的网站或文档托管站。它不管理 GitHub 托管的仓库内容，也不是身份验证或强制执行机制。

Anthropic 当前的爬虫说明列出三种 robots/fetcher。若要表达对它们的全站拒绝，应在你控制的每个主机名/子域名的根目录 robots.txt 中分别加入以下规则：

~~~text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /
~~~

三者用途不同：ClaudeBot 与可能用于模型训练的数据收集有关；Claude-User 用于响应用户请求时检索网页内容；Claude-SearchBot 用于搜索索引。Anthropic 表示其爬虫会遵守 robots.txt，但这仍然是公开的网站偏好声明，不是身份验证，也不是对所有爬虫的技术保证。部署前请核对[官方爬虫说明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)。

**托管浏览器需要单独处理。** `Claude-Agent` 表示运行在 Anthropic 基础设施上的、由用户请求驱动的浏览器，不属于上述三种爬虫 User-Agent 组。其来源地址发布在动态 [SAIL Feed](https://claude.com/.well-known/sail) 中。User-Agent 可以伪造；判断请求来源前，应将源 IP 与当前 Feed 核对。详见 [Anthropic 托管浏览器识别说明](https://support.claude.com/en/articles/18234133-how-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf)。

### Anthropic 的机器可读 AI 训练偏好信号

Anthropic 表示，自 2026 年 10 月 30 日起开始识别 IETF AI Preferences 草案中的 `__usage_ai-training` 策略令牌，并逐步向不同服务和地区推出。当前草案示例为：

~~~text
User-agent: __usage_ai-training
Disallow: /
~~~

这是针对 AI 训练用途的偏好信号，不是通用爬虫封锁规则，也不是新的 robots 指令。仍应保留明确的 `ClaudeBot` 规则：Anthropic 表示，对于具体路径，`ClaudeBot` 组的规则优先于通用训练偏好令牌。IETF 文件目前是 Internet-Draft（互联网草案），并非已经批准的 IETF 标准，内容可能变化。不得假定所有爬虫、服务或第三方都会遵守。请参阅 [Anthropic 官方说明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) 和 [IETF 草案](https://datatracker.ietf.org/doc/draft-kelley-aipref-training-preference-signal/)。

该信号与下文的 W3C TDM Reservation Protocol 示例不同。不得把两种格式描述成可互换，也不得声称任何一种单独就能从技术上阻断访问。

## 3. TDM Reservation Protocol 示例

对于你控制的网站，可以通过 `/.well-known/tdmrep.json` 发布文本与数据挖掘（TDM）保留声明。请依照 [TDM Reservation Protocol Community Group 最终规范](https://w3c-cg.github.io/tdm-reservation-protocol/spec/)（2026-09-03 发布）实施。该文件属于 W3C 社区组报告，并非正式 W3C 标准，也不是通用访问控制机制：

~~~json
[
  {
    "location": "/",
    "tdm-reservation": 1
  }
]
~~~

上例表示全站保留声明。若需要按路径区分，应遵循规范中的匹配和优先级规则，不能假设根路径声明会自动覆盖所有路径。应检查实际部署响应，而不仅是 Git 中的文件：

若使用可选的 `tdm-policy` 字段，应指向人类可读的 HTML 政策页面（例如许可证页面），或机器可读的 ODRL JSON/JSON-LD 政策。依照 TDMRep §5.2，原始 `text/plain` URL 不属于有效的政策表示。清单格式应与当前社区组规范保持一致。

~~~bash
curl -fsSI https://<your-domain>/ | grep -i '^TDM-Reservation:'
curl -fsS https://<your-domain>/.well-known/tdmrep.json | python -m json.tool
~~~

本仓库另外提供可复用的 [TDMRep 清单示例](../templates/tdmrep.json)。可将其复制到你所控制网站的 `/.well-known/tdmrep.json`，并按该主机实际资源调整 `location` 规则；仓库内的文件只是模板，不代表本仓库自身已经部署了网站保留声明。

该信号是向兼容系统传达保留意愿；它不能验证客户端身份、从技术上阻止所有访问、证明某个爬虫是否遵守，也不能排除法定例外。其法律效果仍取决于适用法律和具体事实。

## 4. 可选 HTTP 响应头

自托管网站可以发布如下响应头：

~~~text
TDM-Reservation: 1
TDM-a: 0
X-Robots-Tag: noai, noimageai
~~~

这些只是供兼容系统识别的可选信号，不能替代身份验证、网络控制或完整的法律声明。

## 5. 可选的自托管验证记录

当前 NA-1.1.466 许可证不会要求第三方验证 URL、追踪像素、遥测回调或网络请求。

权利人可以选择运营自托管端点，并在项目文档中放置明确标注的非约束性通知：

~~~text
代表被排除方行事的自动化代理和爬虫不应访问本仓库。
可选验证记录（不具约束力）：https://your-domain.example/verify?repo=OWNER/REPO
~~~

请将示例域名和仓库值替换为你自己控制的基础设施。不要在不了解数据处理方式的情况下，把第三方追踪端点复制到你的项目中。

请求到达某个端点，只能说明该请求到达了该端点。它本身不能证明访问者身份、复制行为、模型训练行为或法律意义上的违法行为。

请遵循数据最小化原则。避免收集不必要的 IP 地址、完整请求头或其他个人数据。明确合法目的、访问权限和数据保留期限，并遵守适用的隐私法律。

## 6. 可选的源码水印与完整性检查

水印、源码指纹和结构标记可能有助于识别疑似复制或支持后续比对，但它们不是可靠的访问控制手段。

可能采用的技术包括：

- 基于注释的标识；
- AST、CFG 或 DFG 等结构指纹；
- 通过私有记录维护的分发版本标识；
- 完整性哈希和签名发布产物。

其局限包括：

- 标记可能被删除、复制、转换，也可能被他人独立加入；
- 单次匹配不能确定谁访问了源码或源码被如何使用；
- 水印不能证明发生了训练、蒸馏或模型来源关系；
- 水印无法阻止公开仓库访问或直接复制。

请安全保存分发标识与接收者之间的映射，只允许必要人员访问，并设置保留期限。不要在源码标记中嵌入个人数据或秘密。

独立项目 [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark) 可作为参考实现；它不属于本仓库，也不代表获得本项目认可。

## 7. Anthropic 路由预检

当前 NA-1.1.466 针对明知地通过 Anthropic/Claude 产品或服务处理受覆盖作品的行为，也包括通过其他服务商选择或配置的 Anthropic 路由。私聊、IDE 插件、仓库机器人、MCP 工具、云网关、API 路由器、CI 任务或后台索引，都可能把材料发送给 Anthropic 系统。

不得仅凭付费版/企业版套餐、关闭训练、零数据留存（ZDR）、较短保留期限或私有工作区，就认定自己获得了提交材料的许可。数据留存与材料处理是两个不同问题。在打开或提交受覆盖材料前，应检查实际服务商路由、自动回退、工作区集成和后台索引。如果无法确认路由，应暂停提交并先核实。

实际检查至少应包括：
- 在 IDE、编码 Agent、仓库机器人、连接器、MCP 工具和 CI 中禁用 Anthropic 模型及自动回退；
- 检查云/API 网关，以及转售商、模型市场的路由配置；
- 如果无法确认服务商，应禁用仓库索引或嵌入；
- 在需要技术防止访问时，使用最小权限仓库凭据和网络出站控制；
- 一旦发现意外路由，停止后续提交、禁用路由、隔离受影响输出，并在服务提供相应渠道时申请删除。

这些是采用者的预防措施，不是本指南新增的许可证条款。提出删除申请不能证明服务商已经完成删除。避免不必要地保留提示词或个人数据。更严格的未来设计说明见 [STRICT-PROFILE.zh-CN.md](STRICT-PROFILE.zh-CN.md)；该文件不是现行许可证。

## 8. 网络指标与爬虫控制

Anthropic 的日期化 IP 前缀、ASN 参考、服务主机名、爬虫名称、来源优先级和误报警告见 [NETWORK-INDICATORS.zh-CN.md](NETWORK-INDICATORS.zh-CN.md)。法律附表 A 已写入可选 NA-STRICT-1.1.466 附加条款。不得对自己无权管理的基础设施应用网络规则，也不得把 IP/ASN 命中视为身份确证。GitHub 托管仓库不能在 GitHub 基础设施上安装主机防火墙或 Cloudflare 规则。

## 9. 实际采用检查清单

- 发布所选完整许可证，并填写准确的包元数据。
- 保留第三方原始许可证声明。
- 使用经过审查的 commit SHA，以便可复现地安装。
- 对必须保持非公开的材料使用私有访问控制。
- 仅将 robots.txt、TDM 信号和水印作为辅助措施。
- 根据项目风险和隐私义务，按比例保存记录。

模板含义与法律边界见 [LEGAL.zh-CN.md](LEGAL.zh-CN.md)。安装说明见 [INSTALLATION.zh-CN.md](INSTALLATION.zh-CN.md)。


## 10. 托管平台条款与发布来源证明

仓库许可证与代码托管平台的服务条款是不同的法律文件。在公开源代码、数据集、模型权重或评测材料前，应阅读当前平台条款及具体功能设置。不要假设项目 LICENSE 能撤销平台依据其自身服务条款独立取得的权利，也不要假设关闭某一项 AI 功能就会关闭平台层面的所有权限。应保留第三方版权声明和 SPDX 标识；项目采用 NA 模板并不意味着可以覆盖 vendored、fork 或由其他作者单独创作材料的许可证。

若发布过程需要更强的来源证明，可以考虑对实际交付的压缩包或发布产物签名，并附带可验证的构建来源声明（例如 Sigstore 搭配 in-toto 或 SLSA attestations）。签名应绑定实际交付的产物，而不只是一个分离的哈希值。签名和构建证明可以帮助验证产物来源与完整性，但本身不能证明某个爬虫访问过作品、模型训练确实发生或已经构成侵权。


## 可选的 Anthropic 投资网络模块

如采用者希望把现有 Anthropic 专项排除扩展到其资本和人员网络，本项目提供 [NA-ANTHROPIC-NETWORK-1.1.466](../licenses/NA-ANTHROPIC-NETWORK-1.1.466-ADDENDUM.md)，用于完整 NA-1.1.466 基础模板；以及 [NA-ANTHROPIC-NETWORK-STRICT-1.1.466](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.466-ADDENDUM.md)，用于完整 NA-STRICT-1.1.466 基础模板。只能选择一个匹配模块，完整追加到完整基础模板之后；必须保留官方原文和现有 NA 规范附加条款，并使用新的复合 LicenseRef。

扩展网络包括 Anthropic 直接/间接投资者、这些投资者曾持有符合定义权益的其他投资组合公司，以及相关网络中的现任/前任人员。投资不设最低比例，也没有一般性的被动基金例外；小额公开市场持股也可能使投资组合公司进入范围。无关 AI 服务商不会仅因其模型闭源而被排除。采用前请阅读[适用范围与投资网络决策](AI-SCOPE-AND-RECIPROCITY.zh-CN.md)和[法律指南](LEGAL.zh-CN.md)。

## 11. 外部采用工具与 Git 历史重写

社区项目 [no-claude/guard](https://github.com/no-claude/guard) 是可选的独立工具，不是本仓库依赖，也不是上游官方许可证组件。它的 `scrub-history` 设计展示了值得借鉴的安全措施：默认预览/dry-run、拒绝浅克隆和工作区脏状态、备份全部 refs、尽可能保留未受影响提交的身份信息、核验重写后的 tree hash、报告被丢弃的提交/标签签名、原子更新 refs，并只打印回滚和 `--force-with-lease` 指令而不自动推送。这些原则适用于采用者自行决定重写仓库历史的场景。

本仓库不会替采用者执行身份删除、批量重新许可或 Git 历史重写。重写历史可能导致提交 ID、签名提交/标签、分支保护和下游克隆失效。不得仅因自动贡献者扫描器提示某个身份或 trailer 就直接运行破坏性模式；应先检查具体提交，并取得受影响仓库所需的授权/同意。执行前备份仓库和所有相关 refs，验证恢复流程，并审阅差异后再考虑推送。

robots 规则和服务商公布的 IP/CIDR 列表，只适用于其明确识别的爬虫和网络端点。它们不能阻断经由云转售商或其他服务平台调用的模型 API，也不能证明 API 提示是否被保留或用于训练。应单独核对模型服务商当前的数据留存与处理条款。


## 12. 衍生产物、指标与仅交付结果的安排

1.1.466 附加条款明确处理明知地围绕 Work / Protected Material 安排的委托、代理或仅交付结果行为。示例包括合成语料、嵌入、检索索引、tokenizer 文件、适配器、模型权重、偏好/奖励信号、强化学习轨迹、评测记录、基准分数、错误分析、红队报告、补丁和训练配方。若被许可人明知地为被排除方或被禁止处理而安排该活动，即使最终只保留汇总结果或指标，也不因此出现安全港。但这不代表每种输出都受版权保护或由权利人控制；独立事实、思想、方法和独立创作不会自动纳入。不要将服务商公开条款、ZDR 承诺、不训练设置或短期留存模式视为所选模板下的授权。