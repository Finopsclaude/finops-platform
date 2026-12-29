import sqlite3
import pandas as pd
df = pd.read_csv('data/focus_sample.csv')
conn = sqlite3.connect('data/finops.db')
df.to_sql('billing', conn, if_exists='replace', index=False)
print(pd.read_sql('SELECT COUNT(*) AS row_count FROM billing', conn))
conn.close()