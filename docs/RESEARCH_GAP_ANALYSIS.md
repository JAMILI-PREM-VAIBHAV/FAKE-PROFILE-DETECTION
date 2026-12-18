# Research Gap Analysis

**Project:** Fake Profile Detection on Social Media Platforms Using Machine Learning and Explainable AI
**Basis:** `Fake_Profile_Detection_Literature_Survey (1).docx` (20 papers; see `docs/LITERATURE_SURVEY_ANALYSIS.md`) and verified facts of `cresci-stock-2018` (`artifacts/reports/cresci_stock_2018_verification.json`)
**Date:** 2026-12-18

---

## 1. Evidence strength: read this first

The literature survey is a **preliminary draft**. It gives paper titles and short summary notes, not full-paper details. For that reason, gaps are labelled by how well the survey supports them:

- **Stated gap** - written in the survey as a gap to investigate.
- **Draft-level gap** - a weakness in the survey document itself, not a claim about the whole literature.
- **Not supported** - a claim we must NOT make from this survey.

No gap below says "no prior work has done X", because the survey does not prove that. The survey's own checklist says to open the full papers before using the survey for a report.

---

## 2. Gaps stated in the survey

| # | Gap (as stated in the survey) | Support in the survey | Can our project test it? | How we address it / limit |
|---|---|---|---|---|
| G1 | Static profile attributes may be insufficient when fake accounts imitate genuine users. Test whether behavioral features add measurable value. | Stated gap | **Partly.** Our dataset has 16 profile fields, one snapshot per account, and no posting timeline or tweet sequence in the profile file. | We can test profile-only models, and an account-age feature from `created_at`. We cannot test posting-behavior sequences. We report this as a limit, not as a solved gap. |
| G2 | Dataset-specific performance may not transfer across platforms or time periods. Use temporally separated or cross-dataset evaluation where feasible. | Stated gap | **Partly.** Time: yes, via account creation year (`created_at`, years 2006-2017). Cross-platform: no (one dataset was selected, D-003). | Planned experiment: train on older accounts, test on the newest accounts (or 2017 vs pre-2017). Report the drop. Cross-dataset transfer stays future work. |
| G3 | Class imbalance can inflate accuracy or hide poor minority-class recall. Report precision, recall, F1, ROC-AUC, PR-AUC, and confusion matrices. | Stated gap | **Yes.** Primary dataset: 18,508 bot (71.22%) vs 7,479 human (28.78%). | Use stratified splits. Report accuracy, precision, recall, F1 (bot class = positive), ROC-AUC, PR-AUC, and the confusion matrix. Never report accuracy alone. |
| G4 | Graph-based methods depend on relationship data that may be unavailable, incomplete, or manipulated. Compare graph-aware and profile-only models under consistent splits. | Stated gap | **No.** The dataset file has follower/friend **counts** only; it has no follow edges or graph. | Stay profile-only. Do not claim to compare with graph models. Note as a scope limit and future work. |
| G5 | Complex deep-learning and ensemble methods are hard to explain. Consider feature importance or explainability analysis and measure computational cost. | Stated gap | **Yes.** | Use SHAP global and local explanations for the chosen model. Compare simple and stronger models. Record training and prediction time. Do not claim SHAP is new. |

---

## 3. Gaps visible in the survey draft itself

These are facts about the uploaded document, not claims about all published research.

| # | Gap in the draft | Evidence | Effect on our project | Action |
|---|---|---|---|---|
| D1 | No authors, years, venues, or DOIs for any of the 20 papers | Document has 20 titles only | We cannot cite properly or build a true comparison table | Read the originals; record full citation data |
| D2 | Almost no dataset, feature, metric, or result data | Only 3 accuracy numbers (Papers 6, 10, 18), all marked "verify" | No quantitative comparison is possible yet | Do not quote those numbers; verify or leave out |
| D3 | Limitations are mostly review questions, not author-stated limitations | Heading says "review gap / drawbacks"; document warns these are not confirmed | Our "limitations across literature" section is tentative | Separate author-stated limits from our review |
| D4 | No specific XAI method is discussed in the survey | Survey only says "feature importance or explainability analysis"; no SHAP/LIME entry | The survey cannot support a claim that XAI is missing in the field | Add XAI primary references (for example SHAP) before finalising the survey |
| D5 | Scope mix: bot detection vs fake human-operated accounts | Document note; 8 of 20 titles say bots, 12 say fake/scam accounts | Comparisons must separate these two targets | Tag every paper by target type |
| D6 | Datasets are mostly unnamed or unverified, and 5 of 20 name Instagram | Comparison table in the survey analysis | We cannot check whether literature results use data like ours | Keep our results separate from literature numbers |
| D7 | The source papers of our dataset are absent | No Cresci et al. 2018/2019 entry in the 20 papers | The survey does not describe our own data | Add the two source papers |

---

## 4. Gaps our project can realistically address (supported, small, honest)

Each item is tied to data or tools we actually have.

### 4.1 Evaluation discipline on an imbalanced, real dataset (G3)

- **What the survey says:** imbalance can inflate accuracy; report precision, recall, F1, ROC-AUC, PR-AUC, confusion matrices.
- **What we have:** 25,987 labeled rows, 71.22% bot, verified from raw files.
- **What we will do:** stratified train/validation/test split; preprocessing fit on train only; report the full metric set for every model; test class weighting and (train-only) SMOTE as an ablation; select models by validation F1/PR-AUC, then evaluate once on test.

### 4.2 Feature-group ablation and profile completeness (G1, partly)

- **What the survey says:** static profile attributes may be insufficient; feature selection matters (Papers 4, 11, 12); metadata can be manipulated.
- **What we have:** 16 fields, with 5 account counts, a creation date, language, and profile-completeness fields (`url`, `description`, `location`, `time_zone`, `verified`) that are often empty.
- **What we will do:** compare feature groups (counts only; counts + ratios and age; plus completeness flags; plus language). Show which groups help and which add little. This is a controlled experiment on our data, not a claim that profile features are enough in general.

### 4.3 Temporal robustness check (G2, partially)

- **What the survey says:** dataset-specific performance may not transfer over time.
- **What we have:** `created_at` for all 25,987 rows; 10,607 accounts created in 2017, others from 2006-2016.
- **What we will do:** one extra experiment with a time-based split (older accounts for training, newest accounts for testing). Report the metric drop honestly. No cross-platform claim.

### 4.4 Model transparency with SHAP (G5)

- **What the survey says:** complex models are hard to explain; consider feature importance.
- **What we have:** tabular profile features, scikit-learn/XGBoost models, SHAP.
- **What we will do:** compute global SHAP explanations (bar and beeswarm) and local explanations (waterfall) for single profiles; check additivity; compare SHAP rankings with permutation importance. Explain SHAP's limit: it explains the model, not ground truth.

### 4.5 One-schema serving pipeline (from the project design, not from the survey)

- **What we have:** one feature schema shared by training, the API form, and the CSV upload (D-005).
- **What we will do:** the web app loads saved model and preprocessor files; it never trains. This reduces train/serve mismatch. It is an engineering contribution, not a research novelty claim.

---

## 5. Gaps we cannot address (state as limits)

| Gap | Why we cannot address it now |
|---|---|
| Behavioral or sequence-based features (G1 full test) | The profile dataset has no posting timeline or tweet text for labelled accounts. The separate tweets JSON is not verified for this purpose and is not part of the project rule D-007. |
| Graph / network methods (G4) | No follow edges in the dataset. Only follower/friend counts exist. |
| Cross-platform generalization (G2) | Only one dataset (D-003). Would need another labelled dataset with the same features. |
| Image-based or multimodal detection (Papers 9, 10) | No profile images or media in the dataset. |
| Detecting human-operated fake accounts that look genuine | The dataset labels come from signs of coordination (per the dataset authors), not from manual proof of who runs the account. |
| Label-noise estimation | Labels are coordination-based; no independent hand-labeled set is available. |
| Real-time detection on live social media | No platform API access; the app predicts from entered profile fields only. |

---

## 6. What is NOT supported as a novelty claim

The survey does **not** support any of these statements:

- "No prior study uses machine learning and SHAP for fake profile detection." (The survey names no XAI method at all; it cannot show absence.)
- "No study uses profile metadata with XGBoost / Random Forest." (Papers 2, 6, 12, 18 already touch ML, ensembles, and metadata.)
- "No study handles class imbalance." (The survey raises it, and Paper 6 uses SMOTE.)
- "We are the first to test temporal generalization." (The survey only says it is worth testing.)
- "Our accuracy beats the literature." (The only three numbers are unverified and were measured on other datasets.)

**Safe contribution wording:** "We build and evaluate a leak-free, profile-feature pipeline on a verified 25,987-account dataset; compare several classifiers under explicit imbalance-aware metrics; add a temporal split check; and provide global and per-profile SHAP explanations in a web application with a shared feature schema. We report the limits of the label definition and the single-platform, snapshot data."

---

## 7. Gap-to-task map

| Gap / item | Experiment or task | Phase (planned) |
|---|---|---|
| G3 imbalance-aware evaluation | Full metrics for every model; imbalance ablation | Phase 4 |
| G1 feature groups | Feature-group ablation | Phase 4 |
| G2 temporal transfer | Time-based split experiment | Phase 4 |
| G5 explainability | Global and local SHAP; additivity; permutation comparison | Phase 5 |
| D1-D7 survey quality | Complete the survey from original papers; add dataset source papers and XAI references | Before final report |
| G4 graph, images, cross-platform, behavior | Written as limitations and future work | Report |
