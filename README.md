# SMRA Project · Survival analysis dashboard (teams of 2)

Build a complete survival analysis for your **project dataset** (Moodle: *Choose your dataset for the
project*) and present it in an interactive dashboard.

## Requirements

- Dataset: your project dataset from `smra_data.catalog(purpose="project")` (real or hard synthetic).
  Read the datasheet - project datasets contain **more and harder problems** than the assignment datasets
  (e.g. competing risks, delayed entry, informative censoring, sensor drift, irregular measurements,
  unit mix-ups, very low event rates).
- At least **2 survival models**: one simple (e.g. Cox) and one complex (e.g. RSF, gradient boosting, DeepSurv)
- Evaluation with at least **two metrics** and a justified model choice
- **Dashboard** (Streamlit template in `app/app.py`): data analysis + survival prediction for user input
- Documentation: this README (replace this text), markdown in the notebooks, AI usage declaration
- **Meaningful commits by both team members** over the whole project period
- Presentation (15 min incl. live demo) in the last unit - attendance is mandatory

## Structure

| Path | Content |
|---|---|
| `notebooks/01_eda.ipynb` | EDA template |
| `notebooks/02_models.ipynb` | models + evaluation, saves `models/model.joblib` |
| `src/features.py` | preprocessing shared by notebooks and dashboard (learned on training data only) |
| `app/app.py` | Streamlit dashboard template |

Run the dashboard in the Codespace:

```bash
uv run streamlit run app/app.py
```

## Grading (60 points)

| Part | Points |
|---|---|
| Algorithms: simple model (3), complex model (4), comparison (3) | 10 |
| Dashboard - data analysis: overview (3), survival plots (4), usability (3) | 10 |
| Dashboard - prediction: input (4), model selection/display (3), visualisation (3) | 10 |
| Documentation: code (3), README (4), interpretation of results (3) | 10 |
| GitHub Codespace: commit history of both members (4), runnable code (6) | 10 |
| Presentation: structure, participation, dataset insights, live demo, conclusion | 10 |
