# SMRA Project · Survival analysis dashboard (teams of 2)

Analyse your **project dataset** with survival methods and build an interactive **dashboard** that explains the data
and predicts survival for new units. How you structure the work (notebooks, scripts, folders) is up to you.

## Team and dates

1. **Choose your dataset in Moodle** (*Choose your dataset for the project*). Two students per dataset - the two of
   you are a team. A team of three is possible after asking the lecturer.
2. **Accept the project in Classroom 50.** The first member creates the team and names it after the dataset ID
   (e.g. `P-MED-53`), the second member joins it. You share one repository.
3. **Due:** 18 January 2027, 23:59 (CET) - the last push before the deadline counts.
4. **Presentation:** 19 January 2027, 15 minutes per team incl. a live demo; both members present, attendance is
   mandatory.

## Task - minimum requirements

- **Data:** your project dataset (`smra_data.load("<ID>")`, datasheet: `smra_data.show_datasheet("<ID>")`). Project
  datasets contain more and harder problems than the assignment datasets - find them and decide how to handle them.
- **Models:** at least **two** survival models - a simple one (e.g. Cox) and a complex one (e.g. random survival
  forest, gradient boosting, DeepSurv).
- **Evaluation:** at least **two** metrics and a justified choice of the model you would use.
- **Dashboard:** data analysis (overview, survival curves) **and** a prediction for user input. Any framework
  (Streamlit, Dash, Gradio, ...).
- **Documentation:** replace this README with yours: question, dataset, decisions, results with numbers, how to
  start the dashboard.

## Three rules

1. **No leakage:** split first and learn every step on the training data; use only what is known at the time of the
   prediction.
2. **It runs:** the dashboard starts in a fresh Codespace with the one command written in your README. Add packages
   with `uv add <package>` so that they are in `pyproject.toml`.
3. **Both commit:** both members commit regularly with meaningful messages.

## Grading (60 points)

| Part | Points |
|---|---|
| Algorithms: simple model (3), complex model (4), comparison (3) | 10 |
| Dashboard - data analysis: overview (3), survival plots (4), usability (3) | 10 |
| Dashboard - prediction: input (4), model selection/display (3), visualisation (3) | 10 |
| Documentation: code (3), README (4), interpretation of results (3) | 10 |
| GitHub Codespace: commit history of both members (4), runnable code (6) | 10 |
| Presentation: structure, participation, dataset insights, live demo, conclusion | 10 |
