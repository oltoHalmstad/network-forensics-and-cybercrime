"""The experiment in Chapter 10: random flow split against whole sessions kept apart.
Usage: python3 leakage.py. Takes about a minute."""
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import (StratifiedKFold, GroupKFold,
                                     cross_val_predict)
from sklearn.metrics import f1_score

def trial(seed):
    rng = np.random.default_rng(seed)
    sessions, flows = 60, 40
    label = np.repeat([0, 1], sessions // 2)
    trait = rng.normal(0, 3, (sessions, 6))    # the room, not the class
    X, y, group = [], [], []
    for s in range(sessions):
        weak = rng.normal(0.4 * label[s], 1, (flows, 2))   # real signal
        room = trait[s] + rng.normal(0, 0.5, (flows, 6))
        X.append(np.hstack([weak, room]))
        y += [label[s]] * flows
        group += [s] * flows
    X = np.vstack(X)
    y = np.array(y)
    group = np.array(group)

    model = RandomForestClassifier(50, random_state=0)
    a = cross_val_predict(model, X, y,
            cv=StratifiedKFold(5, shuffle=True, random_state=0))
    b = cross_val_predict(model, X, y, cv=GroupKFold(5), groups=group)
    return (f1_score(y, a, average="macro"),
            f1_score(y, b, average="macro"))

scores = np.array([trial(seed) for seed in range(10)])
print("seed    random    grouped")
for seed, (random_f1, grouped_f1) in enumerate(scores):
    print(f"{seed:>4}    {random_f1:.4f}    {grouped_f1:.4f}")
print("Mean", scores.mean(axis=0))
print("Sample SD", scores.std(axis=0, ddof=1))
