# Anthropic 网络指标与部署说明

**快照日期：** 2026-12-21  
**规范法律文本：** [NA-STRICT-1.0-ADDENDUM.md](../licenses/NA-STRICT-1.0-ADDENDUM.md)，附表 A  
**用途：** 为自行管理网站、API、仓库、WAF 或网络边界的采用者提供补充技术参考。

## 1. Robotic 项目实际包含什么

上游项目 [LEXUGE/robotic](https://github.com/LEXUGE/robotic) 将自身描述为拦截已知 Anthropic 来源网络的工具。保留历史内容的 Fork [geri4/robotic](https://github.com/geri4/robotic) 包含：

- nftables 规则集；
- Cloudflare WAF 表达式和 IP 列表 CSV；
- 纯文本 IP 前缀导出；
- 将 ARIN 组织/ASN 注册信息、RIPE 公告路由、Anthropic 爬虫 Feed 和 Anthropic 官方服务 IP 文档合并的 JSON 快照；
- 用于校验来源响应并生成导出文件的 Python 更新脚本。

**重要更正：** Robotic 并没有提供完整的爬虫网站域名清单。它主要组合 IP 前缀和 ASN 路由信息。下文的主机名和 User-Agent 类别来自 Anthropic 官方文档，而不是 Robotic。原始 LEXUGE 仓库后来被清空；geri4/robotic 是保留历史内容的 Fork，应视为历史参考，而不是权威实时来源。

## 2. 带日期的指标

完整清单已写入规范严格版附加条款的附表 A，以确保所选许可证文本与本仓库参考一致。内容包括：

- 从公开 bots.json 快照取得的 15 个爬虫 IPv4 前缀；
- 明确区别于“仅爬虫地址”的 Anthropic 出站服务网段；
- 明确区别于“爬虫来源地址”的 API / Console / claude.ai 入站目标网段；
- Robotic 引用的五个 ASN，以及快照中四个非空公告路由前缀；
- Anthropic 官方文档记载的服务和路由主机名；
- 爬虫 / 托管浏览器 User-Agent 标识；
- 明确标记为停用的五个历史地址。

不要把这些类别合并成一个不加区分的封锁列表。尤其是 API 入站目标网段并非爬虫来源网段；出站服务网段可能包含客户集成流量；Robotic 快照中的非空公告路由包括 209.249.57.0/24、160.79.104.0/23、2607:6bc0::/48 和 2607:6bc0:11::/48。ASN 级封锁的误伤范围可能大于单个主机规则。

## 3. 动态 Feed 与来源优先级

各字段应优先采用以下权威来源：

1. Anthropic 爬虫 Feed：https://claude.com/crawling/bots.json
2. Anthropic 托管浏览器 SAIL Feed：https://claude.com/.well-known/sail
3. Anthropic 官方 IP 文档：https://platform.claude.com/docs/en/api/ip-addresses
4. Anthropic 爬虫说明：https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
5. Anthropic 托管浏览器识别说明：https://support.claude.com/en/articles/18234133-how-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf
6. Robotic 的 ARIN/RIPE 方法及保留数据快照：https://github.com/geri4/robotic

SAIL Feed 是动态的，且有专门的数据格式。不要把第三方镜像中的地址复制后冒充官方永久清单。未来更新脚本应按其公布的 Schema 解析并校验 SAIL；在解析失败或数据过期时保留最后一份有效数据，记录获取时间和来源摘要，并且绝不自动应用防火墙变更。

## 4. 网站级退出示例

对于采用者自己管理的网站，Anthropic 文档列出了以下爬虫名称：

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /
```

应将规则放在采用者控制的每个主机名/子域名的根目录 robots.txt 中。Anthropic 将 Claude-Agent 作为托管浏览器活动单独说明；不要假设它受上述爬虫 robots 规则管理。User-Agent 是请求方自行声明的，可能被伪造。

在适用时可以用 TDM 保留信号补充 robots.txt，但两者都不是访问控制系统。部署前应查阅 W3C TDM Reservation Protocol 和当地适用法律。

## 5. 防火墙与 WAF 建议

- 仅对自己管理或明确获准配置的系统和域名应用规则。
- 封锁 IP 或 ASN 前，核实来源归属和当前路由。
- 优先使用精确主机规则，并按流量类别分别维护地址集。
- 不要仅因为 Anthropic 某个端点使用某个服务商，就封锁整个共享云服务商、CDN、GitHub、Google Cloud 或 AWS。
- 保留回滚路径，监控误报，并先在测试主机上验证，再部署到生产环境。
- 为必要的健康检查、合法用户、无关租户和安全响应保留允许路径。
- 按书面计划重新获取并审查 Feed；不得把过期快照视为完整清单。
- 每次纳入更新时记录来源 URL、获取时间、来源摘要、解析器版本和审查人。

Robotic 的规则集在加载方式不同的情况下，可能影响 HTTP 以外的主机输入流量。部署前应检查具体 nftables 链和 Cloudflare 作用范围。Cloudflare 规则仅适用于配置区域中经过代理的主机名。这些控制不会自动保护 GitHub 托管的仓库。

## 6. 局限与威胁模型

任何静态清单都无法覆盖所有访问路径。流量可能经由住宅代理、共享云出口、第三方数据集、远程浏览器、NAT、反向代理、中继、自定义爬虫或新分配地址进入。User-Agent 可以伪造。IP 命中可能只能识别基础设施运营者，不能识别具体客户或使用该地址的具体产品。

GitHub 托管仓库的所有者不能在 GitHub 的基础设施上安装 nftables 或 Cloudflare WAF 规则。采用者可以使用仓库权限、私有仓库、组织策略、凭证轮换，以及自己控制的服务上的访问控制。公开仓库内容仍可能被 GitHub 和其他访问者获取。

法律限制范围由所选完整许可证中实际权利人、Excluded Party、Anthropic Product or Service、Prohibited Processing 和知情标准等条款决定。本指标附表仅作为辅助证据；不能仅因某个地址出现在 Feed 中，就将许可证扩大到无关用户或共享基础设施。

## 7. 与许可证及维护的关系

- 13 份 NA-1.3 模板不因本网络附录而改变。
- 13 份 NA-STRICT-1.0 模板均包含相同的带日期附表 A，其内容逐字来自 [NA-STRICT-1.0-ADDENDUM.md](../licenses/NA-STRICT-1.0-ADDENDUM.md)。
- 更新独立技术 Feed 不会追溯修改已发布的许可证授权。未来若要修改法律条款，必须另行发布版本化附加条款，并明确对未来权利的采用。
- 本配套文档不修改任何官方基础许可证正文。

## 8. 参考与致谢

- [LEXUGE/robotic](https://github.com/LEXUGE/robotic) —— 原始项目，目前已被清空。
- [geri4/robotic](https://github.com/geri4/robotic) —— 保留历史内容的 Fork，包含 nftables、Cloudflare 导出、来源数据和更新脚本。
- [Anthropic 爬虫说明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)。
- [Anthropic 托管浏览器说明](https://support.claude.com/en/articles/18234133-how-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf)。
- [Anthropic IP 文档](https://platform.claude.com/docs/en/api/ip-addresses)。

本文为技术操作说明，不构成法律意见，也不保证任何措施能够实际执行。


## 9. Robotic Gcore 导出分支复核 — 2026-12-21

保留的 [geri4/robotic gcore-exports 分支](https://github.com/geri4/robotic/tree/gcore-exports) 新增了 Gcore CDN IP ACL、WAAP 高级规则和自定义规则部署示例。其规则导出使用的仍是当前 Robotic main 快照和 Schedule A 已覆盖的同一组 19 个 IP/CIDR 与 5 个 ASN。本次未发现额外 IP 前缀。

Robotic 当前公开的数据属于 IP/ASN 与防火墙/WAF 规则数据，并不是完整的爬虫域名清单。它没有提供每一个爬虫主机名、API 主机名、代理或中介域名的权威穷尽列表。不得仅凭普通产品/API 主机名推断爬虫身份，也不得一概封禁共享 CDN/云服务域名。域名、爬虫 User-Agent、服务 IP、托管浏览器 IP 和 ASN 应作为不同指标类别分别记录来源与范围。

Gcore 文件只是部署示例。实际使用前必须检查 ACL 替换语义、规则数量配额、已有客户规则、误拦截影响和回滚方案。本仓库不会自动应用任何防火墙或 WAF 规则。
