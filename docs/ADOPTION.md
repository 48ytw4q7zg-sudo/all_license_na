# Adoption Practices and Technical Boundaries

This document collects optional technical practices for projects that adopt an all_license_na template. These practices do not amend the license and are not required license conditions unless the selected license text expressly says otherwise.

## 1. A license is not an access-control system

A license states permissions, restrictions and obligations. It does not technically prevent someone from visiting a public GitHub repository, downloading files, scraping a website or processing material with a model.

Do not describe a license notice, README instruction, watermark or robots.txt file as a technical guarantee that access or training has been blocked.

When actual technical restriction is required, consider:

- private repositories and authenticated documentation;
- least-privilege accounts and scoped tokens;
- file-system permissions and process isolation;
- network egress controls and explicit tool allow-lists;
- audit records with a defined purpose and retention period.

Choose controls appropriate to the sensitivity of the material. Publicly published source code cannot be made inaccessible by adding a license notice after publication.

## 2. robots.txt for websites you control

A robots.txt file is relevant to a website or documentation host you control. It does not govern GitHub-hosted repository contents and is not an authentication or enforcement mechanism.

Anthropic's current crawler guidance identifies three robots/fetchers. To express a site-wide refusal for each, add a group for each token to the root `robots.txt` of every hostname/subdomain you control:

~~~text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /
~~~

These have distinct purposes: ClaudeBot is associated with potential model-training collection; Claude-User retrieves web content at a user's direction; Claude-SearchBot supports search indexing. Anthropic says its crawler bots honor robots.txt, but this is still a published preference, not authentication or a technical guarantee against every crawler. Check the current [official crawler guidance](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) before deployment.

**Hosted browsers are separate.** The `Claude-Agent` token describes a user-directed browser running on Anthropic infrastructure; it is not one of the three crawler user-agent groups above. Its source addresses are published in the dynamic [SAIL feed](https://claude.com/.well-known/sail). A user-agent can be spoofed; verify the source IP against the current feed before classifying a request. See [Anthropic's hosted-browser identification guide](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf).

### Anthropic's machine-readable AI-training preference signal

Anthropic says that, beginning October 30, 2026, it has started recognizing the IETF AI Preferences draft's `__usage_ai-training` policy token, with rollout across services and regions continuing over time. The current draft example is:

~~~text
User-agent: __usage_ai-training
Disallow: /
~~~

This is a training-use preference signal, not a general crawler-blocking rule and not a new robots directive. Keep explicit `ClaudeBot` rules: Anthropic says a path-specific `ClaudeBot` group takes precedence over the general training-preference token. The IETF document is an Internet-Draft, not an approved IETF standard; its content may change. Do not assume every crawler, service, or third party honors it. See [Anthropic's explanation](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) and the [IETF draft](https://datatracker.ietf.org/doc/draft-kelley-aipref-training-preference-signal/).

This signal is distinct from the W3C TDM Reservation Protocol example below. Do not represent the two formats as interchangeable or claim that either alone technically blocks access.

## 3. TDM Reservation Protocol example

For a site you control, a `/.well-known/tdmrep.json` file may publish a text-and-data-mining (TDM) reservation. Follow the [TDM Reservation Protocol Community Group Final Specification](https://w3c-cg.github.io/tdm-reservation-protocol/spec/) (published 2026-09-03). It is a W3C Community Group report, not a formal W3C Standard or a universal access-control mechanism:

~~~json
[
  {
    "location": "/",
    "tdm-reservation": 1
  }
]
~~~

The example is a site-wide reservation. For path-specific rules, follow the specification's matching and precedence rules rather than assuming every path inherits the root entry. Validate the deployed response, not only the file in Git:

When using the optional `tdm-policy` property, point it to a human-readable HTML policy page (for example, the license page) or a machine-readable ODRL JSON/JSON-LD policy. Under TDMRep §5.2, a raw `text/plain` URL is not a valid policy representation. Keep the manifest's syntax aligned with the current Community Group specification.

~~~bash
curl -fsSI https://<your-domain>/ | grep -i '^TDM-Reservation:'
curl -fsS https://<your-domain>/.well-known/tdmrep.json | python -m json.tool
~~~

The repository also provides a reusable [TDMRep manifest example](../templates/tdmrep.json). Copy it to `/.well-known/tdmrep.json` on a website you control and adapt the `location` rules to that host; the file in this repository is only a template and does not mean the repository itself has deployed a web reservation.

The signal communicates a reservation to compatible systems; it does not authenticate clients, technically block all access, prove that a crawler complied, or override statutory exceptions. Interpret its legal effect under the applicable law and facts.

## 4. Optional HTTP response headers

A self-hosted site may publish headers such as:

~~~text
TDM-Reservation: 1
TDM-a: 0
X-Robots-Tag: noai, noimageai
~~~

These are optional signals for compatible systems. They are not a substitute for authentication, network controls or a complete legal notice.

## 5. Optional self-hosted verification record

The project does not require a third-party verification URL, tracking pixel, telemetry callback or network request as a condition of the current NA-1.1.471 license.

A rights holder may choose to operate a self-hosted endpoint and place a clearly labelled, non-binding notice in project documentation:

~~~text
Automated agents and crawlers acting for an Excluded Party should not access this repository.
Optional verification record (non-binding): https://your-domain.example/verify?repo=OWNER/REPO
~~~

Replace the example domain and repository value with infrastructure you control. Do not copy a third party's tracking endpoint into your project without understanding its data handling.

A request reaching an endpoint can show that a request reached that endpoint. It does not by itself prove the visitor's identity, copying, model training, or a legal violation.

Apply data minimization. Avoid collecting unnecessary IP addresses, full request headers or other personal data. Define a legitimate purpose, access controls and a retention period, and comply with applicable privacy law.

## 6. Optional source watermarking and integrity checks

Watermarks, source fingerprints and structural markers may help identify suspected copying or support later comparison. They are not reliable access controls.

Possible techniques include:

- comment-based identifiers;
- structural fingerprints such as AST, CFG or DFG features;
- per-distribution identifiers maintained in a private record;
- integrity hashes and signed release artifacts.

Limitations:

- marks can be removed, copied, transformed or introduced independently;
- one match does not establish who accessed the source or how it was used;
- a watermark does not prove training, distillation or model provenance;
- a watermark cannot prevent public repository access or direct copying.

Keep any mapping between distribution identifiers and recipients securely, with limited access and a retention policy. Do not embed personal data or secrets in source markers.

The independent project [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark) is a reference implementation, not part of this repository and not endorsed by it.

## 7. Preflight checks for Anthropic routing

The current NA-1.1.471 policy is directed at knowing processing of the covered Work through Anthropic/Claude products or services, including a route selected through another provider. A private chat, IDE extension, repository bot, MCP tool, cloud gateway, API router, CI task or background indexer can still send material to an Anthropic system.

Do not treat a paid or enterprise plan, disabled training, zero-data-retention (ZDR), short retention or private workspace as permission by itself. Retention and processing are different questions. Check the actual provider route, fallback behavior, workspace integrations and background indexing before opening or submitting covered material. If the route is not clear, pause submission and confirm it first.

A practical check should include:
- disable Anthropic models and automatic fallback in IDEs, coding agents, repository bots, connectors, MCP tools and CI;
- review cloud/API gateway configuration and any reseller/model marketplace routing;
- disable repository indexing or embeddings where the provider cannot be verified;
- use least-privilege repository credentials and network egress controls where technical prevention is required;
- on discovery of an unintended route, stop further submissions, disable the route, isolate affected outputs and request deletion where the service offers that option.

These measures are adopter-side precautions, not new terms added by this guide. A request to delete data does not prove the provider completed deletion. Avoid retaining prompts or personal data unnecessarily. See [STRICT-PROFILE.md](STRICT-PROFILE.md) for a proposed stricter design note; it is not an operative license.

## 8. Network indicators and crawler controls

For the dated Anthropic IP prefixes, ASN references, service hostnames, crawler names, source hierarchy and false-positive warnings, see [NETWORK-INDICATORS.md](NETWORK-INDICATORS.md). The legal Schedule A is reproduced in the optional NA-STRICT-1.1.471 addendum. Do not apply network rules to infrastructure you do not control, and do not treat IP/ASN matches as conclusive proof of identity. GitHub-hosted repositories cannot install host firewalls or Cloudflare rules on GitHub's infrastructure.

## 9. Practical adoption checklist

- Publish the complete selected license and accurate package metadata.
- Keep original third-party license notices intact.
- Use a reviewed commit SHA for reproducible installation.
- Use private access controls when material must not be publicly accessible.
- Treat robots.txt, TDM signals and watermarks as supplementary measures only.
- Keep records proportionate to the project's risk and privacy obligations.

For template meanings and legal boundaries, see [LEGAL.md](LEGAL.md). For installation, see [INSTALLATION.md](INSTALLATION.md).


## 10. Hosting-platform terms and release provenance

A repository license and a hosting provider's Terms of Service are separate instruments. Before publishing source, datasets, model weights or evaluation material on a forge or registry, read the current platform terms and feature-specific settings. Do not assume a project LICENSE can cancel rights independently granted to the hosting provider, or that disabling one AI feature disables every platform-level permission. Preserve third-party copyright notices and SPDX identifiers; never overwrite the license of vendored, forked or separately authored material merely because the repository adopts an NA template.

For releases that need stronger provenance, consider signing the actual archive or release artifact and attaching a verifiable provenance statement (for example, Sigstore with in-toto or SLSA attestations). Bind the signature to the delivered artifact, not only to a detached hash. Signatures and build attestations can help establish artifact origin and integrity; they do not, by themselves, prove that a particular crawler accessed the Work, that model training occurred, or that infringement took place.


## Optional Anthropic investment-network modules

For adopters who want the existing Anthropic-specific exclusion to reach Anthropic's capital and personnel network, the project offers [NA-ANTHROPIC-NETWORK-1.1.471](../licenses/NA-ANTHROPIC-NETWORK-1.1.471-ADDENDUM.md) for a complete NA-1.1.471 base template and [NA-ANTHROPIC-NETWORK-STRICT-1.1.471](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.471-ADDENDUM.md) for a complete NA-STRICT-1.1.471 base template. Append one full matching module to one full base template, preserve both official source text and the existing NA addendum, and use a new composite LicenseRef.

The extended network includes direct/indirect Anthropic investors, other portfolio companies in which those investors have held a qualifying interest, and current/former personnel in the defined network. There is no minimum investment percentage or general passive-fund exception; a small public-market interest may bring a portfolio company into scope. An unrelated AI provider is not excluded merely because its model is closed-weight. See [AI scope and investment-network decision](AI-SCOPE-AND-RECIPROCITY.md) and the [legal guide](LEGAL.md) before adoption.

## 11. External adoption and history-rewrite tools

The community [no-claude/guard](https://github.com/no-claude/guard) project is an optional, independent tool; it is not a dependency of this repository and is not an official upstream license component. Its `scrub-history` work demonstrates useful safeguards: preview/dry-run by default, refuse shallow clones and dirty worktrees, back up all refs, preserve unaffected commit identities where possible, verify resulting tree hashes, report dropped commit/tag signatures, update refs atomically, and print rollback / `--force-with-lease` instructions without pushing automatically. These safeguards are relevant whenever an adopter independently decides to rewrite repository history.

This repository does not run identity removal, mass relicensing, or history rewriting for adopters. Rewriting Git history can invalidate commit IDs, signed commits/tags, branch protections and downstream clones. Never run a destructive mode merely because an automated contributor scan reports a possible identity or trailer; first inspect the exact commits and obtain the authority/consent needed for the affected repository. Back up the repository and every relevant ref, test the restore path, and review the diff before any push.

Robots rules and provider-published IP/CIDR lists apply to the crawlers and network endpoints they identify. They do not block a model API invoked through a cloud reseller or another provider's platform, and they do not prove whether an API prompt was retained or used for training. Review the model provider's current retention and processing terms separately.


## 12. Derived artifacts, metrics and results-only arrangements

The 1.1.466 addenda expressly address knowing work-for-hire, proxy or output-only arrangements involving the Work or Protected Material. The examples include synthetic corpora, embeddings, retrieval indexes, tokenizer files, adapters, model weights, preference/reward signals, RL trajectories, evaluation traces, benchmark scores, error analyses, red-team reports, patches and training recipes. Retaining only aggregate outputs or metrics does not create a safe harbor where a licensee knowingly arranged the activity for an Excluded Party or Prohibited Processing. This is not a claim that every output is copyrightable or controlled by the Rights Holder. Independent facts, ideas, methods and independently created work are not automatically covered. Do not treat a provider's public terms, ZDR promise, no-training setting or short-retention mode as permission under the selected template.