# Data Dictionary

This file describes the synthetic data used in the repository.

## `data/synthetic_heteroplasmy.csv`

- **cell_id:** Integer. Unique cell/sample identifier.
- **heteroplasmy_fraction:** Float [0,1]. Simulated fraction of mutant mtDNA per cell.
- **group:** Categorical. Labels two hypothetical scenarios:
  - `"Uniform"`: Cells generated around a consistent heteroplasmy level.
  - `"Bimodal"`: Cells split between low and high heteroplasmy (e.g. half 0%, half ~100%).

This dataset is used by `examples/heteroplasmy_analysis.py` to illustrate how bulk averages can be ambiguous.

## `data/synthetic_time_series.csv`

- **time:** Integer. Discrete timepoint index of simulation.
- **condA:** Float. Simulated structural metric (e.g. inter-domain distance) under Condition A.
- **condB:** Float. Simulated structural metric under Condition B.

These values are random walks around sine/cosine waves. They are used by `examples/structural_time_series.py` to demonstrate time-series analysis (means, correlation).

