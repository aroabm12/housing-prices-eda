from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RAW_PATH = ROOT / "data" / "raw" / "Housing.csv"
OUT_PATH = ROOT / "data" / "processed" / "clean_dataset.csv"