# 12. Regulation · 工作要求与分析脚本

本目录存放本节课的**工作计划、实验设计、分析/构建脚本与依赖声明**。

## 存放内容

- `workplan.md`：概念与问题对应、两阶段安排、提交与评分要求
- `experiment-design.md`：E1–E3 的数据、对照实验与输出文件说明
- `scripts/run_experiments.py`：课程实验脚本（E1–E3），保持课程原样
- `scripts/run_all.py`：在本仓库布局下运行全部实验，并把结果收进 `report/results/`
- `scripts/compat_sklearn.py`：scikit-learn 1.7.x 的惩罚参数兼容层（见下）
- `scripts/extra_unscaled.py`：标准化对照（E1 的补充测量，结果 `E1-unscaled.csv`）
- `scripts/build_slides.py`：课件生成脚本（需要 `python-pptx`）
- `requirements.txt`：依赖声明

## 运行环境与软件需求

- Python 3.10+（本机 3.13.9）
- 依赖安装：

```bash
pip install -r requirements.txt
```

### 主要 Python 依赖

由脚本 import 静态扫描得出：

- 运行实验：`numpy`、`pandas`、`scikit-learn`
- 重新生成课件：`lxml`、`python-pptx`

### 关于 scikit-learn 版本

课程 `requirements.txt` 写的是 `scikit-learn==1.8.0`：1.8 用 `l1_ratio` 取代 `penalty`
（0 = L2，1 = L1，中间 = 弹性网）。本机 pip 源可安装的最高版本是 1.7.2。
在 1.7.x 上，没有 `penalty='elasticnet'` 时 `l1_ratio` 会被忽略，四个模型会全部退化成 L2
（L1 的 30 个非零系数就是这么来的）。`compat_sklearn.py` 在 `fit` 前按 `l1_ratio`
还原等价的 `penalty`，课程脚本一行未改；环境为 1.8+ 时该层自动空转。

## 运行

在本目录打开终端：

```powershell
python scripts/run_all.py                  # 全部实验，结果写入 report/results/
python scripts/run_all.py --experiment E1  # 只跑单个实验
python scripts/run_all.py --c-grid 0.01 0.1 1 10  # 换 E2 的候选 C
python scripts/extra_unscaled.py            # 标准化对照（报告第 2 句的证据）
```

中间结果写到课时目录下的 `.tmp/lesson12/default/`（已在 `.gitignore` 忽略）。
所有实验固定随机种子 42，默认读取 `数据/data/wdbc.csv`，不需要联网。

## 与课程脚本的三处差异

`run_all.py` 在 import 后覆写模块级变量，`run_experiments.py` 保持课程原样：

| 项目 | 课程脚本 | 本仓库 |
|---|---|---|
| 数据路径 | `../11. Over-fitting/data/wdbc.csv` | `数据/data/wdbc.csv` |
| 输出根目录 | `COURSE.parents[2]`（本布局下会落到盘符根目录） | 课时目录 `12. Regulation/` |
| 惩罚参数 | 1.8 的 `l1_ratio` 语义 | 1.7.x 由 `compat_sklearn.py` 还原 |

注意：WDBC 的锁定测试集只在选型结束后用一次，不参与调参；E1–E3 都是单中心数据上的结果，
不是外部临床验证。