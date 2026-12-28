# Data quality notes: FOCUS 1.0 sample, September 2024
- 1000 rows, USD only
- BilledCost 20.52, EffectiveCost 14.98 (gap 5.54, to investigate)
- Azure Machine Learning total is negative (-0.15)
- Many services have zero EffectiveCost
- Inconsistent service names (COMPUTE, NETWORK, BLOCK_STORAGE)
- Azure ML negative total is mainly one VM row (-1 hour, -0.149); not labelled as a correction, cause unconfirmed
- Tag key " org" has a leading space