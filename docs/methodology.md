# DataPilot analytical methodology

DataPilot will guide users through a documented research lifecycle informed by CRISP-DM, data management practices and reproducible research principles.

## Planned workflow
1. Research understanding: define the purpose, questions, population, scope and intended use.
2. Data acquisition: record source, owner, extraction time, permissions and coverage.
3. Data understanding: inspect schema, types, distributions, relationships and limitations.
4. Data quality assessment: assess dimensions such as completeness, uniqueness, validity, consistency, timeliness and integrity using explicit rules.
5. Data preparation: propose cleaning and transformation actions; require user review for consequential changes; retain lineage.
6. Analysis: select methods appropriate to the research question, sampling design, variable types and assumptions.
7. Validation: independently recalculate where possible, test assumptions, inspect sensitivity and record reproducibility details.
8. Communication: present findings, uncertainty, limitations and traceable evidence.

## Important distinction: quality versus truth
A data quality score is a summary of conformance to selected rules and weights. It does not prove that source values are factually accurate. Accuracy requires a trusted reference, ground truth, audit evidence or another defensible verification method.

Likewise, reproducible code does not guarantee valid research design or causal interpretation. DataPilot must communicate these limits rather than presenting a single score as a guarantee.

## Score design policy
Future scores must:
- disclose dimensions, rules, denominators and weights;
- distinguish not-applicable and not-tested checks from passed checks;
- avoid silently treating missing evidence as a pass;
- allow users to inspect failed records and rule definitions;
- preserve the raw source and log transformations.
