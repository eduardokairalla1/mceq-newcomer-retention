# Numbers in the paper and where they come from

Generated from `results/results.json`. The "Computed value" column is the value in the file, formatted with more decimals than the paper to allow checking the rounding. Section = section of the notebook `notebooks/analysis.ipynb`.

| In the paper | Computed value | Key in results.json | Section |
|---|---|---|---|
| 1,936 pairs (primary) | 1,936 | `primary.d_summary.n` | 8 |
| 2,001 pairs (all) | 2,001 | `sensitivity.d_summary.n` | 11 |
| 330 projects | 330 | `dependence.primary.repos` | 4 |
| 1,502 event people | 1,502 | `dependence.primary.event_people` | 4 |
| 268 people in 2+ pairs | 268 | `dependence.primary.event_people_in_2plus_pairs` | 4 |
| up to 45 pairs per project | 45 | `dependence.primary.max_pairs_per_repo` | 4 |
| 149 pairs outside the rule | 149 | `construct.data_quality.primary_pairs_outside_commit_rule` | 5 |
| 125 of them from LFX | 125 | `construct.data_quality.outside_commit_rule_by_event.lfx` | 5 |
| 2 pairs with possible self-matching | 2 | `construct.data_quality.possible_residual_self_matches` | 5 |
| last month 02/2026 | 2026-02 | `parameters.collection_end` | 2 |
| Tab.1 event mean 21.1 | 21.1 | `descriptive.primary.event.mean` | 6 |
| Tab.1 organic mean 21.2 | 21.2 | `descriptive.primary.organic.mean` | 6 |
| Tab.1 mean D −0.1 (text: −0.06) | −0.06 | `descriptive.primary.D.mean` | 6 |
| Tab.1 medians 8 / 6 / 0 | 8 / 6 / 0 | `descriptive.primary.*.median` | 6 |
| Tab.1 SD 30.1 / 31.9 / 37.4 | 30.1 / 31.9 / 37.4 | `descriptive.primary.*.sd` | 6 |
| Tab.1 Q1–Q3 1–28 / 1–27 / −11–12 | 1–28 / 1–27 / −11–12 | `descriptive.primary.*.q1/q3` | 6 |
| Tab.1 IQR 27 / 26 / 23 | 27 / 26 / 23 | `descriptive.primary.*.iqr` | 6 |
| Tab.1 min–max 1–188 / 1–272 / −214–166 | 1–188 / 1–272 / −214–166 | `descriptive.primary.*.min/max` | 6 |
| Tab.1 duration 1: 547 (28.3%) / 511 (26.4%) | 547 (28.3%) / 511 (26.4%) | `construct.*.duration_1_*` | 5 |
| D>0 884 (45.7%), D<0 824 (42.6%), D=0 228 (11.8%) | 884 (45.7%), 824 (42.6%), 228 (11.8%) | `descriptive.primary.D_signs` | 6 |
| 188 ties with both at 1 month | 188 | `construct.data_quality.both_duration_1_among_D_0` | 5 |
| 2–6 months: 18.1% vs 23.8% | 18.1 vs 23.8 | `duration_shape.*.share_2_to_6` | 13 |
| skewness −0.16; median |D| 14 and 15 | −0.16; 14 e 15 | `primary.symmetry` | 7 |
| Shapiro W = 0.897; p < 0.001 | 0.897; 3.5e-34 | `primary.normality` | 7 |
| T = 709,646; 1,708 non-zero; p = 0.324 | 709,646; 1,708; 0.324 | `primary.main_test` | 8 |
| r = 0.03 [−0.03; 0.08] | 0.028 [−0.028; 0.083] | `primary.effect_size` | 9 |
| all: p = 0.480; r = 0.02 [−0.03; 0.07] | 0.480; 0.020 [−0.035; 0.073] | `sensitivity` | 11 |
| mean −0.06; t CI [−1.73; 1.60]; p = 0.94 | −0.06; [−1.73; 1.60]; 0.94 | `post_hoc_sensitivity.S1_mean` | 12 |
| bootstrap CI of the mean [−1.77; 1.62] | [−1.77; 1.62] | `post_hoc_sensitivity.S1_mean.bootstrap_mean_ci_95` | 12 |
| Pratt p = 0.27; sign test p = 0.15 | 0.27; 0.15 | `post_hoc_sensitivity.S2/S3` | 12 |
| 1,787 pairs within the rule; p = 0.92; r = −0.003 | 1,787; 0.92; −0.003 | `post_hoc_sensitivity.S5_within_commit_rule` | 12 |
| CI of r by project [−0.04; 0.10]; by person [−0.03; 0.08] | [−0.04; 0.10]; [−0.03; 0.08] | `post_hoc_sensitivity.S4_cluster_bootstrap` | 12 |
| mentorship 884: r = 0.12 [0.03; 0.20]; Holm 0.038 | 884: 0.12 [0.03; 0.20]; 0.038 | `exploratory.E1_mentorship; exploratory_holm` | 14, 16 |
| no mentorship 1,052: r = −0.01 [−0.09; 0.06] | 1052: −0.01 [−0.09; 0.06] | `exploratory.E1_no_mentorship` | 14 |
| diff. r = 0.13; permutation p = 0.020; Holm 0.10 | 0.13; 0.020; 0.10 | `exploratory.E2_mentorship_difference` | 14, 16 |
| Kruskal–Wallis H = 49.9; Holm p < 0.001 | 49.9; 9.1e-10 | `exploratory.E3_kruskal_wallis` | 14, 16 |
| r: LFX 0.48; Hacktoberfest 0.17; GSoC 0.03; 24 PR −0.18 | lfx 0.48; hacktoberfest 0.17; gsoc 0.03; 24pr −0.18 | `exploratory.E3_*` | 14 |
| 24 PR: duration 1 in 41.1% (event) and 25.9% (organic); event Q3 37 | Event 41.1% Q3 37; Organic 25.9% Q3 45 | `within_program` | 17 |
| 59 projects; median D −23 to 63.5; 32/20/7 | 59; −23 a 63.5; 32/20/7 | `projects` | 17 |
| ICC 3%; mean −0.06 (pair) and −1.97 (project) | 3.2%; −0.06 e −1.97 | `projects` | 17 |
| 1,505 pairs with dates; Q1–Q3 −28 to 26; ρ = −0.37 | 1,505; −28 a 26; −0.37 | `construct.entry_gap` | 5 |
| 13.7% active in the last 5 months (each group) | 13.7% / 13.7% | `construct.*.active_in_last_5_months_share` | 5 |
| 80% / 76% with an inactive month | 80% / 76% | `construct.*.with_inactive_month_share` | 5 |
| H12: 1,361 pairs; r = 0.11 [0.03; 0.18]; Holm 0.046; untruncated r = 0.04 | 1,361; 0.11 [0.03; 0.18]; 0.046; 0.04 | `exploratory.E4_horizon_12` | 15, 16 |
| H24 r = 0.07; H36 r = 0.03 (CI contains 0) | 0.07 [−0.01; 0.15]; 0.03 [−0.05; 0.12] | `exploratory.E4_horizon_24/36` | 15 |
| Ouf & Guizani: 1,288 event; KM medians 8.2 and 4.8 | 1,288; 8.18 e 4.76 | `original_retention` | 5.1 |
| 11 tests in the exploratory family | 11 | `exploratory_holm.n_tests` | 16 |
| 3-month classes (FD ≈ 3.7); 228 zeros | 3 (FD 3.69); 228 | `histogram` | 10 |
