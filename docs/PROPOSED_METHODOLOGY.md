# Proposed Research Methodology

**Project:** Fake Profile Detection on Social Media Platforms Using Machine Learning and Explainable AI
**Status:** Proposal for student approval. No preprocessing, training, backend, or frontend work has started.
**Date:** 2026-12-18

This methodology follows the reviewed survey (`docs/LITERATURE_SURVEY_ANALYSIS.md`), the gap analysis (`docs/RESEARCH_GAP_ANALYSIS.md`), and the verified dataset facts (D-003, D-007). Decisions that need approval are listed in Section 10 and in `DECISIONS.md` (D-002, D-004, D-005, D-006, D-008 to D-011).

---

## 1. Research aim and questions

**Aim:** Classify a social-media profile as fake or genuine from its profile fields, and explain each prediction, using a verified real-world labeled dataset.

**Research questions:**

- **RQ1:** How well do classical machine-learning classifiers separate the labeled bot accounts from human accounts using profile and account features of `cresci-stock-2018`?
- **RQ2:** Which feature groups (counts, derived rates and age, profile completeness, language) add measurable value?
- **RQ3:** Does performance hold under a time-based split (train on older accounts, test on newer accounts)?
- **RQ4:** What global and per-profile explanations does SHAP give, and do they agree with permutation importance and the model's own additivity property?
- **RQ5:** Does handling class imbalance change the results, especially recall and PR-AUC for the bot class?

No novelty claim is made beyond what the experiments show.

---

## 2. Exact meaning of "fake" and "genuine" in this project

This definition depends on approval of **D-002** and **D-008**.

| Term in this project | Dataset meaning | What it does NOT mean |
|---|---|---|
| **Fake** | Account labelled `bot` by the Bot Repository file and by `users.csv` (`bot` = 1) | Not proof of a stolen identity, not proof of a human-operated impersonator, not all kinds of harmful accounts |
| **Genuine** | Account labelled `human` in the same two files (`bot` = 0) | Not proof of good behavior or zero spam |

**Label origin (verified, D-007):** the dataset authors labelled accounts from **signs of coordination** in stockrelated (cashtag) tweets from May-September 2017, not from manual annotation. Both label sources agree on all 25,987 shared accounts and disagree on 0.

**Wording for the report:** "fake = an account the dataset labels as a bot (automated or coordinated inauthentic activity), based on profile and account features". This is the D-002 wording; it needs approval.

**Consequence:** "fake" in this project is a dataset-defined class. The report must state this limit in every results section.

---

## 3. Dataset

| Item | Value (verified from raw files) |
|---|---|
| Dataset | `cresci-stock-2018` |
| Primary rows | 25,987 |
| Human (0) | 7,479 (28.78%) |
| Bot (1) | 18,508 (71.22%) |
| Label rule | Rows in `users.csv` with `bot` in {0,1} whose ID is in the TSV with the same label (D-007) |
| Fields | 16: `id, name, screen_name, statuses_count, followers_count, friends_count, favourites_count, listed_count, url, lang, time_zone, location, verified, description, created_at, bot` |
| Excluded row | `875859715225505792` (labelled in `users.csv` only) |
| License | Profile data: CC BY 4.0 (Zenodo 2686862). Labels: Bot Repository, academic research only |

The raw files stay read-only in `data/raw/cresci-stock-2018/` and are never written to. All scripts will read from there and write only to `data/processed/`, `data/interim/`, or `artifacts/`.

---

## 4. Candidate input features

The backend contract (D-005) will use the same feature schema as training. `id`, `name`, `screen_name`, and `bot` are **not** model features. No tweet text is used.

### 4.1 Group A - Account counts

`statuses_count`, `followers_count`, `friends_count`, `favourites_count`, `listed_count`

- All five have zero empty values and strong right skew (max up to 13,278,631 for followers; p99 much lower).
- Transform: `log1p(value)` for the model. Keep raw values for display.
- Zero indicators: `followers_count == 0` (3,352 rows), `friends_count == 0` (723), `listed_count == 0` (15,880), `favourites_count == 0` (121). These are simple and interpretable; test them in the ablation.

### 4.2 Group B - Derived rates and account age

- `account_age_days` = reference date minus `created_at`. The reference date must be fixed and documented. Candidate: 2017-09-30 (end of the stated May-September 2017 collection window). This is an assumption to confirm in EDA, not a verified fact.
- `statuses_per_day` = `statuses_count / max(account_age_days, 1)`
- `followers_per_day`, `friends_per_day` (same form)
- `followers_to_friends_ratio` = `(followers_count + 1) / (friends_count + 1)`; use `log1p` of it
- `listed_to_followers_ratio` = `(listed_count + 1) / (followers_count + 1)`
- `favourites_to_statuses_ratio` = `(favourites_count + 1) / (statuses_count + 1)`
- `created_year` and `created_month` (from `created_at`); creation year is strongly related to the 2017 cluster (10,607 of 25,987)
- All ratios use `+1` to avoid division by zero; all are computed row by row (no label use).

### 4.3 Group C - Profile completeness

- `has_url`, `has_description`, `has_location`, `has_time_zone`, `has_verified` (1/0)
- `has_name` (1/0; 78 rows have empty `name`)
- `description_length`, `name_length`, `screen_name_length` (character counts)

### 4.4 Group D - Categories and light text signals

- `lang`: 42 values, top value `en` = 22,914 (88.2%). Plan: group rare languages into `other` using a threshold fitted on the training split only, then one-hot. This is a decision for EDA; no test-set label or test-set frequency is used.
- `time_zone`: 142 non-empty values, 71.96% empty. Plan: use presence flag first; test a grouped version (for example top values + `other` + `missing`) in the ablation. Do not use the empty string as a category by accident.
- `verified`: only 77 rows are 1 (0.30%). Plan: keep as a flag, test with and without; do not build explanations around it.
- `url`, `location`, `description` content: not used as text models. Only presence and length. Simple content flags (for example "contains a link" in `description`) are optional and must be tested in the ablation.

### 4.5 Group E - Text identity fields (excluded from the model)

`name`, `screen_name`, `id`: not model inputs. They may be shown in the UI for identification only.

### 4.6 Leakage and fairness rules

- `bot` is the label and is never a feature.
- The 571,000+ unlabelled rows are never used for training.
- No target encoding, no feature built from the label, and no statistics computed on validation or test.
- Preprocessing (imputation, rare-category grouping, scalers, one-hot vocabulary) is fitted on the training split only.
- Missing values in numeric counts: none exist, so no numeric imputation is needed for this dataset. For the app's form and CSV, the same fields may be empty; the API must handle missing values the same way the training pipeline did (explicit flags + documented defaults). The exact default policy will be defined with the preprocessing code.
- No `screen_name`/`name` text matching, to avoid memorising account identities.

---

## 5. Data split and evaluation protocol

- **Split:** stratified 70% train / 15% validation / 15% test, fixed random seed (proposed 42). Strata = the label. Exact row counts will come from the split script, not from this document.
- **Validation set:** used for hyperparameter tuning and model selection.
- **Test set:** used once, at the end, for the final comparison table. Threshold 0.5 by default; a threshold tuned on validation may be reported as a second variant.
- **Positive class:** bot (fake). Report per-class and macro/weighted values where useful, and always state which class is positive.
- **Metrics (D-006):** accuracy, precision, recall, F1, ROC-AUC, PR-AUC, confusion matrix. Add balanced accuracy and the minority-class (human) recall.
- **Preprocessing fit:** on training rows only.
- **Resampling (SMOTE or class weights):** applied to training rows only; validation and test stay untouched. Tested as an ablation, not assumed to help.
- **Metrics file:** written by a script to `artifacts/metrics/` (not hand-edited). UI reads that file.
- **Reporting separation:** dataset statistics, test-set metrics, and live app predictions are kept in separate sections. No invented numbers.

---

## 6. Recommended machine-learning models

All models are trained on the same split and feature schema. The goal is comparison, not a race for the highest number.

| Role | Model | Reason |
|---|---|---|
| Baseline | Logistic Regression | Simple, linear, interpretable coefficients; shows what a linear model can do |
| Interpretable baseline | Decision Tree | Easy to explain; check overfitting |
| Bagged trees | Random Forest | Strong tabular baseline; used in several reviewed papers (2, 6, 18) |
| Boosted trees | XGBoost | Strong tabular learner; used in reviewed papers (6, 18) |
| Optional comparison | SVM (RBF) | Mentioned in reviewed papers (2, 4); needs scaled features and is slower on 25k rows |
| Optional comparison | MLP | Mentioned in reviewed papers (2); a simple neural baseline |

**Recommended primary model:** XGBoost, with Random Forest as the second tree model and Logistic Regression as the baseline. Choose the final model on validation F1/PR-AUC for the bot class, not on test results. If XGBoost does not beat Random Forest by a meaningful margin, prefer the simpler model. Multi-layer models and graph models from the literature are not planned: the data has no graph and the project needs explainability and reproducibility.

**Tuning:** a small, documented grid per model using validation set or stratified cross-validation on the training split only. Record the grid and chosen values in the experiment log. Do not tune on test.

**Imbalance handling (ablation):** (a) no handling, (b) class weights / `scale_pos_weight`, (c) SMOTE on training rows only. Compare with the full metric set.

---

## 7. Recommended Explainable AI techniques

**Primary method: SHAP.**

- **Tree models (Random Forest, XGBoost, Decision Tree):** `shap.TreeExplainer`.
- **Logistic Regression:** `shap.LinearExplainer`.
- **Global explanations:** mean absolute SHAP value per feature (bar plot) and SHAP beeswarm/summary plot.
- **Local explanations:** waterfall plot for one profile, with the base value, each feature's contribution, and the final model output. This is what the single-profile module shows.
- **Checks:** SHAP additivity (base value + sum of contributions equals the model output within tolerance); agreement between SHAP ranking and permutation importance; stable global ranking across a few random test subsets.
- **Cost:** record SHAP computation time for the global run and for one local explanation.

**Secondary / optional:**

- Permutation importance on the validation or test set as a model-agnostic check.
- LIME (optional, only if time permits; not needed for the deliverable).

**Not planned:** gradient-based explanation of deep nets, since no deep model is planned.

**Caveat for the report:** SHAP explains the model's use of features, not the "true reason" an account is fake. Correlated features share credit. This is stated in the app and report.

---

## 8. Planned experiments

| ID | Experiment | What it tests | Data / split |
|---|---|---|---|
| E1 | Model comparison with default settings | RQ1 | Train / validation; test once at the end |
| E2 | Hyperparameter tuning | RQ1 | Training split + validation (or CV on train) |
| E3 | Feature-group ablation (A; A+B; A+B+C; A+B+C+D; all) | RQ2 | Same split |
| E4 | Imbalance handling: none vs class weights vs SMOTE (train only) | RQ5 | Same split |
| E5 | SHAP global + local, additivity check, SHAP vs permutation importance | RQ4 | Test set sample / full test set |
| E6 | Error analysis: inspect false positives and false negatives | Model behavior, label noise | Test set |
| E7 | Missingness and outlier sensitivity | Robustness of profile-completeness and log features | Validation |
| E8 | Time-based split: train on older accounts, test on newest accounts | RQ3 | A separate split; report drop honestly |
| E9 | Threshold sensitivity (precision/recall trade-off on validation) | Practical use of the app | Validation |

Every experiment saves a JSON/CSV result and the code that made it. No result is written by hand.

---

## 9. Proposed end-to-end pipeline (later phases; not started)

1. `src/data/verify_dataset.py` - already done (raw files only, read-only).
2. **EDA script** - class balance, distributions, class-wise medians, missingness, creation year, correlations; plots in `artifacts/figures/`.
3. **Feature and split script** - build the cleaned table, save train/validation/test to `data/processed/` (not committed), save the feature schema JSON for the shared contract.
4. **Training scripts** - E1-E4, E8; save models and preprocessors in `artifacts/models/` (not committed if binary; or small files only according to `.gitignore`), metrics JSON in `artifacts/metrics/`.
5. **XAI script** - global SHAP values and local examples saved in `artifacts/shap/`.
6. **FastAPI backend** - loads artifacts; endpoints for single prediction, batch CSV, metrics, SHAP data; input validation and tests.
7. **React frontend** - 7 modules: home, single profile, batch CSV, analytics, XAI dashboard, model evaluation, about.
8. **Tests, report material, deployment** - per the roadmap.

---

## 10. Planned research contribution (safe wording)

This project will provide:

1. A **reproducible, leak-free pipeline** on a **verified** 25,987-account real dataset, with the label-source agreement recorded.
2. A **systematic model comparison** (linear, tree, ensemble, boosted) with imbalance-aware metrics (accuracy, precision, recall, F1, ROC-AUC, PR-AUC, confusion matrix) instead of accuracy alone.
3. A **feature-group and temporal-split analysis** showing what profile-only features can and cannot do on this dataset.
4. **Global and per-profile SHAP explanations**, checked against permutation importance and additivity, delivered in a working web app with one shared feature schema.
5. An **honest statement of limits**: coordination-based labels, one platform, one topic (stock cashtags, 2017), snapshot features only, no graph or behavior data.

**We do not claim:** the first use of ML for fake-profile detection; a new algorithm; a new dataset; state-of-the-art accuracy; that XAI is new; or generalization to all fake profiles. The literature survey is a draft and does not support such claims.

---

## 11. Limits and ethics

- Labels are coordination-based, not manually verified identities. Some label noise is likely.
- Results apply to Twitter stock-spam accounts from 2017 with these 16 fields. They do not automatically apply to other platforms, topics, or years.
- The app is a decision-support tool, not proof that an account is fake. It must not be used to accuse real people.
- No personal data is shown beyond the fields the user enters. Raw data is not committed.
- All metrics come from script runs; live app predictions are never mixed into the reported test metrics.

---

## 12. Decisions needing student approval

| ID | Decision | Status |
|---|---|---|
| D-002 | Scope wording: "fake = automated, spam, or fake-follower account, detected from profile and account features" (may need word change to match the coordination-based label) | Proposed |
| D-004 | Technology stack (Python 3.11, pandas, NumPy, scikit-learn, XGBoost, SHAP, FastAPI, React+Vite+TypeScript+Tailwind, Plotly, JSON artifacts, Docker) | Proposed |
| D-005 | Serving rule: backend loads saved artifacts, never trains; one shared feature schema | Proposed |
| D-006 | Evaluation and reporting rules | Proposed |
| D-008 | Label semantics: fake = `bot` label, genuine = `human` label | Proposed |
| D-009 | Feature plan and leakage rules (Section 4) | Proposed |
| D-010 | Model set and XAI methods (Sections 6-7) | Proposed |
| D-011 | Split and evaluation protocol (Section 5: 70/15/15 stratified, seed 42, test once) | Proposed |
| - | Deployment host | Open |

After approval, the next step is the EDA and preprocessing phase.
