import duckdb

con = duckdb.connect()

# show columns
print(con.execute("DESCRIBE listings").df().to_string())

# the first problem that the price is in form $1,234.00
print(con.execute("SELECT price FROM listings LIMIT 5").df())

# median price
query = """
    SELECT
        neighbourhood_cleansed AS district,
        COUNT(*) AS n_lisings,
        ROUND(MEDIAN(CAST(REPLACE(REPLACE(price, '$', ''), ',', '') AS DOUBLE)), 0) AS median_price
    FROM listings
    WHERE price IS NOT NULL
    GROUP BY disctict
    ORDER BY n_lisings DESC
    LIMIT 10
"""

print(con.execute(query).df())