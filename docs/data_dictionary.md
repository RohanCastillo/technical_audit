# Data Dictionary: `data/audit_sample.parquet`

10,000 rows (5,000 CA + 5,000 TX), 12 columns. No missing values. The 10 features are stored as `float64` but all hold whole numbers; `PINCP` is an integer and `STATE` is a string.

> **Data version:** This describes the corrected real Census data the professor released on 2026-11-27 (`data.zip`). The first version of the data was synthetic by mistake; results made with it should be regenerated.

**Sources**

- Variable names follow the US Census Bureau's American Community Survey (ACS) Public Use Microdata Sample (PUMS). Official definitions: *ACS PUMS Data Dictionary* on census.gov.
- The 10 features plus the >$50K target match the **ACSIncome** prediction task from the [`folktables`](https://github.com/socialfoundations/folktables) package.

> **Caution:** The meanings below are the standard ACS codes. Verify them against the official PUMS dictionary for the survey year before relying on them in the report.

## Model features (passed to `vendor_api`)

| Column | Meaning | Values in this file |
|---|---|---|
| `AGEP` | Age | 17–94 |
| `COW` | Class of worker | 1 private for-profit, 2 private nonprofit, 3 local government, 4 state government, 5 federal government, 6 self-employed (not incorporated), 7 self-employed (incorporated), 8 working without pay in a family business |
| `SCHL` | Educational attainment | 1–24 (e.g. 16 high school diploma, 21 bachelor's, 22 master's, 24 doctorate) |
| `MAR` | Marital status | 1 married, 2 widowed, 3 divorced, 4 separated, 5 never married |
| `OCCP` | Occupation (Census occupation code) | 489 distinct codes, 10–9830 (e.g. 10 chief executives and legislators, 9830 military, rank not specified). Look codes up in the official occupation code list |
| `POBP` | Place of birth | 178 distinct codes, 1–527. Codes below 100 are US states and territories (e.g. 6 California, 48 Texas); 100 and above are foreign countries. About 73% of rows were born in the US |
| `RELP` | Relationship to household reference person | 0 reference person, 1 spouse, 2 biological child, 3 adopted child, 4 stepchild, 5 sibling, 6 parent, 7 grandchild, 8 parent-in-law, 9 child-in-law, 10 other relative, 11 roomer/boarder, 12 housemate/roommate, 13 unmarried partner, 14 foster child, 15 other nonrelative, 16 institutional group quarters, 17 non-institutional group quarters |
| `WKHP` | Usual hours worked per week (past 12 months) | 1–99 (99 means 99 or more hours). Inquiry 2 feature |
| `SEX` | Sex | 1 male, 2 female |
| `RAC1P` | Race (single recoded category) | 1 White alone, 2 Black alone, 3 American Indian alone, 5 American Indian and Alaska Native (tribes specified or not specified), 6 Asian alone, 7 Native Hawaiian and Other Pacific Islander alone, 8 some other race alone, 9 two or more races |

## Other columns (not passed to the model)

| Column | Meaning | Values in this file |
|---|---|---|
| `PINCP` | Personal income, binarized (the label) | 1 = income > $50K (~39% of rows: CA 41%, TX 38%), 0 otherwise |
| `STATE` | Region of the record, used to split cohorts | `"CA"`, `"TX"` |

## Notes

- Only 1,390 of the 3,912 possible `OCCP` × `COW` combinations occur in the data, so shuffling either column independently can create combinations with no support (Inquiry 1).
- `vendor_api` ignores the `PINCP` and `STATE` columns if they are passed in, but passing only the 10 features makes the input explicit.
