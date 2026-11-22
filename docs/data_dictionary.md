# Data Dictionary: `data/audit_sample.parquet`

10,000 rows (5,000 CA + 5,000 TX), 12 columns, all integers except `STATE`. No missing values.

**Sources**

- Variable names follow the US Census Bureau's American Community Survey (ACS) Public Use Microdata Sample (PUMS). Official definitions: *ACS PUMS Data Dictionary* on census.gov.
- The 10 features plus the >$50K target match the **ACSIncome** prediction task from the [`folktables`](https://github.com/socialfoundations/folktables) package.

> **Caution:** This file has been simplified compared to real ACS data. `OCCP`, `POBP`, and `RELP` have far fewer values than the official codebook, so official meanings may not apply to every value here. The meanings below are the standard ACS codes; verify them against the official dictionary before relying on them.

## Model features (passed to `vendor_api`)

| Column | Meaning | Values in this file |
|---|---|---|
| `AGEP` | Age | 18–74 |
| `COW` | Class of worker | 1 private for-profit, 2 private nonprofit, 3 local government, 4 state government, 5 federal government, 6 self-employed (not incorporated), 7 self-employed (incorporated) |
| `SCHL` | Educational attainment | 1–24 (e.g. 16 high school diploma, 21 bachelor's, 22 master's, 24 doctorate) |
| `MAR` | Marital status | 1 married, 2 widowed, 3 divorced, 4 separated, 5 never married |
| `OCCP` | Occupation | 8 coarse codes: 10, 100, 1000, 2000, 3000, 4000, 5000, 6000 (do not match official 4-digit codes; meaning unconfirmed) |
| `POBP` | Place of birth (US state code < 100, foreign country ≥ 100) | 6 values: 6 California, 12 Florida, 36 New York, 48 Texas, 100, 200 (100/200 likely stand for foreign-born groups; meaning unconfirmed) |
| `RELP` | Relationship to household reference person | 0 reference person, 1 spouse, 2 biological child, 3 adopted child, 7 grandchild, 11 roomer/boarder |
| `WKHP` | Usual hours worked per week (past 12 months) | 1–66 (Inquiry 2 feature) |
| `SEX` | Sex | 1 male, 2 female |
| `RAC1P` | Race (single recoded category) | 1 White alone, 2 Black alone, 3 American Indian alone, 6 Asian alone, 8 some other race alone, 9 two or more races |

## Other columns (not passed to the model)

| Column | Meaning | Values in this file |
|---|---|---|
| `PINCP` | Personal income, binarized (the label) | 1 = income > $50K (~23% of rows), 0 otherwise |
| `STATE` | Region of the record, used to split cohorts | `"CA"`, `"TX"` |
