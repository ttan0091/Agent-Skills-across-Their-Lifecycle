# Replication package: Agent Skills across Their Lifecycle

Data and prompts for the systematic review "Agent Skills across Their Lifecycle: A Systematic Review of Formation, Runtime Use, Evaluation, and Security".

## Contents

| Folder | File | Content |
|---|---|---|
| `1_search` | `queries.csv` | Queries and limits for each source |
| | `records_within_source.csv` | 7,738 records after deduplication within each source, with the queries that returned them |
| | `studies_deduplicated.csv` | 6,784 unique studies after merging across sources |
| `2_screening` | `prescreen_check_50.csv` | Check of 50 sampled records that did not become candidates |
| | `candidates_730.csv` | All candidates with both LLM screening calls, the human adjudication, the final decision, and its reason |
| | `false_negative_audit_30.csv` | Human audit of 30 randomly sampled candidates excluded by both LLM calls |
| `3_corpus` | `core_studies_464.csv` | The core studies with categories, publication status, and quality tier |
| | `taxonomy_coding.csv` | Category labels, evidence, and reasons from each coding step |
| `4_prompts` | `01` to `07` | Every prompt used for screening, classification, quality assessment, and corpus coding |
| `5_quality_assessment` | `scores_340.csv` | Eight item scores and the tier of each unpublished primary study |
| | `rationales_340.csv` | Reason and supporting quotation for every score |
| `6_corpus_coding` | `feedback_evolution_105.csv` | Coding behind the feedback-evolution table |
| | `domain_applications_40.csv` | Coding behind the domain-application table |
| | `security_97.csv` | Coding behind the security table |


## License

The data, prompts, and documentation in this repository are licensed under [CC BY 4.0](LICENSE). Paper titles and the passages quoted from the reviewed papers remain the property of their authors.
