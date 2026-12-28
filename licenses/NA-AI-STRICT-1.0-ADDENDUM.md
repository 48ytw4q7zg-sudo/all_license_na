# NA-AI-STRICT-1.0 Addendum — No AI Use in the Licensed Project

**Status:** Official optional project-authored strict addendum of all_license_na.  
**Use:** Append this complete module to one complete NA-1.3 or NA-STRICT-1.0 template. This file is not a stand-alone license and does not replace the selected base template.

This Addendum supplements the complete custom license to which it is appended (the "Base License"). Together they form one combined custom license. The adopting Rights Holder must append this Addendum in full, preserve the entire Original License and Base License, and replace the template's SPDX identifier with a distinct composite `LicenseRef-` identifier, for example `LicenseRef-MITNA-Strict-1.0-AI-STRICT-1.0`. Do not identify the combined text solely by the name or SPDX identifier of an unmodified standard license.

This is the most restrictive AI-use option in the repository. It prohibits use of any AI System in connection with the Licensed Project, not merely training by a named provider or use of a closed-weight model. It is intended only for Rights Holders who can realistically maintain a project without AI-assisted work. It does not retroactively change earlier grants, create rights the Rights Holder does not own, or guarantee enforceability in every jurisdiction. Any stricter provider-specific condition in the Base License remains in force.

## 1. Definitions

1.1 **"Work"** means the software, source code, object code, documentation, research, prose, datasets, prompts, benchmarks, model weights, specifications, designs, configurations, UI assets, and other material made available by the Rights Holder under the Base License.

1.2 **"Protected Material"** means the Work and any copy, extract, adaptation, modification, patch, translation, summary, compilation, dataset, embedding, index, prompt, model artefact, or other material that contains, reproduces, adapts, or materially embodies protectable expression or other rights in the Work. It does not include unprotected ideas, facts, methods, functionality, or independently created material merely because it is similar to or informed by the Work.

1.3 **"Licensed Project"** means the repository, software, package, product, service, dataset, model, hosted service, deliverable, or other project that incorporates, contains, distributes, makes available, or is developed from all or a substantial part of the Work, including its project-specific development, review, build, testing, deployment, operation, maintenance, support, and documentation lifecycle.

1.4 **"AI System"** means any machine-learning, statistical-learning, generative, predictive, ranking, retrieval, classification, embedding, agentic, or other computational system that derives outputs or behavior from trained or learned parameters, examples, representations, or data. It includes local and remote models, open-weight and closed-weight systems, foundation models, large language models, coding assistants, agents, and AI-enabled IDE, CI, hosting, search, or productivity features.

1.5 **"AI-Linked Project Activity"** means any use of an AI System to plan, design, specify, create, write, generate, review, summarize, translate, refactor, debug, test, evaluate, benchmark, build, package, deploy, host, operate, monitor, maintain, document, market, or support the Licensed Project, or to make a decision that materially determines its content, design, implementation, or release.

1.6 **"Rights Holder"** means the person or entity that owns or controls the particular right in the Work and has authority to license or reserve it. A repository owner, maintainer, uploader, employer, contributor, or account holder is not a Rights Holder solely because of that status.

## 2. No AI use in the Licensed Project

2.1 **Project-wide prohibition.** A licensee must not use, direct, enable, integrate, rely upon, or permit any AI System to perform an AI-Linked Project Activity. This prohibition applies regardless of the provider, model, model weights, hosting location, privacy setting, payment tier, retention period, or asserted training policy.

2.2 **Full lifecycle.** Section 2.1 applies to project planning, requirements, design, architecture, coding, code completion, review, refactoring, translation, debugging, testing, security analysis, evaluation, benchmarking, data preparation, documentation, build, packaging, deployment, hosting, runtime, monitoring, incident response, maintenance, customer support, and project-specific communications.

2.3 **Local and remote systems.** The prohibition covers public and private services, third-party hosted APIs, enterprise instances, self-hosted models, locally installed models, open-weight models, closed-weight models, agent frameworks, IDE features, plugins, connectors, model routers, retrieval systems, and AI-enabled services operated by or for the licensee. A zero-data-retention promise, ephemeral inference mode, local execution, open weights, or absence of model training does not create an exception.

2.4 **No project-specific routing or output acceptance.** A licensee must not knowingly arrange for an intermediary, contractor, employee, agent, subcontractor, model host, or service provider to perform an AI-Linked Project Activity. A licensee must not knowingly integrate into the Licensed Project any code, documentation, dataset, patch, design, model artefact, or other deliverable generated or materially shaped through an AI-Linked Project Activity.

2.5 **No AI-development use.** No AI Provider receives permission under the combined license to use the Work or Protected Material for pre-training, training, fine-tuning, post-training, distillation, alignment, embedding, indexing, retrieval corpora, synthetic datasets, model evaluation, benchmarking, or product improvement. This reservation applies even where the Work is made public or the AI System is open-weight, locally hosted, academic, non-profit, or internally operated.

## 3. Unrelated activity and ordinary tools

3.1 A person's use of an AI System for genuinely unrelated work is outside this Addendum only where the Licensed Project, Work, and Protected Material are not accessed, disclosed, processed, used as context, or otherwise involved.

3.2 Deterministic tools that do not use an AI System, including ordinary compilers, formatters, static text search, conventional build systems, and human-operated version-control tools, are not prohibited merely because they are automated.

3.3 Independent criticism, commentary, reporting, or research about AI Systems is not prohibited merely because it concerns those systems, provided it does not involve an AI-Linked Project Activity or unauthorized use of Protected Material.

## 4. Rights-holder authorization

4.1 No exception is created by a provider's terms of service, a zero-retention setting, private deployment, user consent, employment relationship, or a claim of repository ownership.

4.2 A specific written exception may be granted only by the actual Rights Holder or a representative with documented authority over the relevant rights. It must identify the Work, the AI System and provider, the precise project activity, the permitted material, duration, retention, onward disclosure, and whether the exception applies to future versions. No general or implied authorization is made by this Addendum.

## 5. Anti-circumvention; outputs and records

5.1 A licensee must not knowingly evade this Addendum by fragmenting, encoding, translating, paraphrasing, summarizing, transforming, embedding, routing, or laundering project material through a separate account, clean-room intermediary, contractor, dataset broker, agent, or results-only arrangement.

5.2 This Addendum does not declare that every AI output, parameter, weight, statistic, or behavior influenced by the Work is automatically a copyright derivative or owned by the Rights Holder. It imposes a condition on the licensee's defined project conduct only to the extent permitted by applicable law.

5.3 A licensee must keep reasonably sufficient records of its project workflow and any written exception it relies on. This does not authorize continuous surveillance or unnecessary collection of prompts, credentials, personal data, or unrelated source code.

## 6. Redistribution and flow-down

6.1 Every copy or substantial portion distributed under the combined license must include the complete Original License, the Base License, this Addendum, all original copyright and permission notices, the composite `LicenseRef-` identifier, and required attribution.

6.2 Each redistributor must pass the complete combined terms to every onward recipient. A downstream license, platform term, contractor agreement, or service setting cannot enlarge the public grant or waive a restriction on rights the redistributor does not own.

## 7. Breach and remediation

7.1 Deliberate AI-Linked Project Activity, deliberate Model Development Use, knowing circumvention, or knowing falsification of a compliance record is a material breach. To the extent permitted by applicable law, the breaching licensee's rights under the combined license terminate upon the breach. Intentional conduct is not eligible for automatic reinstatement.

7.2 If an AI System is unexpectedly invoked without the licensee's knowledge or authorization, the licensee must promptly stop the activity, disable the integration, isolate affected materials and outputs, and take reasonable steps to remove or replace affected contributions before further use or distribution. A deletion request does not prove that a provider completed deletion.

7.3 Compliant downstream recipients who did not participate in or knowingly continue a breach are not automatically terminated solely because another party breached this Addendum. Accrued claims and remedies remain subject to applicable law.

## 8. Lawful limits and disclaimer

Nothing in this Addendum asserts ownership of unprotected ideas, facts, methods, functionality, or every model output, or overrides non-waivable statutory rights and exceptions. The Work and this Addendum are provided "AS IS", WITHOUT WARRANTY OF ANY KIND, to the extent permitted by applicable law. This is a custom, source-available restriction module, not a stand-alone license, not an unmodified SPDX license, and not an OSI-approved open-source license. Enforceability and available remedies depend on the relevant rights, facts, contracts, and jurisdiction.

---

**Provenance:** Project-authored optional strict, provider-neutral AI-use restriction maintained by all_license_na.  
**NA-edition author:** Qxw · **Upstream concept:** The Shop / MITNC · **Project:** https://github.com/48ytw4q7zg-sudo/all_license_na
