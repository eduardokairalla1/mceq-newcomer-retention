"""Write results/paper_numbers.md: each number of the paper next to the results.json value it comes from (run after the notebook)."""
import json, sys
r = json.load(open('results/results.json'))
ex = r['exploratory']; ps = r['post_hoc_sensitivity']; c = r['construct']; d = r['descriptive']['primary']
holm = {t['test']: t for t in r['exploratory_holm']['tests']}
def f(x, k=1): return f'{x:,.{k}f}'.replace('-', '−')
rows = [  # (paper text, value formatted from results, key, notebook section)
 ('1,936 pairs (primary)', f(r['primary']['d_summary']['n'],0), 'primary.d_summary.n', '8'),
 ('2,001 pairs (all)', f(r['sensitivity']['d_summary']['n'],0), 'sensitivity.d_summary.n', '11'),
 ('330 projects', f(r['dependence']['primary']['repos'],0), 'dependence.primary.repos', '4'),
 ('1,502 event people', f(r['dependence']['primary']['event_people'],0), 'dependence.primary.event_people', '4'),
 ('268 people in 2+ pairs', f(r['dependence']['primary']['event_people_in_2plus_pairs'],0), 'dependence.primary.event_people_in_2plus_pairs', '4'),
 ('up to 45 pairs per project', f(r['dependence']['primary']['max_pairs_per_repo'],0), 'dependence.primary.max_pairs_per_repo', '4'),
 ('149 pairs outside the rule', f(c['data_quality']['primary_pairs_outside_commit_rule'],0), 'construct.data_quality.primary_pairs_outside_commit_rule', '5'),
 ('125 of them from LFX', f(c['data_quality']['outside_commit_rule_by_event']['lfx'],0), 'construct.data_quality.outside_commit_rule_by_event.lfx', '5'),
 ('2 pairs with possible self-matching', f(c['data_quality']['possible_residual_self_matches'],0), 'construct.data_quality.possible_residual_self_matches', '5'),
 ('last month 02/2026', r['parameters']['collection_end'], 'parameters.collection_end', '2'),
 ('Tab.1 event mean 21.1', f(d['event']['mean']), 'descriptive.primary.event.mean', '6'),
 ('Tab.1 organic mean 21.2', f(d['organic']['mean']), 'descriptive.primary.organic.mean', '6'),
 ('Tab.1 mean D −0.1 (text: −0.06)', f(d['D']['mean'],2), 'descriptive.primary.D.mean', '6'),
 ('Tab.1 medians 8 / 6 / 0', f"{f(d['event']['median'],0)} / {f(d['organic']['median'],0)} / {f(d['D']['median'],0)}", 'descriptive.primary.*.median', '6'),
 ('Tab.1 SD 30.1 / 31.9 / 37.4', f"{f(d['event']['sd'])} / {f(d['organic']['sd'])} / {f(d['D']['sd'])}", 'descriptive.primary.*.sd', '6'),
 ('Tab.1 Q1–Q3 1–28 / 1–27 / −11–12', f"{f(d['event']['q1'],0)}–{f(d['event']['q3'],0)} / {f(d['organic']['q1'],0)}–{f(d['organic']['q3'],0)} / {f(d['D']['q1'],0)}–{f(d['D']['q3'],0)}", 'descriptive.primary.*.q1/q3', '6'),
 ('Tab.1 IQR 27 / 26 / 23', f"{f(d['event']['iqr'],0)} / {f(d['organic']['iqr'],0)} / {f(d['D']['iqr'],0)}", 'descriptive.primary.*.iqr', '6'),
 ('Tab.1 min–max 1–188 / 1–272 / −214–166', f"{f(d['event']['min'],0)}–{f(d['event']['max'],0)} / {f(d['organic']['min'],0)}–{f(d['organic']['max'],0)} / {f(d['D']['min'],0)}–{f(d['D']['max'],0)}", 'descriptive.primary.*.min/max', '6'),
 ('Tab.1 duration 1: 547 (28.3%) / 511 (26.4%)', f"{c['event']['duration_1_count']} ({f(100*c['event']['duration_1_share'])}%) / {c['organic']['duration_1_count']} ({f(100*c['organic']['duration_1_share'])}%)", 'construct.*.duration_1_*', '5'),
 ('D>0 884 (45.7%), D<0 824 (42.6%), D=0 228 (11.8%)', f"{d['D_signs']['D > 0']} ({f(d['D_signs']['D > 0 %'])}%), {d['D_signs']['D < 0']} ({f(d['D_signs']['D < 0 %'])}%), {d['D_signs']['D = 0']} ({f(d['D_signs']['D = 0 %'])}%)", 'descriptive.primary.D_signs', '6'),
 ('188 ties with both at 1 month', f(c['data_quality']['both_duration_1_among_D_0'],0), 'construct.data_quality.both_duration_1_among_D_0', '5'),
 ('2–6 months: 18.1% vs 23.8%', f"{f(100*r['duration_shape']['event']['share_2_to_6'])} vs {f(100*r['duration_shape']['organic']['share_2_to_6'])}", 'duration_shape.*.share_2_to_6', '13'),
 ('skewness −0.16; median |D| 14 and 15', f"{f(r['primary']['symmetry']['skewness'],2)}; {f(r['primary']['symmetry']['median_|D|_when_D>0'],0)} e {f(r['primary']['symmetry']['median_|D|_when_D<0'],0)}", 'primary.symmetry', '7'),
 ('Shapiro W = 0.897; p < 0.001', f"{f(r['primary']['normality']['W'],3)}; {r['primary']['normality']['p']:.1e}", 'primary.normality', '7'),
 ('T = 709,646; 1,708 non-zero; p = 0.324', f"{f(r['primary']['main_test']['statistic'],0)}; {f(r['primary']['main_test']['n_nonzero'],0)}; {f(r['primary']['main_test']['p'],3)}", 'primary.main_test', '8'),
 ('r = 0.03 [−0.03; 0.08]', f"{f(r['primary']['effect_size']['value'],3)} [{f(r['primary']['effect_size']['ci_95_low'],3)}; {f(r['primary']['effect_size']['ci_95_high'],3)}]", 'primary.effect_size', '9'),
 ('all: p = 0.480; r = 0.02 [−0.03; 0.07]', f"{f(r['sensitivity']['main_test']['p'],3)}; {f(r['sensitivity']['effect_size']['value'],3)} [{f(r['sensitivity']['effect_size']['ci_95_low'],3)}; {f(r['sensitivity']['effect_size']['ci_95_high'],3)}]", 'sensitivity', '11'),
 ('mean −0.06; t CI [−1.73; 1.60]; p = 0.94', f"{f(ps['S1_mean']['mean_D'],2)}; [{f(ps['S1_mean']['mean_ci_95_low'],2)}; {f(ps['S1_mean']['mean_ci_95_high'],2)}]; {f(ps['S1_mean']['p'],2)}", 'post_hoc_sensitivity.S1_mean', '12'),
 ('bootstrap CI of the mean [−1.77; 1.62]', f"[{f(ps['S1_mean']['bootstrap_mean_ci_95'][0],2)}; {f(ps['S1_mean']['bootstrap_mean_ci_95'][1],2)}]", 'post_hoc_sensitivity.S1_mean.bootstrap_mean_ci_95', '12'),
 ('Pratt p = 0.27; sign test p = 0.15', f"{f(ps['S2_pratt']['p'],2)}; {f(ps['S3_sign_test']['p'],2)}", 'post_hoc_sensitivity.S2/S3', '12'),
 ('1,787 pairs within the rule; p = 0.92; r = −0.003', f"{f(ps['S5_within_commit_rule']['n'],0)}; {f(ps['S5_within_commit_rule']['p'],2)}; {f(ps['S5_within_commit_rule']['r'],3)}", 'post_hoc_sensitivity.S5_within_commit_rule', '12'),
 ('CI of r by project [−0.04; 0.10]; by person [−0.03; 0.08]', f"[{f(ps['S4_cluster_bootstrap']['by_repo_ci_95'][0],2)}; {f(ps['S4_cluster_bootstrap']['by_repo_ci_95'][1],2)}]; [{f(ps['S4_cluster_bootstrap']['by_event_person_ci_95'][0],2)}; {f(ps['S4_cluster_bootstrap']['by_event_person_ci_95'][1],2)}]", 'post_hoc_sensitivity.S4_cluster_bootstrap', '12'),
 ('mentorship 884: r = 0.12 [0.03; 0.20]; Holm 0.038', f"{ex['E1_mentorship']['n']}: {f(ex['E1_mentorship']['r'],2)} [{f(ex['E1_mentorship']['r_ci_95_low'],2)}; {f(ex['E1_mentorship']['r_ci_95_high'],2)}]; {f(holm['E1 mentorship: Wilcoxon']['p_holm'],3)}", 'exploratory.E1_mentorship; exploratory_holm', '14, 16'),
 ('no mentorship 1,052: r = −0.01 [−0.09; 0.06]', f"{ex['E1_no_mentorship']['n']}: {f(ex['E1_no_mentorship']['r'],2)} [{f(ex['E1_no_mentorship']['r_ci_95_low'],2)}; {f(ex['E1_no_mentorship']['r_ci_95_high'],2)}]", 'exploratory.E1_no_mentorship', '14'),
 ('diff. r = 0.13; permutation p = 0.020; Holm 0.10', f"{f(ex['E2_mentorship_difference']['difference_in_r'],2)}; {f(ex['E2_mentorship_difference']['p'],3)}; {f(holm['E2 difference in r between mentorship groups (permutation)']['p_holm'],2)}", 'exploratory.E2_mentorship_difference', '14, 16'),
 ('Kruskal–Wallis H = 49.9; Holm p < 0.001', f"{f(ex['E3_kruskal_wallis']['H'])}; {holm['E3 Kruskal–Wallis between programs']['p_holm']:.1e}", 'exploratory.E3_kruskal_wallis', '14, 16'),
 ('r: LFX 0.48; Hacktoberfest 0.17; GSoC 0.03; 24 PR −0.18', '; '.join(f"{k} {f(ex['E3_'+k]['r'],2)}" for k in ['lfx','hacktoberfest','gsoc','24pr']), 'exploratory.E3_*', '14'),
 ('24 PR: duration 1 in 41.1% (event) and 25.9% (organic); event Q3 37', '; '.join(f"{w['group']} {f(w['% duration 1'])}% Q3 {f(w['Q3'],0)}" for w in r['within_program'] if w['program']=='24 Pull Requests'), 'within_program', '17'),
 ('59 projects; median D −23 to 63.5; 32/20/7', f"{r['projects']['repos_with_10plus_pairs']}; {f(r['projects']['min_repo_median_D'],0)} a {f(r['projects']['max_repo_median_D'])}; {r['projects']['repos_median_above_0']}/{r['projects']['repos_median_below_0']}/{r['projects']['repos_median_0']}", 'projects', '17'),
 ('ICC 3%; mean −0.06 (pair) and −1.97 (project)', f"{f(100*r['projects']['icc1_D_by_repo'],1)}%; {f(r['projects']['mean_D_pair_weighted'],2)} e {f(r['projects']['mean_D_repo_weighted'],2)}", 'projects', '17'),
 ('1,505 pairs with dates; Q1–Q3 −28 to 26; ρ = −0.37', f"{f(c['entry_gap']['pairs_with_both_dates'],0)}; {f(c['entry_gap']['q1'],0)} a {f(c['entry_gap']['q3'],0)}; {f(c['entry_gap']['spearman_rho_with_D'],2)}", 'construct.entry_gap', '5'),
 ('13.7% active in the last 5 months (each group)', f"{f(100*c['event']['active_in_last_5_months_share'])}% / {f(100*c['organic']['active_in_last_5_months_share'])}%", 'construct.*.active_in_last_5_months_share', '5'),
 ('80% / 76% with an inactive month', f"{f(100*c['event']['with_inactive_month_share'],0)}% / {f(100*c['organic']['with_inactive_month_share'],0)}%", 'construct.*.with_inactive_month_share', '5'),
 ('H12: 1,361 pairs; r = 0.11 [0.03; 0.18]; Holm 0.046; untruncated r = 0.04', f"{f(ex['E4_horizon_12']['n'],0)}; {f(ex['E4_horizon_12']['r'],2)} [{f(ex['E4_horizon_12']['r_ci_95_low'],2)}; {f(ex['E4_horizon_12']['r_ci_95_high'],2)}]; {f(holm['E4 horizon 12 months: Wilcoxon']['p_holm'],3)}; {f(ex['E4_horizon_12']['uncapped_r_same_pairs'],2)}", 'exploratory.E4_horizon_12', '15, 16'),
 ('H24 r = 0.07; H36 r = 0.03 (CI contains 0)', f"{f(ex['E4_horizon_24']['r'],2)} [{f(ex['E4_horizon_24']['r_ci_95_low'],2)}; {f(ex['E4_horizon_24']['r_ci_95_high'],2)}]; {f(ex['E4_horizon_36']['r'],2)} [{f(ex['E4_horizon_36']['r_ci_95_low'],2)}; {f(ex['E4_horizon_36']['r_ci_95_high'],2)}]", 'exploratory.E4_horizon_24/36', '15'),
 ('Ouf & Guizani: 1,288 event; KM medians 8.2 and 4.8', f"{f(r['original_retention']['event']['n'],0)}; {f(r['original_retention']['event']['km_median_months'],2)} e {f(r['original_retention']['organic']['km_median_months'],2)}", 'original_retention', '5.1'),
 ('11 tests in the exploratory family', str(r['exploratory_holm']['n_tests']), 'exploratory_holm.n_tests', '16'),
 ('3-month classes (FD ≈ 3.7); 228 zeros', f"{r['histogram']['bin_width_months']} (FD {f(r['histogram']['fd_width_months'],2)}); {r['histogram']['zero_count']}", 'histogram', '10'),
]
out = ['# Numbers in the paper and where they come from', '',
       'Generated from `results/results.json`. The "Computed value" column is the value in the file, formatted with more decimals than the paper to allow checking the rounding. Section = section of the notebook `notebooks/analysis.ipynb`.', '',
       '| In the paper | Computed value | Key in results.json | Section |', '|---|---|---|---|']
for a, b, k, s in rows:
    out.append(f'| {a} | {b} | `{k}` | {s} |')
open('results/paper_numbers.md', 'w').write('\n'.join(out) + '\n')
for a, b, k, s in rows: print(f'{a:70s} | {b}')
