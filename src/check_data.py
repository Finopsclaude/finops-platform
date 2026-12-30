import sqlite3
import pandas as pd
# Read the Data from the database
conn = sqlite3.connect('data/finops.db')
df = pd.read_sql('SELECT * FROM billing', conn)
conn.close()
# Keep only rows with a negative cost
negative = df[df['EffectiveCost'] < 0].copy()
negative['Issue'] = "Negative effective Cost"
# Save the columns a reviewer's needs
columns = ["Issue", "ServiceName", "ResourceId", "EffectiveCost", "ChargeCategory", "ChargeDescription", "ChargePeriodStart", "ChargePeriodEnd"]
negative[columns].to_csv('reports/exceptions.csv', index=False)
# Print a summary
print("Rows checked:", len(df))
print("Excepions found:", len(negative))
# Second check: tag key with a leading space
bad_tag = df[df["Tags"].str.contains('" org"', na=False, regex=False)].copy()
bad_tag["Issue"] = "Tag key has a leading space"

# Combine both lists
exceptions = pd.concat([negative, bad_tag])
columns = ["Issue", "ServiceName", "EffectiveCost", "Tags",
           "ChargeCategory", "ChargeDescription", "ChargePeriodStart"]
exceptions[columns].to_csv("reports/exceptions.csv", index=False)

print("Rows checked:", len(df))
print("Exceptions found:", len(exceptions))
print("Unique rows affected:", exceptions.index.nunique())