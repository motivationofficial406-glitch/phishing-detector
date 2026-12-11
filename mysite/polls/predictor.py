"""Runs the trained random forest in plain Python (no NumPy or scikit-learn needed)."""
import gzip
import json
import struct
from functools import lru_cache
from pathlib import Path

MODEL_FILE = Path(__file__).resolve().parent / 'model.json.gz'


@lru_cache(maxsize=1)
def load_model():
    with gzip.open(MODEL_FILE, 'rt', encoding='utf-8') as f:
        return json.load(f)


def predict(values):
    """values: dict of feature name -> number. Returns True for phishing."""
    model = load_model()
    # scikit-learn compares inputs as 32-bit floats, so do the same.
    row = [struct.unpack('f', struct.pack('f', values[name]))[0] for name in model['features']]
    total = 0.0
    for feature, threshold, left, right, value in model['trees']:
        node = 0
        while left[node] != -1:
            node = left[node] if row[feature[node]] <= threshold[node] else right[node]
        total += value[node]
    return total / len(model['trees']) > 0.5
