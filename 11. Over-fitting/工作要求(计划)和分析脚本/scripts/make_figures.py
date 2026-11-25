"""根据 report/results/ 下的实验 CSV 生成配图（Q1/Q2/Q3/Q6/Q7）。

用法：python 工作要求(计划)和分析脚本/scripts/make_figures.py
输出：report/results/fig/*.png
"""
from pathlib import Path
import json

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams['font.family'] = ['Microsoft YaHei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

BASE = Path(__file__).resolve().parents[2]      # 本课目录
RES = BASE / 'report' / 'results'
FIG = RES / 'fig'
FIG.mkdir(parents=True, exist_ok=True)


def save(fig, name):
    p = FIG / name
    fig.tight_layout()
    fig.savefig(p, dpi=160)
    plt.close(fig)
    print('saved', p)


# Q1：树深度 vs 训练/验证 AUC
df = pd.read_csv(RES / 'E1-complexity.csv')
order = {'1': 0, '2': 1, '3': 2, '5': 3, '10': 4, 'unlimited': 5}
df = df.sort_values('depth', key=lambda s: s.map(order))
x = np.arange(len(df))
fig, ax = plt.subplots(figsize=(8, 4.6))
ax.plot(x, df['train_auc'], 'o-', label='训练 AUC', color='#d62728')
ax.plot(x, df['validation_auc'], 's-', label='验证 AUC', color='#1f77b4')
ax.axvspan(-0.4, 0.4, color='#ffe8cc', alpha=.6)
ax.axvspan(1.6, 2.4, color='#d9f2d9', alpha=.6)
ax.axvspan(4.6, 5.4, color='#f8d7da', alpha=.6)
ax.text(0, 0.86, '欠拟合', ha='center', fontsize=10)
ax.text(2, 0.86, '合适', ha='center', fontsize=10)
ax.text(5, 0.86, '过拟合', ha='center', fontsize=10)
ax.set_xticks(x)
ax.set_xticklabels(df['depth'])
ax.set_xlabel('决策树最大深度（unlimited = 不限）')
ax.set_ylabel('AUC')
ax.set_ylim(0.82, 1.02)
ax.set_title('Q1 / E1-A：复杂度曲线')
ax.legend(loc='lower right')
ax.grid(alpha=.25)
save(fig, 'fig1_q1_complexity.png')

# Q2：训练样本量 vs 验证 AUC（有/无噪声特征）
df = pd.read_csv(RES / 'E1-sample-features.csv')
g = df.groupby(['n', 'noise_features'])['validation_auc'].mean().unstack()
fig, ax = plt.subplots(figsize=(8, 4.6))
ax.plot(g.index, g[0], 'o-', label='原始 30 个特征', color='#2ca02c')
ax.plot(g.index, g[300], 's-', label='+300 个噪声特征', color='#ff7f0e')
for n in g.index:
    ax.annotate(f'{g.loc[n, 0]-g.loc[n, 300]:.3f}', (n, (g.loc[n, 0]+g.loc[n, 300])/2),
                xytext=(6, 0), textcoords='offset points', fontsize=9, color='#555')
ax.set_xlabel('训练样本量 n')
ax.set_ylabel('验证 AUC（10 轮均值）')
ax.set_title('Q2 / E1-B：学习曲线（标注值为 AUC 差距）')
ax.legend(loc='lower right')
ax.grid(alpha=.25)
save(fig, 'fig2_q2_learning.png')

# Q3：五折 CV 分数的分布（箱线图）
df = pd.read_csv(RES / 'E2-cv.csv')
data = [df.loc[df['model'] == 'tree', 'auc'], df.loc[df['model'] == 'logistic', 'auc']]
fig, ax = plt.subplots(figsize=(5.5, 4.6))
bp = ax.boxplot(data, tick_labels=['决策树', '逻辑回归'], patch_artist=True, widths=.5)
for patch, color in zip(bp['boxes'], ['#ff7f0e', '#1f77b4']):
    patch.set_facecolor(color)
    patch.set_alpha(.65)
for i, arr in enumerate(data, 1):
    ax.text(i, arr.min() - .012, f'均值 {arr.mean():.3f}\n标准差 {arr.std(ddof=1):.4f}\n范围 {arr.min():.3f}–{arr.max():.3f}',
            ha='center', va='top', fontsize=9)
ax.set_ylabel('五折交叉验证 AUC（5 次重复，共 25 个折）')
ax.set_title('Q3 / E2-A：折间波动（箱体越扁、越靠上越稳）')
ax.set_ylim(0.70, 1.06)
ax.grid(alpha=.25, axis='y')
save(fig, 'fig3_q3_cv_stability.png')

# Q6：反复挑选 vs 新数据审计
df = pd.read_csv(RES / 'E6-repeated-selection.csv')
g = df.groupby('candidates')[['reused_holdout_auc', 'fresh_audit_auc']].mean()
fig, ax = plt.subplots(figsize=(8, 4.6))
ax.plot(g.index, g['reused_holdout_auc'], 'o-', label='被反复查看的留出集 AUC', color='#d62728')
ax.plot(g.index, g['fresh_audit_auc'], 's-', label='从未用于挑选的新数据 AUC', color='#1f77b4')
ax.axhline(.5, ls='--', color='gray', lw=1)
ax.set_xlabel('从中挑最高分的候选模型数')
ax.set_ylabel('AUC（100 次重复均值）')
ax.set_title('Q6 / E6：反复挑最高分的乐观偏差')
ax.legend(loc='lower right')
ax.grid(alpha=.25)
save(fig, 'fig4_q6_selection.png')

# Q7：内部验证 vs 模拟新中心
df = pd.read_csv(RES / 'E7-domain-shift.csv')
p = df.pivot(index='model', columns='cohort', values='auc')
fig, ax = plt.subplots(figsize=(6.5, 4.4))
x = np.arange(len(p)); w = .35
ax.bar(x - w/2, p['internal'], w, label='内部验证', color='#1f77b4')
ax.bar(x + w/2, p['shifted_simulated_site'], w, label='模拟新中心', color='#d62728')
ax.axhline(.5, ls='--', color='gray', lw=1)
for i, row in p.iterrows():
    pass
for xi, (_, row) in zip(x, p.iterrows()):
    ax.text(xi - w/2, row['internal'] + .02, f"{row['internal']:.3f}", ha='center', fontsize=9)
    ax.text(xi + w/2, row['shifted_simulated_site'] + .02, f"{row['shifted_simulated_site']:.3f}", ha='center', fontsize=9)
ax.set_xticks(x)
ax.set_xticklabels(['两个指标（含中心代理）', '只用疾病指标'])
ax.set_ylabel('AUC')
ax.set_title('Q7 / E7：外部掉分不一定是过拟合（模拟分布变化）')
ax.legend()
ax.grid(alpha=.25, axis='y')
save(fig, 'fig5_q7_domain_shift.png')

print('all figures done')
