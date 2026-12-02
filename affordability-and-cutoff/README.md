# Can we spot risky loans before we approve them?

A 5-minute business report built on the Home Credit loan data. It reuses code from my earlier, larger project ([DS_M3_S4_Home_Credit](https://github.com/rdangelaite/rdangelaite_Turing_projects/tree/main/DS_M3_S4_Home_Credit)) and turns it into one focused question with a recommendation.

**Open [`affordability_and_cutoff.ipynb`](affordability_and_cutoff.ipynb) to read the report.** GitHub shows it with all charts, so you don't need to run anything.

## About this project

This is a small practice project. I took my earlier, larger Home Credit project and turned it into a short report: one business question, three findings and a recommendation, readable in about 5 minutes.

To keep it small, I reused what I already had instead of starting over:

- **Data:** the same Kaggle Home Credit data, but only the main application table and a random sample of 50,000 of its 307,511 loans. The sample is representative: 8.0% of its loans had payment problems, compared with 8.1% in the full data.
- **Code:** the data clean-up, the statistical test, the chart functions and the tuned LightGBM settings all come from the earlier project (`helpers.py` notes what was copied).

| | Earlier project | This project |
|---|---|---|
| Goal | Build and deploy a model that predicts payment problems | Answer one business question and recommend an action |
| Data | 7 tables: applications, credit bureau, previous loans, card and instalment payments | 1 table: applications |
| Loans used | All 307,511 | Random sample of 50,000 |
| Work | 4 notebooks: exploration, statistical tests, model tuning, cloud deployment | 1 notebook |
| Model | XGBoost and LightGBM, tuned with Optuna | LightGBM with the earlier settings, no new tuning |
| Model quality (AUC) | 0.765 with application data, 0.78 with all tables | 0.75 |
| Written for | Technical readers | Non-technical readers |

The model here scores a little lower because it learns from fewer loans and fewer tables. It is still clearly good enough to show the pattern, so if anything the results are on the cautious side.

## The question

About 1 in 12 loans runs into payment problems. Can we see this coming when the application arrives, and what should we do about it?

## Key results

- **Loan payment compared with income is a weak warning sign.** Problem rates stay between 7% and 9% whatever share of income the payment takes.
- **A risk score built from the whole application sorts clients well.** About 1 in 4 of the riskiest 10% had problems, compared with about 1 in 94 of the safest 10%.
- **The score is about 3 times as useful as a payment rule.** Turning away the riskiest 10% by score avoids about a third of problem loans; the payment rule avoids about 1 in 10.
- **Recommendation:** three zones: decline (riskiest 10%), manual review (next 20%), approve automatically (other 70%), tested on a small share of new applications first.

## How to run it

```bash
pip install -r requirements.txt
jupyter lab affordability_and_cutoff.ipynb
```

The notebook downloads the data the first time it runs (`download_data.py`). This needs:

1. A Kaggle API token (Kaggle → Settings → API → "Create New Token").
2. The competition rules accepted once in the browser: <https://www.kaggle.com/competitions/home-credit-default-risk/rules>

The data is not stored in this repository: Kaggle's competition rules don't allow sharing it, and the file is too large for GitHub.

Tested with Python 3.12.

## Files

| File | What it does |
|---|---|
| `affordability_and_cutoff.ipynb` | The report |
| `helpers.py` | Data clean-up and chart/test functions, mostly reused from the original project |
| `download_data.py` | Downloads `application_train.csv` from Kaggle into `data/` |

## Data and method in brief

- Kaggle [Home Credit Default Risk](https://www.kaggle.com/competitions/home-credit-default-risk) data, `application_train.csv`: a random sample of 50,000 of the 307,511 loans.
- "Payment problems" means the client was late on at least one early instalment, not that they never repaid.
- The risk score is a LightGBM model using the settings tuned in the original project, trained on 70% of the sample and tested on the other 30% (AUC 0.75).
