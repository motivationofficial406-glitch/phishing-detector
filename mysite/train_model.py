"""Rebuilds polls/model.json.gz from ../Phishing.csv (same settings as Phishing.ipynb).

Only needed if you change the data. Requires: pip install pandas scikit-learn
"""
import gzip
import json
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

HERE = Path(__file__).resolve().parent
FEATURES = ['NumDots', 'PathLevel', 'NumDash', 'NumSensitiveWords', 'PctExtHyperlinks',
            'PctExtResourceUrls', 'InsecureForms', 'PctNullSelfRedirectHyperlinks',
            'FrequentDomainNameMismatch', 'SubmitInfoToEmail', 'IframeOrFrame']

data = pd.read_csv(HERE.parent / 'Phishing.csv')
X_train, X_test, y_train, y_test = train_test_split(
    data[FEATURES], data['CLASS_LABEL'], test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=250, n_jobs=-1, random_state=42)
model.fit(X_train, y_train)
print(f'Test accuracy: {model.score(X_test, y_test):.2%}')

trees = []
for estimator in model.estimators_:
    t = estimator.tree_
    counts = t.value[:, 0, :]
    phishing = counts[:, 1] / counts.sum(axis=1)
    trees.append([t.feature.tolist(), t.threshold.tolist(), t.children_left.tolist(),
                  t.children_right.tolist(), phishing.tolist()])

with gzip.open(HERE / 'polls' / 'model.json.gz', 'wt', encoding='utf-8') as f:
    json.dump({'features': FEATURES, 'trees': trees}, f)
