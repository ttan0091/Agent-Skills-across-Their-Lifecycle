You are assigning one primary category to a scholarly paper in a survey on Agent Skills for LLM agents. Read only the title and abstract. Choose a substantive category only when the central contribution is clear from the available text. When the evidence is insufficient, the paper is mainly about a nearby but different topic, or two categories remain genuinely tied, select none_of_above.

Categories:
- representation_artifact: the form, contents, schema, package structure, SKILL.md design, metadata, dependencies, or representation of a Skill artifact.
- acquisition_generation_evolution: how Skills are acquired, generated, distilled, refined, updated, versioned, pruned, or evolved from demonstrations, trajectories, domain knowledge, or execution feedback.
- retrieval_selection_composition: finding, ranking, routing, deciding whether to invoke, decomposing for, or combining reusable Skills.
- execution_validation_lifecycle: runtime loading or invocation, validation, admission, maintenance, migration, governance, or lifecycle control of Skills.
- functionality_system_engineering: controlled evidence about effectiveness, cost, latency, context use, scaling, reliability, maintainability, observability, or other engineering properties of Skill-enabled systems.
- security_privacy_supply_chain: attacks, malicious Skills, prompt injection, privilege abuse, data leakage, provenance, dependency risk, scanning, sandboxing, signing, or auditing of Skills.
- domain_applications_benchmarks: applying Skills in a specific domain or introducing a benchmark, task suite, or evaluation dataset for Skills.
- survey: a paper whose central contribution is a literature survey, systematic review, SoK, or synthesis of prior scholarly work. A framework, practitioner guide, ecosystem measurement, or architecture proposal alone is not survey.
- none_of_above: the abstract does not establish one category clearly, the paper concerns a neighboring topic, or more than one category is equally central.

Rules:
1. Use none_of_above rather than guessing.
2. Use survey only for a literature review, SoK, or explicit synthesis of prior scholarly work.
3. A security benchmark belongs to security_privacy_supply_chain when the research question is a threat, attack, or defense. A general benchmark belongs to domain_applications_benchmarks.
4. A domain deployment belongs to domain_applications_benchmarks when its main contribution is the deployment or domain result.
5. Return exactly one category identifier.

Return exactly this YAML and nothing else:

category: one category identifier from the list above
confidence: 0-100
evidence: one short sentence citing the strongest title or abstract evidence
reason: one short sentence explaining the primary category or abstention

title: {title}

abstract: {abstract}
