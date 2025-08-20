import csv, os, time, logging
from tenacity import retry, stop_after_attempt, wait_exponential

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

API_URL = os.getenv("API_URL", "https://example.com/api/d365-items")
API_TOKEN = os.getenv("API_TOKEN", "REPLACE_ME")

@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=8))
def upsert_row(row: dict) -> None:
    # TODO: replace with real D365 BC API call
    time.sleep(0.05)
    logging.info("migrated item %s", row.get("ItemNo"))

def run():
    with open("sample-data/items.csv", newline="") as f:
        for row in csv.DictReader(f):
            upsert_row(row)

if __name__ == "__main__":
    run()
