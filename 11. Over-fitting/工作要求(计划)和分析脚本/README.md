# 11. Over-fitting · 工作要求与分析脚本

本目录存放本节课的**工作计划、实验设计、分析/构建脚本与依赖声明**。

## 存放内容

- `workplan.md`：概念与问题对应、与课程大纲的对应、三阶段安排
- `experiment-design.md`：E1–E7 的数据、对照实验与输出文件说明
- `scripts/run_experiments.py`：实验脚本，可用 `--experiment` 只运行单个实验，用 `--prepare` 重新生成模拟数据
- `scripts/build_slides.py`：课堂启动课件的生成脚本（需要 `python-pptx`）
- `requirements.txt`：依赖声明

## 运行环境与软件需求

- Python 3.10+（推荐 3.10 / 3.11）
- 依赖安装：

```bash
pip install -r requirements.txt
```

### 主要 Python 依赖

由脚本 import 静态扫描得出：

- 运行实验：`numpy`、`pandas`、`scikit-learn`
- 重新生成课件：`lxml`、`python-pptx`

> 注：依赖列表来自静态扫描，可能不完整；若运行报错，请按报错信息补装对应包。

## 运行

在本课目录打开终端：

```powershell
python scripts/run_experiments.py --experiment E1
python scripts/run_experiments.py
```

所有实验固定随机种子 1111，结果写到仓库根目录 `.tmp/lesson11/`，不写入课程目录。实验条件（树深度、样本量、噪声特征数、筛选数、候选数）在脚本顶部，可以修改。默认读取随课程提供的 CSV，不需要联网。

注意：WDBC 的留出集是验证集，不是独立测试集；E6、E7 是模拟，不代表真实的外部临床验证。
