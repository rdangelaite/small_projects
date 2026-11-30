"""Helper functions for the affordability and cutoff report.

Reused from the original Home Credit project (DS_M3_S4_Home_Credit):
- hypothesis_tests_f, plot_roc_curve: copied unchanged from scripts.py.
- prepare_features: a trimmed version of preprocess_app from Part_4_Models.ipynb.

New for this report: one_in (turns a rate into "1 in N" wording).
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from sklearn.metrics import roc_curve, auc


# ---------------------------------------------------------------------------
# New helpers
# ---------------------------------------------------------------------------

def one_in(rate: float) -> str:
    """Turn a rate into plain words, e.g. 0.08 -> '1 in 12'."""
    return f"1 in {round(1 / rate)}"


def prepare_features(data: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the application data and add the ratio features.

    Trimmed from preprocess_app in Part 4: the same clean-up steps and ratios,
    but no one-hot encoding or column dropping, because LightGBM can read
    text columns directly when they are stored as pandas 'category'.
    """
    df = data.copy()

    # 365243 days (~1000 years) is a placeholder for "not employed", not a real value.
    df['DAYS_EMPLOYED'] = df['DAYS_EMPLOYED'].replace(365243, np.nan)
    df['OWN_CAR_AGE'] = df['OWN_CAR_AGE'].replace(64, np.nan)

    # A few incomes are unrealistic (above 20 million): replace them with the median.
    realistic_median = df.loc[df['AMT_INCOME_TOTAL'] < 2e7, 'AMT_INCOME_TOTAL'].median()
    df.loc[df['AMT_INCOME_TOTAL'] > 2e7, 'AMT_INCOME_TOTAL'] = realistic_median

    # Affordability ratios (the first three come from Part 4).
    df['ANNUITY_INCOME_RATIO'] = df['AMT_ANNUITY'] / df['AMT_INCOME_TOTAL']
    df['ANNUITY_CREDIT_RATIO'] = df['AMT_ANNUITY'] / df['AMT_CREDIT']
    df['GOODS_CREDIT_RATIO'] = df['AMT_GOODS_PRICE'] / df['AMT_CREDIT']
    df['CREDIT_INCOME_RATIO'] = df['AMT_CREDIT'] / df['AMT_INCOME_TOTAL']

    df['AGE_YEARS'] = (-df['DAYS_BIRTH']) // 365
    df['YEARS_EMPLOYED'] = -df['DAYS_EMPLOYED'] / 365

    # Text columns -> category, so LightGBM handles them without one-hot encoding.
    for col in df.select_dtypes(include='object').columns:
        df[col] = df[col].astype('category')

    return df


# ---------------------------------------------------------------------------
# Copied unchanged from scripts.py
# ---------------------------------------------------------------------------

def hypothesis_tests_f(
    x: pd.Series, y: pd.Series, p: float = 0.05, name_x: str = '', name_y: str = '', test: list = ['t']
) -> None | float:
    '''
    This function takes two populations for statistical comparison and prints
    95% confidence intervals and if they overlap and a statistical test.

    By default the function returns t test, however it can be set to return
    Mann-Whitney U test and Median test and their results, by entering a list
    with desired tests as an argument to the function:
    - to get t test (the default) the list is set to ['t']
    - to get Mann-Whitney U, the list should be set to ['mw']
    - to get Median test - ['m']
    - to get all of the tests set the list to ['t', 'mw', 'm']

    It needs two panda series as argument.
    Significance value by default is set to 0.05, but can be changed.
    Confidence intervals can be named according to taken datasets for clarity.

    If there is only one test done the function returns p value.
    '''

    print('95% confidence intervals:')
    print()
    print(name_x)
    conf_int_x = stats.t.interval(0.95, df=len(x) - 1, loc=x.mean(), scale=x.sem())
    print(conf_int_x)

    print(name_y)
    conf_int_y = stats.t.interval(0.95, df=len(y) - 1, loc=y.mean(), scale=y.sem())
    print(conf_int_y)
    conf_int_x = pd.Interval(conf_int_x[0], conf_int_x[1])
    conf_int_y = pd.Interval(conf_int_y[0], conf_int_y[1])
    overlap = conf_int_x.overlaps(conf_int_y)
    if overlap:
        print('Intervals overlap.')
    else:
        print('Intervals do not overlap.')
    print()

    print(f'Set p value is {p}.')
    print()

    if 't' in test:
        result = stats.ttest_ind(x, y)
        print(result)
        if result[1] < p:
            print('t test results are statistically significant')
        else:
            print('t test results are not statistically significant')
        print()

    if 'mw' in test:
        result = stats.mannwhitneyu(x, y)
        print(result)
        if result[1] < p:
            print('Mann-Whitney U test results are statistically significant')
        else:
            print('Mann-Whitney U test results are not statistically significant')
        print()

    if 'm' in test:
        result = stats.median_test(x, y)
        print(result)
        if result[1] < p:
            print('Median test results are statistically significant')
        else:
            print('Median test results are not statistically significant')

    if len(test) == 1:
        return result[1]
    else:
        return None


def plot_roc_curve(
    y: pd.Series, y_probs: pd.Series, model_name: str = "Model", color: str = "#036264", alpha: float = 1
) -> float:
    """
    Plots the ROC curve and computes AUC for a given model and dataset.

    Parameters
    ----------
    y : pd.Series
        True binary labels.
    y_probs : pd.Series
        Predicted probabilities for the positive class.
    model_name : str, optional
        Name of the model (for labeling the plot). Default is 'Model'.
    color : str, optional
        Color for the ROC line. Default is '#036264'.
    alpha: float, optional
        The parameter that controls the transparency level of a plot.

    Returns
    -------
    roc_auc : float
        Area under the ROC curve (AUC score).
    """

    # Compute ROC curve and AUC
    fpr, tpr, _ = roc_curve(y, y_probs)
    roc_auc = auc(fpr, tpr)

    # Plot ROC curve
    plt.figure(figsize=(8, 6))
    plt.plot(fpr, tpr, color=color, lw=2, label=f'{model_name} (AUC = {roc_auc:.3f})')
    plt.plot([0, 1], [0, 1], color='#11302a', linestyle='--', lw=2, alpha=alpha)
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('Receiver Operating Characteristic (ROC) Curve')
    plt.legend(loc="lower right")
    plt.grid(True)
    plt.show()

    return roc_auc
