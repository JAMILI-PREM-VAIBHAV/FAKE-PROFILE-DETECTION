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

**Phase 3 - Dataset preparation (in progress).**

Done: dataset downloaded and verified (rows, fields, labels, missing values, license). Literature survey read and analysed; research gap analysis and proposed methodology written (awaiting student approval).
Next: after student approval, EDA and cleaned data for training. No preprocessing, training, backend, or frontend yet.

## 3. Completed tasks

- [x] Phase 1: Problem analysis and proposed solution written.
- [x] Phase 1: Dataset options researched and listed (A, B, C; rejected options recorded).
- [x] Phase 1: Stack proposal and high-level architecture written.
- [x] Phase 1: Development roadmap (10 phases) written.
- [x] GitHub repo connected and verified: read and write access confirmed.
- [x] Workspace linked to the repo (`origin` set).
- [x] Phase 2: Project skeleton docs created (`README.md`, `.gitignore`, `PROJECT_PROGRESS.md`, `DECISIONS.md`).
- [x] Phase 3: Student selected dataset A: `cresci-stock-2018`.
- [x] Phase 3: Data downloaded: Zenodo `users.csv` (profile fields) and Bot Repository label file (`cresci-stock-2018.tsv`).
- [x] Phase 3: Verification script `src/data/verify_dataset.py` written and run.
- [x] Phase 3: Verification report saved to `artifacts/reports/cresci_stock_2018_verification.json`.
- [x] Phase 3: Real dataset statistics written into this file (section 7).
- [x] Phase 3: Literature survey (`Fake_Profile_Detection_Literature_Survey (1).docx`) read completely; 20 papers extracted with missing details marked.
- [x] Phase 3: Literature survey analysis written (`docs/LITERATURE_SURVEY_ANALYSIS.md`).
- [x] Phase 3: Research gap analysis written (`docs/RESEARCH_GAP_ANALYSIS.md`).
- [x] Phase 3: Proposed methodology written (`docs/PROPOSED_METHODOLOGY.md`).
- [x] Phase 3: Dataset facts re-checked against raw files (SHA-256 hashes, 16 fields, 25,987 rows, 7,479 human / 18,508 bot); raw files not modified.

## 4. Pending tasks

- [ ] Student: approve the proposed decisions (D-002, D-004, D-005, D-006, D-008, D-009, D-010, D-011) and choose a deployment host.
- [ ] EDA: plots and short findings (class balance, feature distributions, class-wise differences).
- [ ] Decide the final feature list and preprocessing plan (from D-009, after EDA).
- [ ] Phase 3: Build cleaned, split data (train / validation / test).
- [ ] Phase 4: Model training, comparison, tuning, saved artifacts.
- [ ] Phase 5: SHAP global and local explanations.
- [ ] Phase 6: FastAPI backend and tests.
- [ ] Phase 7: React frontend, 7 modules.
- [ ] Phase 8: Integration and end-to-end testing.
- [ ] Phase 9: Report material, diagrams, screenshots.
- [ ] Phase 10: Deployment.
- [ ] Student: complete the literature survey from the original papers (authors, years, datasets, metrics, results are missing in the draft) and add the two source papers of `cresci-stock-2018`.

## 5. Files created and modified

| File | Purpose | Status |
|---|---|---|
| `README.md` | Project overview, planned structure, repo rules | Created |
| `.gitignore` | Keeps secrets, raw data, large models out of git | Created |
| `PROJECT_PROGRESS.md` | This progress report | Updated (Phase 3) |
| `DECISIONS.md` | Technical decision log (D-001 to D-011) | Updated (Phase 3) |
| `src/data/verify_dataset.py` | Reproducible check of the raw files; writes the JSON report | Created |
| `artifacts/reports/cresci_stock_2018_verification.json` | Verified facts and statistics of the raw dataset | Created |
| `docs/LITERATURE_SURVEY_ANALYSIS.md` | Review of all 20 survey papers; missing details marked; comparison table | Created (Phase 3) |
| `docs/RESEARCH_GAP_ANALYSIS.md` | Gaps from the survey, gaps we can test, gaps we cannot test, non-claims | Created (Phase 3) |
| `docs/PROPOSED_METHODOLOGY.md` | Label meaning, features, models, XAI, experiments, contribution, limits | Created (Phase 3) |

Raw data in `data/raw/cresci-stock-2018/` is not committed (ignored by `.gitignore`).

No application code, model, or processed dataset exists yet.

## 6. Dataset selection status

**Selected: A - `cresci-stock-2018`** (student choice, 2026-12-18).

| Item | Verified fact |
|---|---|
| Profile data file | `users.csv` from Zenodo record 2686862 (`users.csv.zip`, DOI 10.5281/zenodo.2686862), 125,111,432 bytes |
| Label file | `cresci-stock-2018.tsv` from Bot Repository `cresci-stock-2018.tar.gz`, 493,977 bytes (25,987 lines, `<id>\t<bot|human>`) |
| License | Zenodo record: **CC BY 4.0**. Bot Repository: academic research only ("refer to the creator"), Twitter content policy applies |
| Label method | Signs of coordination, not manual annotation (per the dataset authors) |
| Collection | Twitter stock-related tweets (cashtags), May-September 2017 |
| Download date | 2026-12-18 |

## 7. Dataset statistics (verified from raw files)

All numbers below come from `artifacts/reports/cresci_stock_2018_verification.json`.

### 7.1 Rows and labels

| Check | Value |
|---|---|
| Rows in `users.csv` | 597,413 (597,405 well formed + 8 malformed; none of the 8 is labelled) |
| Columns in `users.csv` | 16: `id, name, screen_name, statuses_count, followers_count, friends_count, favourites_count, listed_count, url, lang, time_zone, location, verified, description, created_at, bot` |
| Rows with a label in `users.csv` (`bot` = 0 or 1) | 25,988 (7,479 human / 18,509 bot) |
| Labels in `cresci-stock-2018.tsv` | 25,987 (7,479 human / 18,508 bot), no duplicate IDs |
| Label agreement on shared IDs | 25,987 shared IDs, **0 disagreements** |
| One extra row in `users.csv` | ID `875859715225505792` is labelled `bot` in `users.csv` but is not in the TSV |
| **Primary dataset (project rule D-007)** | **25,987 rows: 7,479 human (28.78%) and 18,508 bot (71.22%)** |
| Class ratio | about 2.47 bots per human (imbalanced; bot is the majority class) |

Note: some papers report other counts for this dataset (for example 6,174 human / 19,808 bot). The verified counts from the raw files are the ones above.

### 7.2 Missing and empty values (primary dataset, n = 25,987)

| Column | Empty | Empty % | Note |
|---|---|---|---|
| `url` | 22,288 | 85.77% | Most profiles have no link |
| `time_zone` | 18,700 | 71.96% | 142 distinct non-empty values |
| `location` | 8,481 | 32.64% | Free text |
| `description` | 5,821 | 22.40% | Free text, mean length 61.1, max 187 |
| `verified` | 25,910 | 99.70% | Only 77 profiles have `verified` = 1 |
| `name` | 78 | 0.30% | 2 values are literal "none"-like tokens |
| `statuses_count`, `followers_count`, `friends_count`, `favourites_count`, `listed_count` | 0 | 0% | All numeric, no non-numeric values |
| `id`, `screen_name`, `lang`, `created_at`, `bot` | 0 | 0% | No empty values |

### 7.3 Numeric feature summary (primary dataset)

| Feature | Min | Median | p95 | p99 | Max | Zeros | Median human | Median bot |
|---|---|---|---|---|---|---|---|---|
| `statuses_count` | 1 | 620 | 18,462 | 72,681 | 1,646,560 | 0 | 1,885 | 450 |
| `followers_count` | 0 | 24 | 831 | 4,475 | 13,278,631 | 3,352 | 138 | 13 |
| `friends_count` | 0 | 53 | 1,193 | 2,730 | 163,310 | 723 | 261 | 31 |
| `favourites_count` | 0 | 302 | 10,626 | 32,644 | 591,805 | 121 | 729 | 64 |
| `listed_count` | 0 | 0 | 24 | 175 | 52,953 | 15,880 | 1 | 0 |

All five counts are strongly skewed to the right (max is far above p99). They need a log-type transform, not raw values.

### 7.4 Text, category, and date fields (primary dataset)

| Field | Fact |
|---|---|
| `screen_name` | No empty values, length 1-15 (mean 12.2) |
| `name` | 78 empty, length up to 24 |
| `lang` | 42 distinct values; top: `en` 22,914, `es` 636, `pt` 535, `ru` 524, `zh-cn` 300 |
| `verified` | `1` for 77 rows, empty for the rest |
| `created_at` | All 25,987 dates parse with format `%a %b %d %H:%M:%S %z %Y`; account creation years 2006-2017 (10,607 accounts from 2017) |

### 7.5 Data quality issues found

1. **8 malformed rows** in `users.csv` (15 or 17 fields instead of 16). Cause: unescaped quotes in the `name` field. None of them is labelled, so the primary dataset is not affected. They are listed in the JSON report.
2. **One label mismatch between files:** ID `875859715225505792` is labelled in `users.csv` only. Rule D-007 drops it.
3. **No duplicate IDs** in the labelled rows or in the TSV.
4. **No hint of data leakage in the columns:** no tweet text is used. But `bot` is the label and must never be a feature.
5. The file `users.csv` contains 597,413 rows for all stock-tweet users; only 25,987 (4.35%) have a label. Unlabelled rows must not be used for supervised training.

## 8. Model training results

None yet. Results table will be filled from real script runs only. Proposed model set and evaluation protocol: D-010, D-011 (`docs/PROPOSED_METHODOLOGY.md`).

## 9. XAI implementation status

Not started. Planned: SHAP global summary and importance, SHAP waterfall for each single prediction, additivity check test. Proposed details: D-010.

## 10. Testing status

Not started. The verification script ran without error and wrote the report. Planned tests: data schema, preprocessing, model metrics, SHAP additivity, API valid and invalid input, CSV validation, end-to-end runs.

## 11. Known issues and limitations

- Labels come from signs of coordination, not manual annotation. Some label noise is likely.
- Data is one topic (stock spam, 2017) and one platform (Twitter). Generalization to other fake-profile types is not proven.
- Heavy class imbalance: 71.22% bot. Accuracy alone will be misleading.
- Strong skew and very large values in count features. Large outliers (for example 13.2M followers) need care.
- High missing rate in `url` (85.8%), `time_zone` (72.0%), `location` (32.6%), `description` (22.4%).
- `verified` is almost useless as a feature (only 77 positive rows).
- Account creation dates cluster in 2017 (10,607 of 25,987). Collecting dates are 2017, so "account age" means age at collection time.
- Literature survey used for the methodology is a preliminary draft: no authors, years, venues, DOIs, datasets, features, or metrics for most papers; only three accuracy values (98.24%, 97.206%, 99.12%) and all are marked "verify". See `docs/LITERATURE_SURVEY_ANALYSIS.md` section 1.

## 12. Important decisions

See `DECISIONS.md`. Summary: D-001 GitHub link (accepted), D-002 scope wording (proposed), D-003 dataset A (accepted), D-004 stack (proposed), D-005 serving rule (proposed), D-006 evaluation rules (proposed), D-007 label and parsing rule (accepted), D-008 label semantics (proposed), D-009 feature plan and leakage rules (proposed), D-010 models and XAI methods (proposed), D-011 split and evaluation protocol (proposed).

## 13. Next steps

1. Student reviews `docs/LITERATURE_SURVEY_ANALYSIS.md`, `docs/RESEARCH_GAP_ANALYSIS.md`, and `docs/PROPOSED_METHODOLOGY.md`, then approves D-002, D-004, D-005, D-006, D-008 to D-011, and chooses a deployment host.
2. After approval: EDA script and plots, then the cleaned dataset and the train / validation / test split.
3. Start Phase 4: baseline model and model comparison.
4. Student completes the survey from the original papers before final report use.
