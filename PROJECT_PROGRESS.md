# Project Progress

**Project:** Fake Profile Detection on Social Media Platforms Using Machine Learning and Explainable AI
**Repository:** https://github.com/JAMILI-PREM-VAIBHAV/FAKE-PROFILE-DETECTION
**Last update:** 2026-12-18

---

## 1. Project objectives

1. Find and verify a real-world labeled dataset of social media profiles (target: 20,000-30,000 accounts).
2. Build a clean, leak-free data pipeline (cleaning, feature engineering, imbalance handling).
3. Train and compare several classifiers. Report honest metrics on a held-out test set.
4. Explain the model with Explainable AI: global behavior and single predictions (SHAP).
5. Build a web app with 7 modules: home, single profile, batch CSV, analytics, XAI dashboard, model evaluation, about.
6. Document everything for academic evaluation and possible publication.

## 2. Current phase

**Phase 2 - System architecture and project skeleton.** (Planning done. No dataset, model, or app code yet.)

Blocked on: literature survey upload and dataset choice (Phase 3 cannot start without them).

## 3. Completed tasks

- [x] Phase 1: Problem analysis and proposed solution written.
- [x] Phase 1: Dataset options researched and listed (A, B, C; rejected options recorded).
- [x] Phase 1: Stack proposal and high-level architecture written.
- [x] Phase 1: Development roadmap (10 phases) written.
- [x] GitHub repo connected and verified: read and write access confirmed.
- [x] Workspace linked to the repo (`origin` set).
- [x] Project skeleton docs created: `README.md`, `.gitignore`, `PROJECT_PROGRESS.md`, `DECISIONS.md`.

## 4. Pending tasks

- [ ] Student: upload literature survey.
- [ ] Student: choose dataset (A, B, or C).
- [ ] Student: approve scope wording and technology stack.
- [ ] Literature survey review: methods, datasets, metrics, limits, gaps.
- [ ] Final methodology and input feature list.
- [ ] Phase 3: Dataset download, verification report, EDA, cleaning.
- [ ] Phase 4: Model training, comparison, tuning, saved artifacts.
- [ ] Phase 5: SHAP global and local explanations.
- [ ] Phase 6: FastAPI backend and tests.
- [ ] Phase 7: React frontend, 7 modules.
- [ ] Phase 8: Integration and end-to-end testing.
- [ ] Phase 9: Report material, diagrams, screenshots.
- [ ] Phase 10: Deployment.

## 5. Files created and modified

| File | Purpose | Status |
|---|---|---|
| `README.md` | Project overview, planned structure, repo rules | Created |
| `.gitignore` | Keeps secrets, raw data, large models out of git | Created |
| `PROJECT_PROGRESS.md` | This progress report | Created |
| `DECISIONS.md` | Technical decision log (D-001 to D-006) | Created |

No application code, dataset, or model files exist yet.

## 6. Dataset selection status

**Not selected.** Waiting for student choice and literature survey.

| Option | Source | Size | Labels | Access / license | Limit |
|---|---|---|---|---|---|
| A `cresci-stock-2018` | Bot Repository; Zenodo 10.5281/zenodo.2686862 | ~26k (to verify) | Coordination-based | Open; CC BY 4.0 on Zenodo | One topic (stock spam, 2017) |
| B `cresci-2017` + `cresci-2015` + `gilani-2017` | Bot Repository | ~22k | Human annotated | Academic use, Twitter policy | Mixed sources and years |
| C `TwiBot-22` | twibot22.github.io | 1M; filter to 20k-30k | Weak supervision + expert audit | Email request; CC BY-NC-ND 4.0 | Access delay; ND license |

Rejected: Kaggle "Fake Profile and Post Detection" (5k, unclear source), Kaggle "Twitter Bots Accounts" (ID and label only), Hugging Face 5k-15k sets, LIMFADD (LLM-augmented).

## 7. Dataset statistics

None yet. To fill after download: rows, columns, label counts, class ratio, missing values per column, duplicates, license, source URL, download date.

## 8. Model training results

None yet. Results table will be filled from real script runs only.

## 9. XAI implementation status

Not started. Planned: SHAP global summary and importance, SHAP waterfall for each single prediction, additivity check test.

## 10. Testing status

Not started. Planned tests: data schema, preprocessing, model metrics, SHAP additivity, API valid and invalid input, CSV validation, end-to-end runs.

## 11. Known issues and limitations

- No open dataset found with 20k-30k *general* fake profiles, clean labels, and rich profile fields.
- Public labels are mostly bot/spam or coordination labels, not platform ground truth.
- Labelled data is old (mostly 2011-2017) and from Twitter.
- The repo is empty, so there is no previous work to review.

## 12. Important decisions

See `DECISIONS.md`. Summary: D-001 GitHub link (accepted), D-002 scope wording (proposed), D-003 dataset (pending), D-004 stack (proposed), D-005 serving rule (proposed), D-006 evaluation rules (proposed).

## 13. Next steps

1. Student sends the literature survey and answers the open questions:
   - Dataset: A, B, or C.
   - Scope wording: accept or change.
   - Stack: approve or change.
   - Deployment host preference.
2. I review the literature survey and write the gap analysis.
3. Then start Phase 3: download and verify the dataset.
