import pandas as pd
from scraper.config import OUTPUT_CSV, OUTPUT_JSON

def export_data(data):
    df = pd.DataFrame(data)
    df.to_csv(OUTPUT_CSV, index=False)
    df.to_json(OUTPUT_JSON, orient="records", indent=2)
