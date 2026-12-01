# Analysis Protocol

**Registered:** 2026-11-18, before any confirmatory analysis was run.
**Study:** Retention of event-based vs. organic newcomers in open source projects (MCEQ 12576, PUC-Campinas).
**Design:** Observational, matched-pair. Unit of analysis = pair (event-based newcomer, matched organic newcomer from the same project). Expected n = 2001 pairs across 330 repositories.

Any deviation from this protocol must be documented in a dated entry in the "Amendments" section at the end of this file.

## 1. Variables

- **Independent variable (grouping):** entry mechanism — event-based (GSoC, LFX Mentorship, Hacktoberfest, 24 Pull Requests) vs. organic.
- **Dependent variable:** activity duration = months between a newcomer's first and last contribution to the project (`raw_dims[4]` in `activity_profiles.json`; integer, 1–272).
- **Paired difference:** D = duration(event) − duration(matched organic).

## 2. Hypotheses

- **H0:** μ_D = 0
- **H1:** μ_D ≠ 0 (two-sided)
- **Significance level:** α = 0.05

## 3. Main test

1. Test normality of D with the Shapiro–Wilk test (α = 0.05).
2. If normality is **not** rejected: **paired t-test** on D.
3. If normality **is** rejected: **Wilcoxon signed-rank test** on D.

## 4. Effect size

- Paired t-test → **Cohen's d_z** (mean of D / SD of D).
- Wilcoxon signed-rank → **matched-pairs rank-biserial correlation**.
- **95% confidence interval** for the effect size by **bootstrap** (resampling pairs), **10,000 resamples**, fixed seed `numpy.random.default_rng(2026)`.

## 5. Exploratory analysis

*Labelled as exploratory; not part of the confirmatory test.*

The same analysis (Section 3–4) run separately for:

- events **with mentorship**: gsoc, lfx;
- events **without mentorship**: hacktoberfest, 24pr.

## 6. Changes from the original Hypothesis Sheet

The original Hypothesis Sheet studied *API documentation format × onboarding time*. The independent and dependent variables were changed because no public dataset with onboarding time in companies exists. The underlying problem — **onboarding of newcomers** — was kept.

## 7. Initial threats to validity

- **Conclusion validity:** with a large n, even negligible differences may be statistically significant; interpretation will focus on the effect size and its CI.
- **Conclusion validity (independence):** the unit is a contributor *in a project*, so the same person can appear in several pairs (2001 event entries come from 1548 distinct people). Pairs are therefore not fully independent, which the paired tests assume.
- **Internal validity:** self-selection — newcomers choose whether to join through an event, so groups may differ in unobserved ways (motivation, experience) beyond the entry mechanism.
- **Construct validity:** activity duration does not distinguish continuous from sparse activity (two contributions years apart count the same as steady activity); it also depends on the data collection date (right-censoring for recent newcomers).
- **External validity:** only GitHub projects that participate in these events are included; results may not generalize to other projects or platforms.

## Amendments

### Amendment 1 — 2026-11-18, before any confirmatory analysis was run

**Finding.** While checking the data, we found 65 pairs in which the organic member is the same GitHub account as the event member (same `username` in `activity_profiles.json`, compared case-insensitively). In 54 of them, the organic member's commit email in `organic_contributors.csv` is the event member's GitHub no-reply address, which confirms it. These pairs compare a contributor with themselves (47 of the 65 have D = 0) and are not valid event-vs-organic comparisons. The most likely cause is that the original study identified event contributors by GitHub username and organic contributors by commit email, without merging the two identities.

Pairs by event type: hacktoberfest 31, gsoc 13, lfx 12, 24pr 9.

**Changes.**

1. **Primary analysis:** run on the pairs that are not self-matched (n = 1936). Sections 2–4 apply unchanged.
2. **Sensitivity analysis:** the same procedure (Sections 3–4: normality check, test choice, effect size, bootstrap CI) run on all 2001 pairs, to show whether the exclusion changes the conclusion.
3. **Exploratory analysis (Section 5):** run on the primary set.

Self-matched pairs are flagged in `data/processed/pairs.csv` (column `self_matched`) by `src/prepare_data.py`; no raw data is changed.

### Amendment 2 — 2026-11-30, **after** the confirmatory results were known (post hoc)

This amendment was written during a review of the study, after the confirmatory analysis (Sections 2–4 and Amendment 1) had been run and its results reported. **Nothing here changes the confirmatory test, its decision or the primary analysis set.** Every analysis listed below was defined after seeing the data. All of them are labelled as post hoc (sensitivity or exploratory) in the notebook and in the paper.

**Clarifications (no change to the analysis).**

1. *What the dependent variable is.* Checked against the package's monthly series (`contribution_index_timeseries.json`): `raw_dims[4]` = (last month with a contribution − first month with a contribution) + 1, counted in calendar months. It is a whole number; no rounding is involved. A value of 1 means all observed activity fell in a single calendar month, which includes one-off contributions. Months without activity inside the interval are not discounted. Section 1 said "months between the first and last contribution"; this entry replaces that wording.
2. *What the Wilcoxon test evaluates.* Section 2 states the hypotheses about the mean of D. The Wilcoxon signed-rank test that Section 3 selects when normality is rejected tests, under H0, that D is symmetric around zero (pseudomedian = 0). It does not test the mean directly. The confirmatory test stays as registered; sensitivity analysis S1 below reports the test of the mean.
3. *Holm correction.* A Holm correction across the two mentorship groups was reported in the first draft of the paper, although it was not in Section 5 and was not computed by the repository code. It is replaced by the Holm correction across the whole post hoc family (item 4 below), now computed in the notebook.

**Post hoc sensitivity analyses of the confirmatory decision** (no multiplicity adjustment; they check whether the same decision holds):

- S1. Mean of D: paired t-test, 95% t CI and 95% percentile bootstrap CI of the mean (10,000 resamples of pairs, seed 2026).
- S2. Wilcoxon with `zero_method='pratt'` (keeps the 228 zero differences in the ranking).
- S3. Sign test (median of D; no symmetry assumption).
- S4. Cluster bootstrap CIs for r, resampling whole projects (330) and whole event-side people (1502). Same seed and number of resamples.
- S5. Only pairs within the stated matching rule (organic commits 0.5–1.5× the event member's commits). 149 of the 1936 primary pairs fall outside it, 125 of them from LFX.

**Post hoc exploratory analyses** (one family, Holm correction across its 11 tests):

- E1. Mentorship groups: the two Wilcoxon tests of Section 5 (2 tests).
- E2. Direct comparison of the two mentorship groups: permutation test of the difference in r, shuffling the group label among pairs (10,000 permutations, seed 2026) (1 test). The Mann–Whitney test of D between groups is reported alongside it but is not in the family.
- E3. Programs: Kruskal–Wallis test of D across the four programs, plus a Wilcoxon test within each program (5 tests).
- E4. Common follow-up horizon H = 12, 24 and 36 months. Uses pairs in which both members have a known first month (taken from the monthly series only when its span equals `raw_dims[4]`) and entered at least H months before the last month in the data (2026-02). The compared quantity is D_H = min(duration_event, H) − min(duration_organic, H) (3 tests).

**Descriptive additions** (no tests): full descriptive table (n valid/missing, mean, median, SD, Q1, Q3, IQR, min, max; signs of D); per-program and per-project variation (median and IQR of D in projects with at least 10 pairs; ICC(1) of D by project); construct checks (share of duration 1, months without activity inside the interval, gap between the entry months of the two members and its Spearman correlation with D, share active in the last 5 months of the data).

**Data preparation.** `src/prepare_data.py` now also writes, for each pair, both members' commit counts and whether the pair meets the matching rule, both members' first month and number of active months (when the monthly series agrees with `raw_dims[4]`), anonymous person codes (used only to resample clusters) and a flag for the 2 pairs whose organic email contains the event username (a possible self-match the username comparison misses; reported, not excluded). The original eight columns of `pairs.csv` are unchanged.

**Evidence of dates.** All commits of this repository up to the merge of PR #1 carry timestamps between 2026-11-18 22:48:48 and 22:50:15 -03:00, so the git history alone does not show that the protocol and Amendment 1 preceded the analysis. Other evidence (for example, a submission to the course) has to establish that.
