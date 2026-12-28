"""Recomputes the counts reported in the paper from the CSV files. Standard library only: python3 check_counts.py"""
import csv, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def read(path):
    with open(os.path.join(HERE, path), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


failed = 0


def check(name, got, expected):
    global failed
    ok = got == expected
    failed += not ok
    print(("ok   " if ok else "FAIL ") + f"{name}: {got}" + ("" if ok else f" (paper: {expected})"))


records = read("1_search/records_within_source.csv")
returns = Counter()
for r in records:
    returns[r["source"]] += int(r["query_returns"])
tracing = ("Semantic Scholar", "OpenAlex")
check("query returns", sum(returns.values()), 14352)
check("citation-tracing returns", sum(returns[s] for s in tracing), 5338)
check("records after within-source deduplication", len(records), 7738)
studies = read("1_search/studies_deduplicated.csv")
check("unique studies", len(studies), 6784)

cand = read("2_screening/candidates_730.csv")
check("candidates", len(cand), 730)
check("candidates without a matching record in studies_deduplicated.csv (see README)",
      sum(c["study_id"] == "" for c in cand), 5)
agree = [c for c in cand if c["calls_agree"] == "yes"]
check("candidates on which both calls agree", len(agree), 669)
n = len(cand)
one, two = Counter(c["call_1_label"] for c in cand), Counter(c["call_2_label"] for c in cand)
expected = sum(one[k] * two[k] for k in one) / n / n
check("Cohen's kappa", round((len(agree) / n - expected) / (1 - expected), 3), 0.815)
check("excluded by both calls", Counter(c["call_1_label"] for c in agree if c["call_1_label"] != "include_core"),
      Counter(exclude_adjacent=169, include_equivalent=19))
fn_audit = read("2_screening/false_negative_audit_30.csv")
check("false-negative audit sample", len(fn_audit), 30)
check("false-negative audit decisions", Counter(r["human_audit_decision"] for r in fn_audit),
      Counter(confirm_exclude=29, borderline_related_approach=1))
check("final decisions", Counter(c["final_decision"] for c in cand), Counter(include=464, exclude=266))

core = read("3_corpus/core_studies_464.csv")
check("core studies", len(core), 464)
check("primary categories", Counter(c["primary_category"] for c in core), Counter(
    acquisition_generation_evolution=162, security_privacy_supply_chain=97, domain_applications=40,
    representation_artifact=38, retrieval_selection_composition=36, functionality_system_engineering=28,
    execution_validation_lifecycle=23, benchmarks=19, survey=15, ecosystem_and_infrastructure=6))
check("formally published", sum(c["formally_published"] == "yes" for c in core), 111)

quality = read("5_quality_assessment/scores_340.csv")
check("quality tiers", Counter(q["tier"] for q in quality),
      Counter({"strong": 102, "moderate": 160, "limited": 60, "no empirical evaluation": 18}))
ITEMS = ["fair_comparison", "test_independence", "outcome_judgment", "repetition", "breadth", "setup_detail",
         "availability", "limitations"]


def tier(row):
    core_items = [int(row[i]) for i in ITEMS[:4] if row[i] != "na"]
    items = [int(row[i]) for i in ITEMS if row[i] != "na"]
    if not items:
        return "no empirical evaluation"
    if core_items.count(0) >= 2 or not core_items or sum(core_items) / 2 / len(core_items) < 0.4:
        return "limited"
    if 0 not in core_items and sum(items) / 2 / len(items) >= 0.7:
        return "strong"
    return "moderate"


check("tiers that differ from the grading rule", sum(tier(q) != q["tier"] for q in quality), 0)


def codes(path, field, keep=None):
    return Counter(r["code"] for r in read(path) if r["field"] == field and (keep is None or r["cite_key"] in keep))


path = "6_corpus_coding/feedback_evolution_105.csv"
methods = {r["cite_key"] for r in read(path) if r["field"] == "guard" and r["code"] != "not_applicable"}
check("feedback evolution: update methods", len(methods), 102)
check("  feedback", codes(path, "feedback", methods), Counter(oracle=71, oracle_free=21, both=9, not_stated=1))
check("  check before keeping", codes(path, "guard", methods),
      Counter(retest_passed=5, aggregate=34, current_only=22, none=41))
check("  model training", codes(path, "policy", methods), Counter(frozen=78, co_trained=19, curator_only=5))
check("  what is edited", codes(path, "edit_target", methods), Counter(text=50, code=3, multiple=49))
tests = codes(path, "test_independence", methods)
check("  test tasks", (tests["new_tasks"], tests["both"], tests["same_tasks"], tests["online"],
                       tests["not_stated"] + tests["no_task_eval"]), (58, 11, 16, 11, 6))

path = "6_corpus_coding/domain_applications_40.csv"
check("domain: comparison", codes(path, "comparison"), Counter(with_without=22, other_baseline=4, none=14))
check("domain: metric", codes(path, "metric"),
      Counter(reference=16, physical=7, expert=3, llm_judge=1, mixed=8, none=5))
check("domain: Skill origin", codes(path, "skill_source"), Counter(expert=27, generated=7, both=4, collected=2))
check("domain: Skill content", codes(path, "skill_content"), Counter(with_tools=27, text_only=13))
check("domain: basis", codes(path, "test_basis"),
      Counter(task_set=26, case_study=7, deployment=4, artifact_analysis=3))
check("domain: harm", codes(path, "domain_risk"), Counter(tested=5, designed=22, none=13))

path = "6_corpus_coding/security_97.csv"
check("security: risk source", codes(path, "threat_source"),
      Counter(malicious_skill=54, external_content=2, benign_flaw=13, skill_theft=4, multiple=24))
check("security: defense stage", codes(path, "defense_stage"),
      Counter(before_use=50, at_runtime=12, both=20, none=15))
check("security: evidence", codes(path, "evidence"), Counter(agent_run=57, artifact_only=35, conceptual=5))
check("security: legitimate task", codes(path, "task_completion"),
      Counter(reported=20, not_reported=37, no_agent_run=40))
check("security: privacy", codes(path, "privacy"), Counter(main=8, measured=53, not_measured=36))
check("security: change after inspection", codes(path, "post_audit_change"), Counter(tested=13, not_tested=84))
check("security: several Skills", codes(path, "composition"), Counter(tested=10, not_tested=87))
print("all checks passed" if not failed else f"{failed} checks failed")
