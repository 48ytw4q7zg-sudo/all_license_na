# NA-AI-RESERVATION-1.0 Addendum — Cross-Provider Model-Use Reservation

**Status:** Official optional project-authored addendum of all_license_na.  
**Use:** Supplement one complete NA-1.3 or NA-STRICT-1.0 template. This file is not a stand-alone license and does not replace the selected base template.

This Addendum supplements the complete custom license to which it is appended (the "Base License"). The Base License and this Addendum together form one combined custom license. The Rights Holder adopting the combined text must append this Addendum in full, preserve every original-license notice, and replace the template's SPDX identifier with a distinct composite `LicenseRef-` identifier that identifies both the selected Base License and this Addendum. For example: `LicenseRef-MITNA-1.3-AI-RESERVATION-1.0`. Do not identify the combined text solely as MIT, Apache-2.0, GPL, BSD, or another unmodified standard license.

If this Addendum conflicts with the Base License, it narrows the public grant only to the extent the relevant Rights Holder owns or controls the affected rights and applicable law permits the restriction. It does not retroactively change earlier grants, create rights that the Rights Holder does not own, or override a stricter restriction in the Base License. In particular, this Addendum does not create an exception to any Anthropic-specific prohibition in the selected NA template.

## 1. Definitions

1.1 **"Work"** means the software, source code, object code, documentation, research, prose, datasets, prompts, benchmarks, model weights, specifications, designs, configurations, UI assets, and other material made available by the Rights Holder under the Base License.

1.2 **"Protected Material"** means the Work and any copy, extract, substantial portion, adaptation, modification, compilation, dataset, embedding, index, prompt, model artefact, or other material that contains, reproduces, adapts, or materially embodies protectable expression or other rights in the Work. It does not include unprotected ideas, facts, methods, functionality, or independently created material merely because it is similar to or informed by the Work.

1.3 **"AI System"** means a machine-learning, statistical-learning, generative, predictive, ranking, retrieval, classification, embedding, agentic, or other computational system that derives outputs or behavior from trained or learned parameters, examples, representations, or data. It includes foundation models, large language models, image/audio/video models, code models, embedding and reranking models, and model-based agents.

1.4 **"AI Provider"** means any natural person or legal entity that develops, trains, fine-tunes, evaluates, distributes, hosts, operates, or makes an AI System or AI-enabled service available, including its controlled affiliates and persons acting on its behalf for the relevant activity. A provider is covered by conduct and function, not by a fixed company blacklist.

1.5 **"Model Development Use"** means using the Work or Protected Material, in whole or in part, to pre-train, train, continue-train, fine-tune, post-train, distill, compress, align, adapt, or otherwise develop or improve an AI System; to create training, preference, reward, evaluation, synthetic, or benchmark data for such a system; or to evaluate, rank, select, or benchmark an AI System where the results are used to develop, improve, market, or commercially qualify that system or service.

1.6 **"Persistent Model-Directed Use"** means retaining, indexing, embedding, caching beyond a transient session, adding to a knowledge base or retrieval corpus, or otherwise storing the Work or Protected Material so that an AI System or its users can retrieve, reuse, or learn from it beyond the immediate request that caused it to be supplied.

1.7 **"Temporary User-Directed Inference"** means a single, user-initiated inference session for the user's own lawful, non-Excluded purpose, where the AI Provider processes only what is reasonably necessary to answer that request and does not use the Work or Protected Material for Model Development Use or Persistent Model-Directed Use. A transient prompt cache and security or abuse logs retained only for the minimum period required by law or strictly necessary to protect the service are not, by themselves, Persistent Model-Directed Use.

1.8 **"Rights Holder"** means the person or entity that owns or controls the particular right in the Work and has authority to license or reserve it. A repository owner, maintainer, uploader, employer, contributor, or account holder is not a Rights Holder solely because of that status.

## 2. Cross-provider reservation

2.1 **No model-development grant.** No license or permission is granted by this combined text to any AI Provider to engage in Model Development Use of the Work or Protected Material. This reservation applies regardless of the provider's identity, location, commercial status, the model's size, whether its weights are open or closed, whether the model is local or hosted, or whether the use is described as research, safety, evaluation, benchmarking, product improvement, or another purpose.

2.2 **No knowing provision for model development.** A licensee must not knowingly submit, upload, transmit, expose, license, sell, or otherwise provide the Work or Protected Material to an AI Provider for Model Development Use, and must not direct, authorize, procure, fund, or facilitate another person to do so. This applies through APIs, cloud platforms, IDEs, coding assistants, agents, model routers, retrieval systems, data brokers, contractors, subcontractors, evaluation vendors, and other intermediaries.

2.3 **No persistent model-directed use.** A licensee must not knowingly place the Work or Protected Material into a persistent AI knowledge base, retrieval-augmented generation corpus, vector database, embedding index, prompt library, or model-service context that permits ongoing or third-party retrieval, except under a separate written authorization from the actual Rights Holder. This clause does not prohibit an ordinary source-code repository, deterministic search index used solely for conventional software navigation, or a private non-AI search index that does not perform Model Development Use.

2.4 **Open and closed models are treated consistently.** The reservation is not a blanket ban on every closed-source product, nor does an open-weights label create an automatic exception. The restricted conduct is the defined Model Development Use and Persistent Model-Directed Use. An open-weights, self-hosted, academic, non-profit, or internal model is covered when it is used for those purposes.

## 3. Narrow temporary-assistance condition

3.1 A licensee may use Temporary User-Directed Inference with an AI Provider that is not otherwise excluded by the Base License only where, before submitting the Work or Protected Material, the licensee reasonably verifies that the applicable service terms or binding account-level settings prohibit the provider from:
(a) using the submitted material for Model Development Use;
(b) retaining it for Persistent Model-Directed Use;
(c) disclosing it to another provider for either prohibited purpose; and
(d) using the material for product improvement, human review, evaluation, or benchmarking beyond session delivery, except for narrowly limited security or abuse processing required by law.

3.2 If the licensee cannot reasonably verify those conditions, the licensee must not submit the Work or Protected Material to that service. A product label such as "private", "enterprise", "zero retention", "open", or "secure" is not sufficient by itself; the actual applicable terms and settings control.

3.3 The limited allowance in Section 3.1 grants no independent license to the AI Provider. The provider may process only the minimum material needed for the user's session, and only as permitted by the Base License and applicable law. It does not override a stricter provider-specific restriction in the Base License.

## 4. Anti-circumvention and outputs

4.1 A licensee must not knowingly evade this Addendum by fragmenting, encoding, translating, paraphrasing, summarizing, embedding, transforming, synthesizing, routing, or laundering Protected Material through an intermediary or separate account for a prohibited purpose.

4.2 A licensee must not knowingly procure or accept a model, dataset, embedding, index, evaluation result, synthetic corpus, patch, or other deliverable created through prohibited Model Development Use of the Work, where the licensee knows or has clear specific notice of that provenance.

4.3 This Addendum does not declare that every model output, parameter, weight, statistic, or behavior influenced by the Work is automatically a copyright derivative or owned by the Rights Holder. Any contractual restriction applies only to the conduct expressly described here and only to the extent permitted by applicable law.

## 5. Separate authorization and rights-holder authority

5.1 A separate permission must be a specific written agreement issued by the actual Rights Holder or a representative with documented authority. It must identify the Work, the authorized AI Provider, the permitted operations and model purposes, the duration, retention, security, onward disclosure, and applicable deletion obligations.

5.2 A user, repository maintainer, employer, uploader, contributor, or account holder cannot authorize use of rights that person does not own or control. No self-attestation, payment, platform setting, or general terms-of-service statement substitutes for the specific written authorization required by this Section.

## 6. Lawful limits and independent activity

6.1 Nothing in this Addendum asserts that copyright subsists in facts, ideas, methods, functionality, or every model output, or that every act of machine learning is infringing in every jurisdiction. Statutory exceptions, fair use, text-and-data-mining rules, non-waivable rights, and other mandatory law remain applicable.

6.2 Independent criticism, commentary, reporting, research, security review, accessibility work, and safety auditing are not prohibited merely because they discuss AI Providers or AI Systems. They remain subject to the Base License, the actual rights in the material, and applicable law.

6.3 This Addendum does not restrict a person's unrelated use of AI Systems where the Work or Protected Material is not accessed, disclosed, processed, or used in connection with that activity.

## 7. Notice, records, and flow-down

7.1 Every copy or substantial portion distributed under the combined license must retain the complete Base License, this entire Addendum, all original copyright and permission notices, the composite `LicenseRef-` identifier, and required provenance notices.

7.2 Each redistributor must pass the complete combined terms to every onward recipient. A downstream license or platform term cannot enlarge the public grant or authorize Model Development Use or Persistent Model-Directed Use of rights the redistributor does not own.

7.3 A licensee must keep reasonably sufficient records of the AI-provider settings or contractual terms it knowingly relies on for Temporary User-Directed Inference. This does not require collecting prompts, source code, credentials, or unrelated personal data merely to create an audit trail.

## 8. Breach and remediation

8.1 Deliberate Model Development Use, deliberate Persistent Model-Directed Use, knowing circumvention, or knowing falsification of a compliance record is a material breach. To the extent permitted by applicable law, rights of the breaching licensee under the combined license terminate upon that breach. Intentional conduct is not eligible for automatic reinstatement.

8.2 If material is routed or retained without the licensee's knowledge and without its direction or authorization, the licensee must, promptly after discovery: stop further submissions; disable the affected route; take reasonable steps to isolate affected copies and outputs; request deletion where a provider offers a deletion channel; and retain only proportionate incident records. A deletion request does not prove that deletion occurred.

8.3 A remediation period does not authorize continued prohibited processing. Compliant downstream recipients who did not participate in or knowingly continue a breach are not automatically terminated solely because another party breached this Addendum.

## 9. Disclaimer and status

THE WORK AND THIS ADDENDUM ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, TO THE EXTENT PERMITTED BY APPLICABLE LAW. This Addendum is a custom, source-available restriction module. It is not a stand-alone license, is not an unmodified SPDX license, and is not an OSI-approved open-source license. Enforceability, ownership, exceptions, and available remedies depend on the relevant rights, facts, contracts, and jurisdiction.

---

**Provenance:** Project-authored optional cross-provider AI-processing reservation maintained by all_license_na.  
**NA-edition author:** Qxw · **Upstream concept:** The Shop / MITNC · **Project:** https://github.com/48ytw4q7zg-sudo/all_license_na
