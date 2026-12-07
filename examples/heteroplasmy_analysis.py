"""
Example analysis: Heteroplasmy distribution scenarios.

This script loads synthetic heteroplasmy data, computes bulk vs cell-level statistics,
and illustrates how bulk mean can mask population heterogeneity.
"""
import pandas as pd
from src.analysis import mean_heteroplasmy, heteroplasmy_threshold_fraction

# Load synthetic heteroplasmy data
df = pd.read_csv("data/synthetic_heteroplasmy.csv")
for group in df['group'].unique():
    sub = df[df['group']==group]['heteroplasmy_fraction']
    mean_val = mean_heteroplasmy(sub)
    frac_high = heteroplasmy_threshold_fraction(sub, threshold=0.7)
    print(f"Group: {group}")
    print(f"  Cells above 70% heteroplasmy: {frac_high*100:.1f}%")
    print(f"  Bulk mean heteroplasmy: {mean_val*100:.1f}%")
