"""Starter for Lab 10.1. Needs pandas and scikit-learn.
Prints macro F1 with a random split and with whole sessions kept out of training."""
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score
from sklearn.model_selection import GroupShuffleSplit, ShuffleSplit
d = pd.read_csv("flows_ml.csv"); y = d.label
SETS = {"all columns": ["duration_s", "mean_len_out", "mean_len_in", "mean_gap_s", "ttl", "dport", "window"],
        "flow behaviour only": ["duration_s", "mean_len_out", "mean_len_in", "mean_gap_s"]}
for name, cols in SETS.items():
    for how, split in (("random rows", ShuffleSplit(5, test_size=.25, random_state=1)), ("whole sessions", GroupShuffleSplit(5, test_size=.25, random_state=1))):
        r = [f1_score(y.iloc[b], RandomForestClassifier(200, random_state=1).fit(d[cols].iloc[a], y.iloc[a]).predict(d[cols].iloc[b]), average="macro", labels=y.iloc[b].unique()) for a, b in split.split(d, y, d.session)]
        print(f"{name:22}{how:16} mean {sum(r)/5:.3f}   lowest {min(r):.3f}   highest {max(r):.3f}")
