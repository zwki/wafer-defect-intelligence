"""
WM-811K 数据集探索脚本
用途：下载数据后的第一步，摸清数据结构、类别分布、图像长什么样
运行：python explore_data.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter
import os

DATA_PATH = 'data/raw/LSWMD_new.pkl'


def get_labels(x):
    """
    把 failureType 单元格转成字符串标签列表。
    WM-811K 的 failureType 是嵌套 ndarray，例如：
      有标签：array([array(['Center'], dtype='<U6')], dtype=object)
      无标签：array([], dtype=float64)
    需要逐层拆开，直到拿到字符串。
    """
    if x is None:
        return []
    if isinstance(x, np.ndarray):
        x = x.tolist()
    if not isinstance(x, (list, tuple)):
        return []

    labels = []
    for item in x:
        # 逐层拆嵌套：ndarray -> list -> 取第一个元素
        while True:
            if isinstance(item, np.ndarray):
                item = item.tolist()
            if isinstance(item, (list, tuple)):
                if len(item) == 0:
                    item = None
                    break
                item = item[0]
                continue
            break
        if isinstance(item, str) and item.strip():
            labels.append(item.strip())
    return labels


# ---------- 1. 读取数据 ----------
print("=" * 55)
print("1. 读取数据")
print("=" * 55)
if not os.path.exists(DATA_PATH):
    print(f"找不到文件：{DATA_PATH}")
    print("请先把 LSWMD.pkl 放到 data/raw/ 目录下")
    exit(1)

df = pd.read_pickle(DATA_PATH)
print(f"数据总行数：{len(df)}")
print(f"列名：{list(df.columns)}")
print("\n前 3 行（只显示非图像列）：")
print(df[['dieSize', 'lotName', 'waferIndex']].head(3))

# ---------- 2. 看一张晶圆图长什么样 ----------
print("\n" + "=" * 55)
print("2. 晶圆图结构")
print("=" * 55)
first_map = df['waferMap'].iloc[0]
print(f"waferMap 类型：{type(first_map)}")
print(f"waferMap 形状：{first_map.shape}")
print(f"像素取值：{np.unique(first_map)}")
print("说明：0=背景(无芯片)，1=正常晶圆(die)，2=缺陷晶圆")

# ---------- 3. 统计标签分布 ----------
print("\n" + "=" * 55)
print("3. 标签分布")
print("=" * 55)
label_counts = Counter()
unlabeled = 0
for item in df['failureType']:
    labs = get_labels(item)
    if len(labs) == 0:
        unlabeled += 1
    for lab in labs:
        label_counts[lab] += 1

print(f"无标签样本数：{unlabeled}")
print(f"有标签样本数：{len(df) - unlabeled}")
print("\n各类别数量（降序）：")
for lab, cnt in label_counts.most_common():
    print(f"  {lab:<12} {cnt:>7}")

# ---------- 4. 筛选有标签数据 ----------
print("\n" + "=" * 55)
print("4. 有标签数据筛选")
print("=" * 55)
labeled = df[df['failureType'].map(lambda x: len(get_labels(x)) > 0)].copy()
print(f"有标签数据行数：{len(labeled)}")

# 多标签样本（一个晶圆有多个缺陷类型）
multi = labeled[labeled['failureType'].map(lambda x: len(get_labels(x)) > 1)]
print(f"多标签样本数：{len(multi)}  （这类通常取第一个标签或剔除）")

# ---------- 5. 可视化：每类取一张 ----------
print("\n" + "=" * 55)
print("5. 生成类别样例图 -> outputs/class_samples.png")
print("=" * 55)
os.makedirs('outputs', exist_ok=True)

classes = [lab for lab, _ in label_counts.most_common()]
n = len(classes)
cols = 3
rows = (n + cols - 1) // cols
fig, axes = plt.subplots(rows, cols, figsize=(12, 3.2 * rows))
axes = np.atleast_1d(axes).flatten()

for ax, cls in zip(axes, classes):
    subset = labeled[labeled['failureType'].map(lambda x: cls in get_labels(x))]
    if len(subset) == 0:
        ax.set_title(f"{cls} (无样本)")
        ax.axis('off')
        continue
    sample = subset.iloc[0]
    ax.imshow(sample['waferMap'], cmap='viridis')
    ax.set_title(f"{cls} (n={len(subset)})")
    ax.axis('off')

for ax in axes[n:]:
    ax.axis('off')

plt.tight_layout()
plt.savefig('outputs/class_samples.png', dpi=120)
print("已保存：outputs/class_samples.png")

# ---------- 6. 类别分布柱状图 ----------
print("\n生成类别分布图 -> outputs/class_distribution.png")
fig, ax = plt.subplots(figsize=(10, 5))
labs = [c for c, _ in label_counts.most_common()]
cnts = [label_counts[c] for c in labs]
ax.bar(labs, cnts, color='#4C78A8')
ax.set_ylabel('数量')
ax.set_title('WM-811K 类别分布')
ax.tick_params(axis='x', rotation=30)
for i, v in enumerate(cnts):
    ax.text(i, v, str(v), ha='center', va='bottom', fontsize=9)
plt.tight_layout()
plt.savefig('outputs/class_distribution.png', dpi=120)
print("已保存：outputs/class_distribution.png")

print("\n" + "=" * 55)
print("探索完成！把 3、4 步的输出发给助手")
print("=" * 55)
