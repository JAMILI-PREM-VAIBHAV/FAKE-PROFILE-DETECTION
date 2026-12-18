# Fake Profile Detection on Social Media Platforms Using Machine Learning and Explainable AI

Academic project. The system detects fake social media profiles with machine learning. It also explains each prediction with Explainable AI (SHAP).

**Status:** Phase 2 - planning and project skeleton. No dataset, model, or application code yet.

## Repository

- GitHub: https://github.com/JAMILI-PREM-VAIBHAV/FAKE-PROFILE-DETECTION
- Default branch: `main`

## Planned folder structure

Folders are created only when real work starts, so the repo stays clean.

```
data/raw/          downloaded real-world dataset (not committed)
data/interim/      temporary data (not committed)
data/processed/    cleaned data for training (not committed)
notebooks/         exploratory data analysis
src/features/      cleaning and feature engineering
src/models/        training, tuning, evaluation
src/xai/           global and local explanations (SHAP)
backend/           FastAPI app: predictions, explanations, batch upload
frontend/          React app with the 7 required modules
artifacts/         saved model, metrics JSON, SHAP data
tests/             tests
docs/              report material, diagrams, screenshots
```

## Project documents

- [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) - current phase, completed tasks, pending tasks, status
- [DECISIONS.md](DECISIONS.md) - technical decision log

## How to run

Nothing runs yet. Setup and run steps will be added here as each module is built.

## Rules for this repo

- Do not commit `.env` files, API keys, passwords, or personal tokens.
- Do not commit raw datasets or large model files (see `.gitignore`).
- All reported numbers must come from real script runs on real data.
