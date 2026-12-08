# SMRA Project · Survival analysis dashboard (teams of 2)

Build a complete survival analysis for your **project dataset** (Moodle: *Choose your dataset for the
project*) and present it in an interactive dashboard.

## Team and dates

1. **Choose your dataset in Moodle** (*Choose your dataset for the project*). Each dataset can be taken by two
   students - the two of you are a team. A team of three is possible after asking the lecturer.
2. **Accept the project in Classroom 50.** The first member creates the team and names it after the dataset ID
   (e.g. `P-MED-53`), the second member joins this team. You share one repository.
3. **Due:** 18 January 2027, 23:59 (CET) - the last push before the deadline counts.
   **Presentation:** 19 January 2027 (15 min incl. live demo, attendance is mandatory).

## Requirements

- Dataset: your project dataset from `smra_data.catalog(purpose="project")` (real or hard synthetic).
  Read the datasheet - project datasets contain **more and harder problems** than the assignment datasets
  (e.g. competing risks, delayed entry, informative censoring, sensor drift, irregular measurements,
  unit mix-ups, very low event rates).
- At least **2 survival models**: one simple (e.g. Cox) and one complex (e.g. RSF, gradient boosting, DeepSurv)
- Evaluation with at least **two metrics** and a justified model choice
- **Dashboard** (Streamlit template in `app/app.py`): data analysis + survival prediction for user input
- Documentation: this README (replace this text) and markdown in the notebooks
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

## Dashboard checklist

| Page | Should show |
|---|---|
| Data | size, number of events, share censored, follow-up time, missing values, distributions of the main features |
| Survival | Kaplan-Meier curves with a choice of the grouping column (with at-risk numbers or confidence band) |
| Models | both models side by side: C-index train / test, a second metric (e.g. Brier score), what the numbers mean |
| Prediction | input of the features, predicted survival curve, risk in words (e.g. "40 % chance to fail within 1 year"), choice of the model |
| Optional | what-if: change one input and see the curve move; a maintenance or treatment recommendation with your numbers |

## Presentation (15 min)

1. The question and the dataset (what is an event, how much is censored, which problems did you find?)
2. One insight from the analysis that surprised you
3. The two models: why these two, how they compare (with numbers)
4. Live demo of the dashboard
5. Conclusion: a recommendation with numbers, limitations, what you would do next

Both members present a part.

## Typical pitfalls (from previous years' projects)

| Pitfall | Better |
|---|---|
| features built or missing values filled on the full data before the split | split first, learn every step on the training data (`src/features.py`) |
| rows of the same unit in train and test (long data) | split by unit ID |
| measurements after the prediction time used as features | use only what is known at that time |
| dashboard works on one laptop only (absolute paths, missing packages) | relative paths, all packages in `pyproject.toml`, test in a fresh Codespace |
| "Cox 0.68, RSF 0.72" and nothing more | say what the difference means and why you choose one model |
| prediction page shows a single risk number | show the survival curve and explain the risk in words |
| one member makes almost all commits | split the work, both commit regularly with meaningful messages |

## Grading (60 points)

| Part | Points |
|---|---|
| Algorithms: simple model (3), complex model (4), comparison (3) | 10 |
| Dashboard - data analysis: overview (3), survival plots (4), usability (3) | 10 |
| Dashboard - prediction: input (4), model selection/display (3), visualisation (3) | 10 |
| Documentation: code (3), README (4), interpretation of results (3) | 10 |
| GitHub Codespace: commit history of both members (4), runnable code (6) | 10 |
| Presentation: structure, participation, dataset insights, live demo, conclusion | 10 |
