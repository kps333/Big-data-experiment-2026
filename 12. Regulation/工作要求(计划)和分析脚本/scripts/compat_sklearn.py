"""scikit-learn 1.8+ 惩罚参数兼容层。

课程 requirements.txt 用 scikit-learn==1.8.0，其中 LogisticRegression 的
`penalty` 参数被 `l1_ratio` 取代（0 = L2，1 = L1，中间 = 弹性网）。
本机 pip 源最高只有 1.7.2，旧签名仍接收 `penalty`，且在没有
`penalty='elasticnet'` 时会**无视 l1_ratio**：直接把课程代码跑起来，
四个模型会全部退化成 L2（E1 中 L1 的 30 个非零系数就是这么来的）。

这里在 fit 前按 l1_ratio 还原出等价的 penalty，课程脚本一行未改。
类名必须保持 LogisticRegression，否则 make_pipeline 会把步名改成
compatlogisticregression，E2 的网格参数 `logisticregression__C` 就对不上。
"""

from __future__ import annotations

import sklearn
from sklearn.linear_model import LogisticRegression as _BaseLogisticRegression

_NEEDS_SHIM = tuple(int(part) for part in sklearn.__version__.split(".")[:2]) < (1, 8)


class LogisticRegression(_BaseLogisticRegression):
    """课程用法：只用 l1_ratio 表达惩罚类型（1=L1，0=L2，其他=弹性网）。"""

    def fit(self, X, y, sample_weight=None):
        if _NEEDS_SHIM:
            ratio = getattr(self, "l1_ratio", None)
            if ratio is not None:
                if ratio >= 1:
                    self.penalty, self.l1_ratio = "l1", None
                elif ratio <= 0:
                    self.penalty, self.l1_ratio = "l2", None
                else:
                    self.penalty, self.l1_ratio = "elasticnet", float(ratio)
        return super().fit(X, y, sample_weight=sample_weight)
