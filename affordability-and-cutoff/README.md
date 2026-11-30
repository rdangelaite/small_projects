[README.md](https://github.com/user-attachments/files/35639393/README.md)
# Can we spot risky loans before we approve them?

A 5-minute business report built on the Home Credit loan data. It reuses code from my earlier, larger project ([DS_M3_S4_Home_Credit](https://github.com/rdangelaite/rdangelaite_Turing_projects/tree/main/DS_M3_S4_Home_Credit)) and turns it into one focused question with a recommendation.

**Open [`affordability_and_cutoff.ipynb`](affordability_and_cutoff.ipynb) to read the report.** GitHub shows it with all charts, so you don't need to run anything.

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
