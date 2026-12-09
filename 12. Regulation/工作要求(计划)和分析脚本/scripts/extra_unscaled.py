# -*- coding: utf-8 -*-
"""补充测量：不做标准化时惩罚落在哪里（对应课件第 20 页第 2 句）。

与 E1 使用完全相同的划分（seed=42，341/114/114）与模型设置，唯一区别是
Pipeline 里不放 StandardScaler。结果写入 report/results/E1-unscaled.csv。

课程脚本 run_experiments.py 未包含此项，故单独成文件；数字只用于报告中的
一句对照，不改变 E1 的主表。
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression  # noqa: F401  (CompatibleLR 为其子类)
from sklearn.metrics import brier_score_loss, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

HERE = Path(__file__).resolve().parent
LOCAL_LESSON = HERE.parents[1]
sys.path.insert(0, str(HERE))

from compat_sklearn import LogisticRegression as CompatLR  # noqa: E402

SEED = 42
FEATURES_EXCLUDED = {"sample_id", "malignant", "split"}


def load_wdbc(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    columns = [c for c in rows[0] if c not in FEATURES_EXCLUDED]
    X = np.array([[float(r[c]) for c in columns] for r in rows])
    y = np.array([int(r["malignant"]) for r in rows])
    return X, y


def split_three_way(y):
    index = np.arange(len(y))
    develop, test = train_test_split(index, test_size=0.2, stratify=y, random_state=SEED)
    train, validation = train_test_split(develop, test_size=0.25, stratify=y[develop], random_state=SEED)
    return train, validation, test


def fit(kind, X, y, train, scale):
    penalty = {"L1": "l1", "L2": "l2"}[kind]
    base = CompatLR(C=1.0, penalty=penalty, solver="saga", max_iter=10000, random_state=SEED)
    model = make_pipeline(StandardScaler(), base) if scale else make_pipeline(base)
    model.fit(X[train], y[train])
    return model


def main() -> int:
    data = LOCAL_LESSON / "数据" / "data" / "wdbc.csv"
    X, y = load_wdbc(data)
    train, _, test = split_three_way(y)

    rows = []
    for scale in (True, False):
        for kind in ("L1", "L2"):
            model = fit(kind, X, y, train, scale)
            coef = model[-1].coef_[0]
            probability = model.predict_proba(X[test])[:, 1]
            rows.append({
                "model": kind,
                "standardized": "yes" if scale else "no",
                "nonzero": int((np.abs(coef) > 1e-12).sum()),
                "mean_abs_coefficient": f"{np.abs(coef).mean():.6f}",
                "locked_test_auc": f"{roc_auc_score(y[test], probability):.6f}",
                "locked_test_brier": f"{brier_score_loss(y[test], probability):.6f}",
                "n_test": len(test),
                "test_positives": int(y[test].sum()),
            })

    target = LOCAL_LESSON / "report" / "results" / "E1-unscaled.csv"
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        print("standardized={standardized:3s} {model}  nonzero={nonzero:2d}  "
                  "mean|b|={mean_abs_coefficient:>10s}  AUC={locked_test_auc}  Brier={locked_test_brier}".format(**row))
    print(f"\n已写入 {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
