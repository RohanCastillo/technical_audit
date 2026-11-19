# Project 1: Technical Audit of Commercial Labor-Income Scoring Models

> **Target Audience:** Undergraduate Student Teams (Group 1)  
> **Evaluation Mode:** 4-Week Technical Audit, Report, and Oral Defense  
> **Provided Data:** `data/audit_sample.parquet` (10,000 real US Census records across CA and TX)  
> **Model Access:** `vendor_api` black-box scoring service

---

## Environment Setup (Using `uv`)

This course uses **`uv`** as the standard package and environment manager. It creates isolated environments and installs dependencies in 2–3 seconds.

### 1. Install `uv` (One-time setup if needed)
* **macOS / Linux**:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
* **Windows (PowerShell)**:
  ```powershell
  powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

### 2. Create and Activate Your Environment
From inside this project folder:
```bash
# Create the environment (Python 3.12, required by vendor_api.pyc),
# install dependencies, and install src/xai_audit in editable mode
uv sync --python 3.12

# Optional: activate the environment (or prefix commands with `uv run`)
source .venv/bin/activate       # On macOS / Linux
# .venv\Scripts\activate        # On Windows
```

### 2. Verify Vendor API Connectivity
```python
import pandas as pd
import vendor_api

df_audit = pd.read_parquet("data/audit_sample.parquet")
probs = vendor_api.predict_proba(df_audit)
print("Vendor API successfully initialized. Sample shape:", probs.shape)
```

---

## 4-Week Milestone Timeline

* **Week 1 (Exploration & Baseline)**: Load `audit_sample.parquet`. Inspect feature distributions. Run baseline predictions through `vendor_api` and map baseline score distributions.
* **Week 2 (The Shuffling Vulnerability)**: Implement independent feature shuffling. Empirically quantify the rate of impossible feature pairings created in `OCCP` vs. `COW`.
* **Week 3 (First-Principles Implementation)**: Write the custom localized difference accumulation algorithm in pure NumPy. Verify that the response curve is properly centered.
* **Week 4 (Synthesis & Presentation)**: Contrast your custom estimator against standard marginal approaches across the two regional cohorts (CA vs. TX). Finalize your report (`project_brief.qmd`) and slide deck.

---

## Final Deliverables

1. **Completed Computational Report**: A fully executed Quarto document (`project_brief.html`) containing all code, derivations, figures, and written interpretations.
2. **Team Presentation & Defense**: A 15-minute presentation defending your findings before the class and responding to cross-examination from peer review teams.
3. **Peer Review Evaluation**: Completed peer review sheet evaluating an assigned peer group's presentation.

