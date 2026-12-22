# Anthropic Network Indicators and Deployment Notes

**Snapshot date:** 2026-12-21  
**Canonical legal text:** [NA-STRICT-1.0-ADDENDUM.md](../licenses/NA-STRICT-1.0-ADDENDUM.md), Schedule A  
**Purpose:** supplementary operational reference for adopters who administer their own websites, APIs, repositories, WAFs or network perimeter.

## 1. What Robotic actually contains

The upstream project [LEXUGE/robotic](https://github.com/LEXUGE/robotic) describes itself as a tool to block known Anthropic source networks. Its preserved fork [geri4/robotic](https://github.com/geri4/robotic) contains:

- an nftables ruleset;
- Cloudflare WAF expressions and an IP-list CSV;
- a plaintext prefix export;
- a JSON snapshot combining ARIN organization/ASN registration, RIPE announced-prefix data, Anthropic's crawler feed and Anthropic's published service IP documentation;
- a Python updater that validates source responses and renders exports.

**Important correction:** Robotic does not contain a comprehensive list of crawler website domains. It primarily combines IP prefixes and ASN-derived routes. Hostnames and user-agent categories below are separately taken from Anthropic's official documentation. The original LEXUGE repository was later emptied; geri4/robotic is a preserved fork and should be treated as a historical reference, not as an authoritative live source.

## 2. Dated indicators

The full list is reproduced in Schedule A of the canonical strict addendum so that the selected license text and this repository's reference agree. It includes:

- 15 crawler IPv4 prefixes from the published bots.json snapshot;
- Anthropic outbound service ranges, clearly distinguished from crawler-only addresses;
- inbound API / Console / claude.ai destination ranges, clearly distinguished from source addresses;
- five ASN numbers and four non-empty announced route prefixes in the Robotic snapshot;
- service and routing hostnames documented by Anthropic;
- crawler / hosted-browser user-agent tokens;
- five retired addresses explicitly marked as inactive.

Do not collapse these categories into one undifferentiated blocklist. In particular, inbound API destination ranges are not crawler source ranges. Outbound service ranges can include customer-facing integration traffic. The Robotic snapshot's non-empty announced routes include 209.249.57.0/24, 160.79.104.0/23, 2607:6bc0::/48 and 2607:6bc0:11::/48. ASN-level blocking can have a wider blast radius than a host-specific rule.

## 3. Dynamic feeds and source hierarchy

Use the following sources in descending order of authority for their respective fields:

1. Anthropic crawler feed: https://claude.com/crawling/bots.json
2. Anthropic hosted-browser SAIL feed: https://claude.com/.well-known/sail
3. Anthropic official IP documentation: https://platform.claude.com/docs/en/api/ip-addresses
4. Anthropic crawler guidance: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
5. Anthropic hosted-browser identification: https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf
6. Robotic's ARIN/RIPE methodology and preserved data snapshot: https://github.com/geri4/robotic

The SAIL feed is dynamic and format-specific. Do not hardcode a copied third-party mirror as if it were an official permanent address list. A future updater should parse and validate SAIL according to its published schema, preserve the last known-good copy on parse/expiry failure, record retrieval time and source digest, and never apply a firewall change automatically.

## 4. Website-level opt-out examples

For a website the adopter controls, Anthropic documents these crawler names:

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /
```

Apply the file at the top-level robots.txt of each hostname/subdomain that the adopter controls. Anthropic documents Claude-Agent separately as hosted browser activity; do not assume it is governed by the crawler robots rules. A User-Agent is self-asserted and can be spoofed.

A TDM reservation signal can supplement robots.txt where appropriate, but neither mechanism is an access-control system. Consult the W3C TDM Reservation Protocol and applicable local law before deployment.

## 5. Firewall and WAF guidance

- Apply rules only to systems and domains you administer or are expressly authorized to configure.
- Validate source ownership and current routing before blocking an IP or ASN.
- Prefer narrow host-specific rules and separate sets by traffic category.
- Do not block a whole shared cloud provider, CDN, GitHub, Google Cloud or AWS merely because an Anthropic endpoint uses that provider.
- Preserve a rollback path, monitor false positives, and test on a staging hostname before production deployment.
- Keep an allow path for required health checks, legitimate users, unrelated tenants and security response.
- Re-fetch and review feeds on a documented schedule; never treat a stale snapshot as complete.
- Record source URL, retrieval time, source digest, parser version and reviewer for every promoted update.

The ruleset in Robotic can affect host-input traffic beyond HTTP depending on how it is loaded. Review the exact nftables chain and Cloudflare scope before deployment. Cloudflare rules apply only to proxied hostnames in the configured zone. These controls do not automatically protect a GitHub-hosted repository.

## 6. Limits and threat model

No static list catches every path. Traffic can arrive through residential proxies, shared cloud egress, third-party datasets, remote browsers, NAT, reverse proxies, relays, custom scrapers or newly allocated addresses. User-Agent strings can be forged. An IP match can identify an infrastructure operator without identifying the customer or the specific product using it.

A GitHub-hosted repository owner cannot install nftables or a Cloudflare WAF rule on GitHub's infrastructure. The adopter can use repository permissions, private repositories, organization policies, credential rotation and controls on services they own. Public repository content may still be fetched by GitHub and other visitors.

The legal restriction is defined by the actual Rights Holder, Excluded Party, Anthropic Product or Service, Prohibited Processing and knowledge terms in the selected complete license. This indicator schedule is corroborating evidence only; it does not expand the license to unrelated users or shared infrastructure solely because an address appears in a feed.

## 7. License and maintenance relationship

- The 13 NA-1.3 templates remain unchanged by this network appendix.
- The 13 NA-STRICT-1.0 templates contain the same dated Schedule A, copied byte-for-byte from [NA-STRICT-1.0-ADDENDUM.md](../licenses/NA-STRICT-1.0-ADDENDUM.md).
- Updating a separate technical feed does not retroactively alter a published license grant. A future legal change requires a separately versioned addendum and explicit adoption for future rights.
- The official base-license sections are not modified by this companion document.

## 8. References and acknowledgements

- [LEXUGE/robotic](https://github.com/LEXUGE/robotic) — original project; currently emptied.
- [geri4/robotic](https://github.com/geri4/robotic) — preserved fork with nftables, Cloudflare exports, source data and updater.
- [Anthropic crawler guidance](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler).
- [Anthropic hosted-browser guidance](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf).
- [Anthropic IP documentation](https://platform.claude.com/docs/en/api/ip-addresses).

This document is operational guidance, not legal advice or a guarantee of enforcement.


## 9. Robotic Gcore export branch review — 2026-12-21

The preserved [geri4/robotic gcore-exports branch](https://github.com/geri4/robotic/tree/gcore-exports) adds Gcore CDN IP ACL, WAAP advanced-rule and custom-rule deployment examples. Its rule exports contain the same 19 IP/CIDR entries and five ASNs already covered by the current Robotic main snapshot and Schedule A. No additional IP prefix was identified in that branch.

Robotic's published data is an IP/ASN and firewall/WAF rule feed, not a complete crawler-domain inventory. It does not publish an authoritative exhaustive list of every crawler hostname, API hostname, proxy or intermediary domain. Do not infer crawler identity from an ordinary product/API hostname or block a shared CDN/cloud domain wholesale. Keep domains, crawler User-Agents, service IPs, hosted-browser IPs and ASNs as separate indicator classes, each with its own source and scope.

The Gcore files are deployment examples only. Review the ACL replacement semantics, rule quotas, existing customer rules, false-positive impact and rollback plan before applying them. No firewall or WAF rule should be applied automatically by this repository.
