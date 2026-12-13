from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "airbnb.duckdb"
LISTINGS = ROOT / "data" / "raw" / "listings.csv.gz"
REVIEWS = ROOT / "data" / "raw" / "reviews.csv.gz"

con = duckdb.connect(str(DB_PATH))

con.execute(f"""
    CREATE OR REPLACE TABLE listings AS
    SELECT * FROM read_csv_auto('{LISTINGS}', sample_size=-1)
""")

con.execute(f"""
    CREATE OR REPLACE TABLE reviews AS
    SELECT * FROM read_csv_auto('{REVIEWS}', sample_size=-1)
""")

print(con.execute("SELECT * FROM listings").fetchone())
print(con.execute("SELECT * FROM reviews").fetchone())
con.close()