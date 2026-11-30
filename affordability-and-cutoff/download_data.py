"""Download application_train.csv from the Kaggle Home Credit competition.

One-time setup, run before the notebook:
    pip install kaggle
    python download_data.py

Needs:
  1. A Kaggle API token in ~/.kaggle/access_token (or the KAGGLE_API_TOKEN env var)
     (Kaggle -> Settings -> API -> "Create New Token").
  2. The competition rules accepted once in the browser, otherwise Kaggle returns 403:
     https://www.kaggle.com/competitions/home-credit-default-risk/rules
"""

import zipfile
from pathlib import Path

COMPETITION = "home-credit-default-risk"
FILE_NAME = "application_train.csv"
DATA_DIR = Path(__file__).resolve().parent / "data"


def main() -> None:
    target = DATA_DIR / FILE_NAME
    if target.exists():
        print(f"Already downloaded: data/{FILE_NAME}")
        return

    # Imported here because importing kaggle immediately looks for credentials.
    from kaggle.api.kaggle_api_extended import KaggleApi

    DATA_DIR.mkdir(exist_ok=True)
    api = KaggleApi()
    api.authenticate()

    print(f"Downloading {FILE_NAME} from '{COMPETITION}'...")
    api.competition_download_file(COMPETITION, FILE_NAME, path=DATA_DIR, quiet=False)

    # Kaggle usually sends the file zipped (application_train.csv.zip).
    zipped = DATA_DIR / f"{FILE_NAME}.zip"
    if zipped.exists():
        with zipfile.ZipFile(zipped) as zf:
            zf.extract(FILE_NAME, DATA_DIR)
        zipped.unlink()

    size_mb = target.stat().st_size / 1e6
    print(f"Done: data/{FILE_NAME} ({size_mb:.0f} MB)")


if __name__ == "__main__":
    main()
