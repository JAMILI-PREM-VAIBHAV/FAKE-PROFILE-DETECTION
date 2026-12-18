# Technical Decision Log

Short record of important decisions. One entry per decision.

Status values: **Accepted** (in use), **Proposed** (waiting for approval), **Rejected**.

---

## D-001 - GitHub repository and commit method

- **Date:** 2026-12-18
- **Status:** Accepted
- **Decision:**
  - Project repo: `JAMILI-PREM-VAIBHAV/FAKE-PROFILE-DETECTION` (public, default branch `main`).
  - The Freebuff GitHub connection is used to commit and push files through GitHub tools.
  - The workspace has `origin` set to this repo.
  - No GitHub password or token is stored in the workspace or in files.
  - The repo was empty when connected, so there is no old work to keep.
- **Reason:** Keeps one central repo. Still safe: no credentials in the workspace.

## D-002 - Meaning of "fake profile" (scope wording)

- **Date:** 2026-12-18
- **Status:** Proposed - needs student approval
- **Decision:** Use the wording "fake = automated, spam, or fake-follower account" and say "detected from profile and account features".
- **Reason:** Public datasets label accounts as bots, spammers, or fake followers. They do not give proof of a stolen identity. The report must state this limit.

## D-003 - Dataset selection

- **Date:** 2026-12-18 (updated 2026-12-18)
- **Status:** **Accepted** - student chose option A, `cresci-stock-2018`
- **Decision:** Use `cresci-stock-2018`. Profile fields from Zenodo `users.csv` (DOI 10.5281/zenodo.2686862, CC BY 4.0). Labels from Bot Repository `cresci-stock-2018.tsv`.
- **Options found:**
  - A. `cresci-stock-2018` - about 26,000 accounts (range 25,982-25,987 in sources; to verify after download). Coordination-based labels. Zenodo CC BY 4.0. One topic (stock spam, 2017).
  - B. Union of `cresci-2017` + `cresci-2015` + `gilani-2017` - about 22,000 accounts. Human labels. Mixed sources and years.
  - C. `TwiBot-22` - 1,000,000 users, filter to 20k-30k. CC BY-NC-ND 4.0. Needs email request with institutional email.
- **Rejected options:**
  - Kaggle "Fake Profile and Post Detection on Social Media" - too small (5,000 profiles), unclear collection method.
  - Kaggle "Twitter Bots Accounts" (~30k rows) - only ID and label, no profile features; needs paid X API to get features.
  - Hugging Face 5k-15k sets and LIMFADD - too small; some use LLM-augmented (synthetic) rows.
- **Reason:** No single open dataset was found with 20k-30k general fake profiles, clean labels, and rich features.

## D-004 - Technology stack

- **Date:** 2026-12-18
- **Status:** Proposed - needs student approval
- **Proposed stack:** Python 3.11, pandas, NumPy, scikit-learn, XGBoost, SHAP (LIME optional), FastAPI + Pydantic + Uvicorn, React + Vite + TypeScript + Tailwind CSS, Plotly.js for charts, JSON/CSV artifacts on disk, Docker for deployment.
- **Not chosen:** Flask, a separate database server, microservices.
- **Reason:** Smallest simple stack that supports all 7 modules, typed input checks, and good explanations.

## D-005 - Model serving rule

- **Date:** 2026-12-18
- **Status:** Proposed
- **Decision:** The backend never trains. It loads saved artifacts (model, preprocessor, feature list). One shared feature schema defines the form fields and the CSV columns.
- **Reason:** One source of truth for input features. Prevents mismatches between training and the web app.

## D-006 - Evaluation and reporting rules

- **Date:** 2026-12-18
- **Status:** Proposed
- **Decision:**
  - Split data first, then fit preprocessing on the training part only.
  - Report accuracy, precision, recall, F1, confusion matrix, ROC-AUC, PR-AUC.
  - Save metrics to a JSON file from a script. The UI reads that file.
  - Keep dataset statistics, test-set metrics, and live app predictions in separate places.
- **Reason:** Prevent leakage and invented numbers.

## D-007 - Raw file parsing and label rule (cresci-stock-2018)

- **Date:** 2026-12-18
- **Status:** Accepted
- **Decision:**
  - Parse `users.csv` with the Python `csv` module, not with an automatic line skipper. Keep only rows with 16 fields.
  - Use rows with `bot` in {0, 1} whose ID also exists in the TSV with the same label.
  - Result: 25,987 rows (7,479 human, 18,508 bot).
  - Drop ID `875859715225505792`: it is labelled in `users.csv` only.
  - Raw files stay out of git (`data/raw/` is ignored). The verification report is in git.
  - Never use `bot` as a feature. Never train on the 571,000+ unlabelled rows.
- **Reason:** Two label sources agree on all 25,987 shared IDs. One extra row has only one source, so it is left out until we can explain it. The raw files have 8 malformed rows (unescaped quotes), none labelled.
- **Evidence:** `artifacts/reports/cresci_stock_2018_verification.json`, made by `src/data/verify_dataset.py`.

## D-008 - Label semantics for the project

- **Date:** 2026-12-18
- **Status:** Proposed - needs student approval
- **Decision:** In this project, **fake = account with dataset label `bot` (1)** and **genuine = account with dataset label `human` (0)**. Labels come from signs of coordination (dataset authors), not manual annotation. The report and app must state that "fake" is a dataset-defined class and does not prove a stolen identity or who operates the account.
- **Reason:** Keeps the meaning of the two classes exact and tied to the verified label source (D-007). Links to D-002.
- **Evidence:** `docs/PROPOSED_METHODOLOGY.md` section 2; `artifacts/reports/cresci_stock_2018_verification.json`.

## D-009 - Feature plan and leakage rules

- **Date:** 2026-12-18
- **Status:** Proposed - needs student approval
- **Decision:** Candidate features from the 16 fields: (A) five counts with `log1p` and zero flags; (B) derived rates, account age (reference date to fix in EDA), creation year/month; (C) profile-completeness flags and text lengths; (D) `lang` (rare grouped on train only), `time_zone` presence/grouping, `verified` (test with and without). Never use `id`, `name`, `screen_name`, `bot`, or tweet text. Fit all preprocessing on the training split only. Final list to be fixed after EDA.
- **Reason:** Simple, interpretable, and available for a new profile in the web form and CSV upload (D-005). Prevents leakage.
- **Evidence:** `docs/PROPOSED_METHODOLOGY.md` section 4.

## D-010 - Models and Explainable AI methods

- **Date:** 2026-12-18
- **Status:** Proposed - needs student approval
- **Decision:** Train and compare Logistic Regression (baseline), Decision Tree, Random Forest, XGBoost; optional SVM (RBF) and MLP. Choose the final model on validation F1/PR-AUC for the bot class; prefer the simpler model if the gain is small. XAI: SHAP (`TreeExplainer` for tree models, `LinearExplainer` for Logistic Regression) for global summary/bar and local waterfall; checks: additivity, comparison with permutation importance. LIME optional. No deep learning or graph models.
- **Reason:** Matches the reviewed survey (classical ML, ensembles, explainability gap) and the data (profile fields only, no graph, no text sequences).
- **Evidence:** `docs/PROPOSED_METHODOLOGY.md` sections 6-7; `docs/RESEARCH_GAP_ANALYSIS.md`.

## D-011 - Split and evaluation protocol

- **Date:** 2026-12-18
- **Status:** Proposed - needs student approval
- **Decision:** Stratified 70/15/15 train / validation / test split with a fixed seed (proposed 42). Tune and select on validation. Use the test set once at the end. Positive class = bot. Report accuracy, precision, recall, F1, ROC-AUC, PR-AUC, confusion matrix, and minority-class recall. Imbalance handling (class weights, SMOTE on train only) is tested as an ablation. Extra experiment: time-based split using `created_at`.
- **Reason:** Avoids optimistic results and leakage; answers the imbalance and temporal-transfer gaps from the survey.
- **Evidence:** `docs/PROPOSED_METHODOLOGY.md` sections 5 and 8; `docs/RESEARCH_GAP_ANALYSIS.md`.
