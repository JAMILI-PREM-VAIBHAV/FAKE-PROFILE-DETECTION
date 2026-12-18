# Literature Survey Analysis

**Project:** Fake Profile Detection on Social Media Platforms Using Machine Learning and Explainable AI
**Source document:** `Fake_Profile_Detection_Literature_Survey (1).docx` (uploaded by the student; 44,249 bytes)
**Reviewed on:** 2026-12-18
**Prepared by:** project assistant (Freebuff)

---

## 1. How the document was read, and what it contains

The whole `.docx` file was read: all 145 non-empty text blocks, no tables, no images, no comments, no footnotes. The file was generated with `python-docx`.

The document contains:

- an **important verification note** (section 2 below);
- a project scope paragraph;
- **20 paper entries** (Paper 1 to Paper 20), each with 5 short fields:
  1. Paper title
  2. Dataset used
  3. Methodology
  4. Research gap / drawbacks (written as **review questions**, not as author-confirmed limitations)
  5. Reported outcome
- cross-paper observations;
- a list of research gaps to investigate;
- a completion checklist.

### 1.1 Critical facts about the source document

1. **The document is a preliminary draft.** It says: *"The original full texts were not all available for independent inspection while preparing this document... Do not submit this draft as a fully verified literature review until each original paper has been read."*
2. **No author names are given for any of the 20 papers.**
3. **No publication years, venues, or DOIs are given for any of the 20 papers.** (The prose mentions that Paper 13 is a "PLOS ONE article", Paper 9 a "Springer article", Paper 11 a "Cambridge Data & Policy article", and Paper 15/18 conference proceedings, but gives no year or DOI. These are noted in the entries below.)
4. **No feature list is given for any paper.**
5. **No evaluation metric list is given for any paper.**
6. Only **three numerical results** appear in the whole document, and all three are marked "verify": 98.24% (Paper 6), 97.206% (Paper 10), 99.12% (Paper 18). All three are **accuracy**.
7. The document says that several references study **social bots, not all fake profiles**. It calls bot detection "relevant supporting work" but "not identical to detecting human-operated fake accounts."
8. **The document contains no citation to the two source papers of our selected dataset** (Cresci et al., ICWSM 2018 "$FAKE..."; Cresci et al., ACM TWEB 2019 "Cashtag Piggybacking"). Those papers are recorded in `artifacts/reports/cresci_stock_2018_verification.json`, not in this survey.

Because of points 1-5, this analysis never fills a missing field with a guess. Every missing field is written as **"Not stated in the document"**. Anything taken from the title is marked **(title only)**.

---

## 2. Quick guide to the 20 papers

| # | Short title | Account type (from title) | Platform named in doc | Method family | Dataset details in doc | Numerical result in doc |
|---|---|---|---|---|---|---|
| 1 | DeepProfile (dynamic CNN) | Fake profile | Not stated | Deep learning | None | None |
| 2 | Leveraging ML for fraudulent social media profile detection | Fake / fraudulent profile | Not stated | Classical ML (RF, SVC, DT, MLP)* | None | None |
| 3 | Detection of fake Instagram accounts via ML | Fake account | Instagram | Classical ML | None | None |
| 4 | Detecting fake Instagram accounts with hybrid optimization | Fake account | Instagram | Optimization + ML (BGWO, PSO; ANN, KNN, SVM, LR)* | None | None |
| 5 | Countering social media cybercrime: Instagram fake account detection | Fake account | Instagram | Deep learning (LSTM)* | None | None |
| 6 | Instagram fake profile detection with ensemble learning | Fake profile | Instagram | Ensemble (XGBoost + Random Forest, SMOTE)* | 200 fake / 994 genuine* | 98.24% accuracy* |
| 7 | Deep neural network for fake profiles in social networks | Fake profile | Not stated | Deep learning | None | None |
| 8 | Advanced algorithmic approaches for scam profiles on Instagram | Scam profile | Instagram | ML approaches (not named) | None | None |
| 9 | Deep vision against deception (CNN) | Fake profile | Not stated | Deep learning (CNN) | None | None |
| 10 | Deep learning with optimization for fake profile detection | Fake profile | Twitter (multimodal)* | Deep learning (LSTM + ResNet50 + ANN)* | None | 97.206% accuracy* |
| 11 | ML for fake accounts and genetic algorithm feature selection | Fake account | Not stated | ML + genetic algorithm feature selection | None | None |
| 12 | Hybrid feature selection for Twitter bot detection from profile metadata | Social bot | Twitter | Feature selection + classifier (not named) | None | None |
| 13 | Social bot identification through behavioral feature analysis | Social bot | Not stated (published in PLOS ONE per doc) | Behavioral feature analysis | None | None |
| 14 | DeeProBot (hybrid deep neural network, user profile data) | Social bot | Not stated | Deep learning (hybrid DNN) | None | None |
| 15 | TwiBot-20 benchmark | Twitter bot | Twitter | Dataset / benchmark | 229,573 users; 455,958 follow relations* | None (baselines weaker than earlier sets)* |
| 16 | TwiBot-22 (graph-based benchmark) | Twitter bot | Twitter | Dataset / benchmark | Large-scale graph benchmark (no counts) | None |
| 17 | BotRGCN (relational GCN) | Twitter bot | Twitter | Graph neural network | None | None |
| 18 | Majority voting for fake social media profiles | Fake profile | Not stated | Ensemble voting (DT, XGBoost, RF, Extra Trees, LR)* | None | 99.12% accuracy* |
| 19 | Graph neural architecture search for bot identification | Bot | Not stated | Graph neural architecture search | None | None |
| 20 | Social bot detector using graph neural networks | Social bot | Not stated (uses tweets) | Graph neural network + semantic/user info | None | None |

\* = taken from the document's "earlier summary / earlier reference list" wording, which the document itself marks for verification. Not independently checked against the original papers.

**Counts from the table:** 12 papers name fake, fraudulent, or scam accounts in their titles; 8 name social bots. By method family: 8 classical ML / feature selection / ensemble, 6 deep learning (non-graph), 5 graph-based or graph benchmark, 1 behavioral analysis.

---

## 3. Paper-by-paper extraction

Fields: title; authors and year; objective; dataset; features; algorithms/techniques; evaluation metrics; reported results; limitations/drawbacks.

"Review points" below are the **review questions written in the document**, not claims confirmed by the paper authors, unless the document says so.

### Paper 1 - DeepProfile: Finding Fake Profile in Online Social Network Using Dynamic CNN

- **Authors / year / venue:** Not stated in the document.
- **Objective:** Detect fake profiles in online social networks using a dynamic CNN (title only).
- **Dataset:** Not stated in the document. The document says the earlier reference list gives no verified dataset name, profile count, class distribution, or feature list.
- **Features:** Not stated in the document.
- **Algorithms:** Dynamic convolutional neural network. The input representation, layers, preprocessing, split, and baselines are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** dependence on the dataset and platform; whether only profile attributes or also time/social signals are used; interpretability; generalization to unseen platforms.

### Paper 2 - Leveraging Machine Learning for Fraudulent Social Media Profile Detection

- **Authors / year / venue:** Not stated in the document.
- **Objective:** Detect fraudulent social media profiles with machine learning (title only).
- **Dataset:** Not stated in the document. The document says name, source, number of profiles, class balance, and input variables are missing.
- **Features:** Not stated in the document.
- **Algorithms:** Earlier summary mentions Random Forest, Support Vector Classifier, Decision Tree, and Multi-Layer Perceptron. Final set of algorithms, feature engineering, validation, and hyperparameters are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** dataset representativeness; class imbalance; risk of overfitting; cross-platform transfer; whether behavioral signals are used alongside static profile metadata.

### Paper 3 - Detection of Fake Instagram Accounts via Machine Learning Techniques

- **Authors / year / venue:** Not stated in the document.
- **Objective:** Identify fake Instagram accounts with machine-learning techniques (title only).
- **Dataset:** Instagram accounts; source, counts, feature count, and collection period are not stated.
- **Features:** Not stated in the document.
- **Algorithms:** "Machine-learning techniques"; exact algorithms, selected attributes, preprocessing, and train/test design are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** whether features capture behavior over time or only a snapshot of profile attributes; dataset age; label quality; class balance; robustness against accounts that imitate genuine users.

### Paper 4 - Detecting Fake Accounts on Instagram Using Machine Learning and Hybrid Optimization Algorithms

- **Authors / year / venue:** Not stated in the document.
- **Objective:** Detect fake Instagram accounts with machine learning and hybrid optimization (title only).
- **Dataset:** Instagram; provenance, profile count, class distribution, and feature definitions are not stated.
- **Features:** Not stated in the document.
- **Algorithms:** Earlier summary mentions Binary Grey Wolf Optimization and Particle Swarm Optimization combined with ANN, KNN, SVM, and Logistic Regression. Which combinations were evaluated and how feature selection or tuning was done is not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** optimization may raise computational cost; whether selected features stay stable across datasets; generalization beyond the Instagram dataset used.

### Paper 5 - Countering Social Media Cybercrime Using Deep Learning: Instagram Fake Accounts Detection

- **Authors / year / venue:** Not stated in the document.
- **Objective:** Detect fake Instagram accounts with deep learning to counter cybercrime (title only).
- **Dataset:** Instagram fake-account data; name, sample size, class distribution, and collection method are not stated.
- **Features:** Not stated in the document.
- **Algorithms:** Earlier summary describes an LSTM-based approach. The input (sequential activity data, engineered profile features, or other) is not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** whether the input truly represents temporal behavior (if only static profile attributes are used, the benefit of a recurrent model may be limited); dataset scale; cross-platform generalization; interpretability.

### Paper 6 - Instagram Fake Profile Detection Using an Ensemble Learning Method

- **Authors / year / venue:** Not stated in the document.
- **Objective:** Detect fake Instagram profiles with an ensemble learning method (title only).
- **Dataset:** Earlier summary reports an Instagram dataset with **200 fake and 994 genuine profiles**, with profile-level data. Source, feature definitions, and exact counts are marked for verification in the full article.
- **Features:** Not stated in the document.
- **Algorithms:** Earlier summary describes an ensemble pipeline with XGBoost and Random Forest, SMOTE, and hyperparameter optimization. Exact ensemble structure, resampling procedure, data split, and whether SMOTE touched only training data are not stated.
- **Evaluation metrics:** Accuracy is mentioned; no other metric is given.
- **Reported results:** **98.24% accuracy** (earlier summary; the document says to verify the figure, test protocol, precision, recall, F1, and confusion matrix in the original paper).
- **Limitations / review points (not author-confirmed):** small, imbalanced dataset; risk of optimistic evaluation; possible leakage during resampling; generalization to other platforms or newer fake-account strategies.

### Paper 7 - Deep Neural Network for Detecting Fake Profiles in Social Networks

- **Authors / year / venue:** Not stated in the document.
- **Objective:** Classify fake profiles with a deep neural network (title only).
- **Dataset:** Not stated in the document (name, platform, sample size, class balance, features all missing).
- **Features:** Not stated in the document.
- **Algorithms:** Deep neural network. Architecture, optimizer, preprocessing, and baselines are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** fair comparison with classical ML baselines; independent test data; use of behavior and network relationships; explainability; generalization.

### Paper 8 - Advanced Algorithmic Approaches for Scam Profile Detection on Instagram

- **Authors / year / venue:** Not stated in the document.
- **Objective:** Detect scam profiles on Instagram (title only).
- **Dataset:** Instagram scam-profile data; origin, size, label definitions, and attributes are not stated.
- **Features:** Not stated in the document.
- **Algorithms:** The earlier summary only says "machine-learning approaches". Exact algorithms, feature engineering, training, and evaluation are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** scam profiles are a subset of inauthentic accounts and may not represent all fake profiles; how labels are defined; coverage of genuine-looking fake accounts; generalization to other fake-account types.

### Paper 9 - Deep Vision Against Deception Using CNN Strategies for Fake Social Media Profile Detection

- **Authors / year / venue:** Not stated in the document. The document calls it "the Springer article"; no year or DOI.
- **Objective:** Detect fake social media profiles with CNN strategies (title only).
- **Dataset:** Not stated in the document. Platform, profile count, image source, and whether inputs are profile pictures, screenshots, or structured attributes are all unconfirmed.
- **Features:** Not stated in the document.
- **Algorithms:** CNN. What visual or other input is processed, the architecture, preprocessing, and whether non-visual metadata is combined are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** if the model depends on visual information, can it detect fake accounts that use genuine or stolen images; privacy; image availability; class balance; generalization to non-visual account signals.

### Paper 10 - Deep Learning with Optimization for Social Media Fake Profile Detection

- **Authors / year / venue:** Not stated in the document.
- **Objective:** Detect fake social media profiles with deep learning and optimization (title only).
- **Dataset:** Earlier summary describes **multimodal Twitter data**. Dataset names, sample counts, labels, and modality details are not stated.
- **Features:** Not stated in the document.
- **Algorithms:** Earlier summary mentions **LSTM, ResNet50, and ANN** in a multimodal approach. The role of each component, the modalities combined, the optimization method, the fusion strategy, and the evaluation design are not stated.
- **Evaluation metrics:** Accuracy is mentioned; no other metric is given.
- **Reported results:** **97.206% accuracy** (earlier list; the document says to verify the metric, dataset, split, and other measures in the original publication).
- **Limitations / review points (not author-confirmed):** sensitivity to missing modalities; computational cost; platform-specific data availability; whether it is tested on independent datasets; whether the gain over simpler models is statistically supported.

### Paper 11 - Machine Learning for Detecting Fake Accounts and Genetic Algorithm-Based Feature Selection

- **Authors / year / venue:** Not stated in the document. The document calls it "the Cambridge Data & Policy article"; no year or DOI.
- **Objective:** Detect fake accounts with machine learning and genetic-algorithm-based feature selection (title only).
- **Dataset:** Not stated in the document (name, platform, profile count, feature inventory missing).
- **Features:** Not stated in the document.
- **Algorithms:** Machine-learning classification plus genetic-algorithm feature selection. Chromosome/fitness design, selected features, classifiers, and validation method are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** feature-selection results may depend on dataset and fitness function; stability across repeated splits; computational cost; whether selected features remain useful across platforms or time.

### Paper 12 - Hybrid Feature Selection Approach to Identify Optimal Features of Profile Metadata to Detect Social Bots in Twitter

- **Authors / year / venue:** Not stated in the document. The document calls it "the Springer article"; no year or DOI.
- **Objective:** Find the best profile-metadata features for Twitter social-bot detection with a hybrid feature-selection method (title only).
- **Dataset:** Twitter profile metadata for bot detection. Datasets, account counts, labels, and metadata fields are not stated.
- **Features:** Profile metadata (no list given).
- **Algorithms:** Hybrid feature-selection approach with a downstream classifier. Selection algorithms, ranking/combination process, classifier, and evaluation procedure are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** metadata changes over time and can be manipulated by sophisticated bots; whether temporal behavior is included; generalization to other datasets; robustness of feature selection to dataset shift.

### Paper 13 - Research on Social Bot Identification Through Behavioral Feature Analysis

- **Authors / year / venue:** Not stated in the document (no year or DOI). The document says it is a **PLOS ONE** article.
- **Objective:** Identify social bots by analysing behavioral features (title only).
- **Dataset:** Social-bot behavioral data. Platform, dataset, account count, observation period, and behavioral variables are not stated.
- **Features:** Behavioral features (no list given).
- **Algorithms:** Behavioral feature extraction plus classifier/model. Exact indicators, feature construction, model, and validation design are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** behavioral patterns vary by platform, user purpose, and time; whether the method separates automated bots from human-operated fake profiles; robustness to behavior that mimics genuine users.

### Paper 14 - DeeProBot: A Hybrid Deep Neural Network Model for Social Bot Detection Based on User Profile Data

- **Authors / year / venue:** Not stated in the document. The document calls it "the Springer article"; no year or DOI.
- **Objective:** Detect social bots from user-profile data with a hybrid deep neural network (title only).
- **Dataset:** User-profile data for social-bot detection. Dataset names, sizes, platform coverage, and feature definitions are not stated.
- **Features:** User-profile data (no list given).
- **Algorithms:** Hybrid deep neural network. Components, input representation, preprocessing, and comparison with conventional ML models are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** profile-only approaches can fail when automated accounts imitate normal profile attributes; whether activity sequences or graph relationships are included; transfer to newer bot datasets.

### Paper 15 - TwiBot-20: A Comprehensive Twitter Bot Detection Benchmark

- **Authors / year / venue:** Not stated in the document (no year or DOI).
- **Objective:** Provide a comprehensive Twitter bot-detection benchmark (title and description; dataset/benchmark contribution, not one proposed classifier).
- **Dataset:** Earlier list describes TwiBot-20 as **229,573 users and 455,958 follow relationships**, with tweet and user-property information. Counts must be verified from the paper and official release.
- **Features:** Tweet data, user properties, and follow relationships (no list given).
- **Algorithms:** The benchmark supports user-level classification and methods that use social relationships; no specific classifier is named in the document.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** No exact numbers. The earlier summary only notes a general statement that baseline methods perform less strongly than on some earlier bot datasets.
- **Limitations / review points (not author-confirmed):** Twitter-specific; labels, collection period, and platform context may limit transfer; bot detection is narrower than identifying every fake human-operated profile.

### Paper 16 - TwiBot-22: Towards Graph-Based Twitter Bot Detection

- **Authors / year / venue:** Not stated in the document (no year or DOI).
- **Objective:** Provide a large-scale graph-based benchmark for Twitter bot detection (title and description).
- **Dataset:** TwiBot-22, described only as a large-scale graph-based Twitter bot-detection benchmark. Node/edge counts, feature groups, labels, and splits are not stated.
- **Features:** Graph-oriented resources combining account attributes and network structure; no list given.
- **Algorithms:** The work provides benchmark resources; graph construction, modalities, tasks, and baseline models are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** No verified metric given. The document asks to summarise benchmark baselines and findings from the original paper.
- **Limitations / review points (not author-confirmed):** tied to Twitter and its collection/annotation context; data availability; temporal drift; cross-platform transfer; distinction between automated bots and human-operated fake profiles.

### Paper 17 - BotRGCN: Twitter Bot Detection with Relational Graph Convolutional Networks

- **Authors / year / venue:** Not stated in the document (no year or DOI).
- **Objective:** Detect Twitter bots with a relational graph convolutional network (title only).
- **Dataset:** Twitter bot detection with relational graph data. Benchmark datasets, nodes/edges, feature modalities, and labels are not stated.
- **Features:** Not stated in the document.
- **Algorithms:** Relational graph convolutional network. Relation types, node/edge representation, feature modalities, architecture, and baselines are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** depends on the quality and availability of network relationships; may be less effective when edges are missing, private, sparse, or manipulated; transfer to fake-profile detection beyond automated bots.

### Paper 18 - Detecting Fake Social Media Profiles Using the Majority Voting Approach

- **Authors / year / venue:** Not stated in the document. The document calls it "the EAI proceedings paper"; no year or DOI.
- **Objective:** Detect fake social media profiles with a majority-voting ensemble (title only).
- **Dataset:** Not stated in the document (source, platform, profile count, class balance, feature definitions missing).
- **Features:** Not stated in the document.
- **Algorithms:** Earlier list describes a majority-voting ensemble of **Decision Tree, XGBoost, Random Forest, Extra Trees, and Logistic Regression**. Exact base learners, voting type, preprocessing, and validation protocol are marked for verification.
- **Evaluation metrics:** Accuracy is mentioned; no other metric is given.
- **Reported results:** **99.12% accuracy** (earlier list; the document says to check the original paper, dataset, and test protocol before quoting).
- **Limitations / review points (not author-confirmed):** ensemble complexity; correlated errors inherited from base classifiers; whether an independent test set is used; class imbalance; generalization to new platforms.

### Paper 19 - A Graph Neural Architecture Search Approach for Identifying Bots in Social Media

- **Authors / year / venue:** Not stated in the document. The document calls it "the Frontiers article"; no year or DOI.
- **Objective:** Identify bots in social media with graph neural architecture search (title only).
- **Dataset:** Not stated in the document (datasets, sample sizes, graph construction, and labels missing).
- **Features:** Not stated in the document.
- **Algorithms:** Relational graph convolution combined with neural architecture search. Search space, objective, graph representation, baselines, and compute resources are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** architecture search can need much computation and may overfit to the benchmark graph or platform; reproducibility; search cost; robustness to graph changes; applicability to human-operated fake profiles.

### Paper 20 - Social Bot Detector Using Graph Neural Networks

- **Authors / year / venue:** Not stated in the document (no year or DOI).
- **Objective:** Detect social bots using graph neural networks (title only).
- **Dataset:** Earlier description mentions tweet relationships, semantic information, and user properties, but gives no dataset name or sample size.
- **Features:** Tweet relationships, semantic information, user properties (no list given).
- **Algorithms:** Graph neural networks combining user information, relationships, and semantic signals. Graph type, architecture, and training/evaluation are not stated.
- **Evaluation metrics:** Not stated in the document.
- **Reported results:** Not stated in the document.
- **Limitations / review points (not author-confirmed):** depends on access to social relationships and text data, which can be incomplete or platform-dependent; sparse graphs; changing behavior; fake accounts that are not automated bots.

---

## 4. Common approaches across the reviewed papers (as described in the document)

The document lists five methodological directions:

1. **Profile-metadata classification with conventional ML models** (Papers 2, 3, 4, 6, 8, 18, and feature selection in 11, 12).
2. **Feature selection** to remove redundant or weak profile attributes (Papers 4, 11, 12).
3. **Behavioral analysis** to capture activity patterns that static profile fields miss (Paper 13; also discussed as a question for Papers 1, 3, 5, 12).
4. **Deep learning** for nonlinear feature interactions (Papers 1, 5, 7, 9, 10, 14).
5. **Graph-based methods** that use relationships between accounts (Papers 15, 16, 17, 19, 20).

The document's own caution: these directions *"should be compared experimentally rather than assumed to improve performance."*

Other common points stated in the document:

- **Two different targets:** 12 papers concern fake/fraudulent/scam profiles; 8 concern automated social bots. The document warns they are related but not the same.
- **Instagram and Twitter dominate** the named platforms. Five papers name Instagram (3, 4, 5, 6, 8) and five name Twitter (10, 12, 15, 16, 17).
- **Ensembles and deep/boosted models appear often** for accuracy; ensembles in Papers 6, 18; boosting (XGBoost) in Papers 6, 18; deep learning in Papers 1, 5, 7, 9, 10, 14.
- **Accuracy is the only metric quoted** in the document (three values), and all values are unverified.

---

## 5. Limitations across the approaches

The document gives these limitations. They are review points, not author-confirmed statements.

| Limitation | Where the document raises it |
|---|---|
| Reliance on static profile attributes; fake accounts can imitate genuine profiles | Papers 1, 3, 12, 14, 15, 16 |
| Dataset-specific results; little proof of cross-platform or cross-time transfer | Papers 1, 2, 3, 4, 6, 11, 12, 13, 14, 15, 16, 18 |
| Class imbalance and risk of optimistic accuracy | Papers 2, 3, 6, 18 |
| Small or poorly described datasets | Papers 6, 5, and the missing dataset details of nearly all 20 papers |
| Possible leakage in resampling (SMOTE) or missing independent test set | Papers 6, 7, 10, 18 |
| Dependence on network/graph data, which may be missing, sparse, private, or manipulated | Papers 15-17, 19, 20 |
| Dependence on text or image modalities, which may be missing or platform-specific | Papers 9, 10, 20 |
| High computational cost of optimization, architecture search, or complex ensembles | Papers 4, 10, 11, 18, 19 |
| Limited interpretability of deep and ensemble models | Papers 1, 5, 7, 9, 14, 18 |
| Target mismatch: bot detection is narrower than all fake profiles | Document note; Papers 8, 15, 16, 17, 19 |
| Labels and label quality are unclear | Papers 2, 3, 8, 15, 16 |

---

## 6. Research gaps stated in the document

The document lists five gaps to investigate. Each is written as a question for the project, not as a proven absence of prior work.

1. **Static profile attributes may be insufficient** when fake accounts imitate genuine users. Test whether behavioral features add measurable value.
2. **Dataset-specific performance may not transfer** across platforms or time periods. Use temporally separated or cross-dataset evaluation where feasible.
3. **Class imbalance can inflate accuracy** or hide poor minority-class recall. Report precision, recall, F1, ROC-AUC, PR-AUC, and confusion matrices.
4. **Graph-based methods depend on relationship data** that may be unavailable, incomplete, or manipulated. Compare graph-aware and profile-only models under consistent splits.
5. **Complex deep-learning and ensemble methods are hard to explain.** Consider feature importance or explainability analysis and measure computational cost.

These are examined in detail in `docs/RESEARCH_GAP_ANALYSIS.md`.

---

## 7. What is missing from the survey, and what is not claimed

### 7.1 Missing details that block quantitative comparison

For a proper comparison table with accuracies, we need for each paper: authors, year, venue, DOI, dataset name/size/balance, features, exact algorithms, test protocol, and all metrics. **None of these is available in the document**, except the partial points listed in Section 2. Until the full papers are read, the project must not:

- rank the papers by performance;
- quote 98.24%, 97.206%, or 99.12% as established results;
- say one method is better than another.

### 7.2 Subject-coverage notes

- **No paper in the survey uses `cresci-stock-2018`.** The dataset's own source papers (Cresci et al., ICWSM 2018 and ACM TWEB 2019) are not part of the 20 reviewed papers. They are recorded as dataset sources in `artifacts/reports/cresci_stock_2018_verification.json`. The survey should add them before final submission.
- **The document does not name any specific Explainable AI method** (for example SHAP or LIME). It only says "feature importance or explainability analysis". So the survey does **not** support a claim that existing work ignores SHAP; it only shows that this draft does not discuss a specific XAI method.
- **Results on the dataset we will use are not in the survey.** Any benchmark comparison with our results must come from the original dataset papers or our own experiments, not from this draft.

---

## 8. Recommended next steps for the survey

1. Open each of the 20 original papers. Fill the missing fields (authors, year, venue, DOI, dataset, features, metrics, results) in a new version of the survey.
2. Correct or confirm the three accuracy values and record the test protocol for each.
3. Separate author-stated limitations from our own critical review.
4. Mark each paper as "fake profile / fake account", "scam profile", or "social bot".
5. Add the two source papers of `cresci-stock-2018` (Cresci et al. 2018, 2019).
6. Add a short section on Explainable AI (for example SHAP and LIME) with primary references, since the current draft has none.
