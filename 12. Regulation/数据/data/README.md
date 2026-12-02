# 数据说明

## wdbc.csv（真实公开数据）

Breast Cancer Wisconsin (Diagnostic)，由 sklearn 内置版本导出：569 条乳腺肿块细针穿刺图像的
细胞核特征记录，30 个连续特征，恶性 212 条、良性 357 条。一行是一份样本，不是一个细胞。
表中没有患者分组或中心字段。

- `sample_id`：课程生成的编号，不作为特征。
- `malignant`：1 = 恶性（与 sklearn 原标签方向相反）。
- `split`：第 11 讲生成时留下的 seed=1111 分层 70/30 标签（398 / 171）。
- 其余 30 列（`mean_*`、`*_error`、`worst_*`）为特征，定义见 sklearn 数据说明。

来源：https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic
（DOI 10.24432/C5DW2B，CC BY 4.0；Wolberg、Street、Mangasarian）。
sklearn 加载说明：https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html

## 本课怎么用这份数据

第 12 讲的实验脚本**不读** `split` 列，而是用 seed=42 重新切分：
先按 80/20 分出开发集与锁定测试集，再把开发集按 75/25 分成训练集与验证集，
得到 341 / 114 / 114 三份（对应 127 / 43 / 42 个阳性）。
锁定测试集只在选型结束后用一次。

## 重建

CSV 已随课程提供，运行实验不需要联网。第 11 讲使用同一份 CSV
（`11. Over-fitting/数据/data/wdbc.csv`），这里复制一份使本课自包含。