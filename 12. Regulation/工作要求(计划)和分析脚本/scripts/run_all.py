"""按课程脚本运行 E1–E3，并把结果收进本课 report/results/。

课程 run_experiments.py 是按「课程源目录」写的，与仓库布局有三处不符，
这里在导入后覆写模块级变量，原脚本一行未改：

1. 数据：课程脚本读 `../11. Over-fitting/data/wdbc.csv`；仓库里是
   `数据/data/wdbc.csv`。
2. 输出：课程脚本 `ROOT = COURSE.parents[2]`，在本布局下会跑到盘符根目录；
   这里改成课时目录，输出落在 `12. Regulation/.tmp/lesson12/default/`。
3. 依赖：requirements.txt 写 scikit-learn==1.8.0（用 l1_ratio 表达惩罚），
   1.7.x 需要 compat_sklearn 还原 penalty，否则 L1 退化成 L2。

用法（在「工作要求(计划)和分析脚本」目录）：
    python scripts/run_all.py                 # 全部实验
    python scripts/run_all.py --experiment E1 # 单个实验
    python scripts/run_all.py --c-grid 0.01 0.1 1 10  # 换 E2 的候选 C
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LESSON = HERE.parents[1]
sys.path.insert(0, str(HERE))

import run_experiments as exp  # noqa: E402
from compat_sklearn import LogisticRegression  # noqa: E402

LOCAL_WDBC = LESSON / "数据" / "data" / "wdbc.csv"
if not LOCAL_WDBC.exists():
    sys.exit(f"找不到 WDBC 数据：{LOCAL_WDBC}")

exp.WDBC = LOCAL_WDBC
exp.ROOT = LESSON
exp.LogisticRegression = LogisticRegression


def main() -> int:
    exp.main()
    out = LESSON / ".tmp" / "lesson12" / "default"
    target = LESSON / "report" / "results"
    target.mkdir(parents=True, exist_ok=True)
    copied = []
    for path in sorted(out.glob("*.csv")) + sorted(out.glob("run-settings.json")):
        shutil.copy2(path, target / path.name)
        copied.append(path.name)
    print(f"已写入 {target}")
    for name in copied:
        print(f"  {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
