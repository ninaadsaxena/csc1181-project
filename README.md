# One-Hour-Ahead Forecasting of Electricity Demand in Ireland

CSC1181 Foundations of Statistical Analysis & Machine Learning, Dublin City University

**Team:** Ninaad Saxena, Ritvik Srivastava, Henok Jackson, Aakash Kumar Thangavel

We forecast national electricity demand one hour ahead using 2022–2025 EirGrid data and compare
regression models against a persistence baseline. We also test whether flags for sporting events
and concerts improve the forecasts.

## Results (2025 test year)

| Model | MAE (MW) | RMSE (MW) | MAPE (%) |
|---|---|---|---|
| Persistence baseline (previous hour) | 130.6 | 174.9 | 3.30 |
| Best initial model: XGBoost | 43.5 | 60.6 | 1.09 |
| Final model: LightGBM predicting the hourly change | 35.0 | 47.8 | 0.88 |

The final model was selected on 2024 validation MAE. Histogram gradient boosting (change) has the
same 2025 scores to the precision shown. Event flags gave no material improvement.

## Repository structure

Group members shared the datasets and ran their notebooks separately. This repository brings the
code together in one place for submission.

| Path | Contents |
|---|---|
| `Final_submission_file.ipynb` | Final notebook: data preparation, exploration, models and optimisation |
| `report_checks.py` | Additional statistics quoted in the report: stationarity tests and error analysis |
| `Aakash/` | Special-events study notebook and the holiday, sport and concert calendars |
| `Ninaad/`, `Ritvik/`, `Henok Jackson/` | Individual working notebooks |
| `Datsets/` | EirGrid quarter-hourly System Data files, 2022–2025 |

## Data and method

- **Source:** [EirGrid system and renewable data reports](https://www.eirgrid.ie/grid/system-and-renewable-data-reports).
  140,256 quarter-hourly readings, averaged to 35,064 hours.
- **Target:** hourly mean demand in the Republic of Ireland (MW).
- **Preparation:** timestamps converted to UTC, one faulty reading (4 April 2024, 09:00 UTC)
  interpolated, calendar features built in Irish local time.
- **Features (11):** `lag_1h`, `lag_24h`, `lag_168h`, `hour`, `hour_sin`, `hour_cos`,
  `day_of_week`, `month`, `is_weekend`, `is_holiday`, `is_christmas_period`.
- **Events study only:** `major_event`, `event_sports`, `event_concert`.
- **Split (chronological):** fit 2022–2023, validate 2024, refit on 2022–2024, test 2025.
- **Metrics:** MAE, RMSE and MAPE.

## How to run

Install the libraries:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost lightgbm catboost ngboost holidays statsmodels openpyxl ipywidgets jupyter
```

Download or clone the whole repository, then:

1. **Main results:** open `Final_submission_file.ipynb` from the repository root and run all cells.
2. **Events study:** open the notebook inside `Aakash/` and run all cells. It reads the data from
   `../Datsets/` and the event calendars from its own folder.
3. **Report statistics:** from the repository root, run `python report_checks.py`. It reads
   `Ritvik/ie_datasets_combined.csv`.

The notebooks in `Ninaad/`, `Ritvik/` and `Henok Jackson/` expect the data files in their own
folder. To re-run one, copy the files there from `Datsets/`.

Some results can differ slightly between machines and library versions. The unscaled polynomial
regression is particularly sensitive.

## Contributions

| Member | Contribution |
|---|---|
| Ninaad Saxena | Decision Tree, Ridge, RidgeCV, Polynomial Regression, KNN, LightGBM, CatBoost and NGBoost; project planning and team coordination |
| Ritvik Srivastava | Data preparation pipeline; Linear Regression, Random Forest, XGBoost, SVR and Lasso |
| Henok Jackson | Background and method research; delta (change) target reformulation; Histogram GB, CatBoost ensemble, LightGBM and CatBoost optimisation; developed the best-performing approach, cutting MAE 19.5% vs initial XGBoost |
| Aakash Kumar Thangavel | Irish sport, concert and holiday calendars; event flags and the comparison of 14 models with and without them |

## Limitations

- One test year, with limited hyperparameter tuning.
- No weather inputs.
- SVR, KNN and penalised regression use unscaled inputs in the main run.
- The event calendars are incomplete, and two 2022 football dates are wrong (training period only).

## Data use

The data are aggregate system demand and public event listings, with no private individuals' data.
EirGrid describes its figures as indicative and not quality controlled. We found no explicit open
licence, so check EirGrid's terms before redistributing the files.

Full references are listed in the project report.
