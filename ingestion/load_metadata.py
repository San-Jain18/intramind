import pandas as pd

import config


def load_metadata():
    """Return one dict per row of master.csv, with empty cells as ''."""
    return pd.read_csv(config.METADATA_CSV, dtype=str).fillna("").to_dict(orient="records")


def get_pdf_path(row):
    """Return where this row's PDF is inside our own data/files folder."""
    link = row["Link"].strip()
    if "data/files/" in link:
        return config.FILES_DIR / link.split("data/files/")[-1]
    return config.FILES_DIR / row["Lvl 1 Folder name"].strip() / link