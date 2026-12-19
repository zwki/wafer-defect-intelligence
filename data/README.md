# 数据集说明：WM-811K 晶圆缺陷图谱

## 1. 数据集来源

本项目使用 **WM-811K（Wafer Map 811K）**&#8203; 公开数据集，
由韩国首尔大学 MIR-Lab（Machine Intelligence and Robotics Lab）采集发布，
常用于晶圆图谱模式识别与缺陷分类研究。

下载渠道（任选其一）：
- Kaggle：https://www.kaggle.com/datasets/brandonpyle/wm-811k-wafer-map
- MIR-Lab 官方：https://mirlab.org/dataSet/public/MIR-WM811K.zip

下载后得到 `LSWMD.pkl`（本项目文件名为 `LSWMD_new.pkl`）。

## 2. 数据集规模（本项目实测）

| 项目 | 数量 |
|---|---|
| 总样本数 | 811,457 |
| 无标签样本（已剔除） | 638,507 |
| 有标签样本 | 172,950 |
| 其中 none（正常晶圆） | 147,431 |
| 8 类缺陷合计（本项目使用） | 25,519 |

## 3. 字段说明

| 字段 | 含义 |
|---|---|
| `waferMap` | 晶圆图谱矩阵，元素取值 0/1/2：0=背景，1=正常 die，2=缺陷 die；尺寸不固定 |
| `dieSize` | 单颗 die 的尺寸 |
| `lotName` | 晶圆所属批次 |
| `waferIndex` | 晶圆在批次内的序号 |
| `trianTestLabel` | 官方划分的训练/测试标记（本项目未采用，自行分层划分） |
| `failureType` | 缺陷类型标签，为嵌套数组，空数组表示无标签 |

## 4. 标签体系

数据集共 9 种标签，本项目聚焦其中 **8 类缺陷模式**（剔除 none）：

| 标签 | 数量 | 说明 |
|---|---|---|
| Edge-Ring | 9,680 | 边缘环形缺陷 |
| Edge-Loc | 5,189 | 边缘局部缺陷 |
| Center | 4,294 | 中心缺陷 |
| Loc | 3,593 | 局部缺陷 |
| Scratch | 1,193 | 划痕 |
| Random | 866 | 随机分布缺陷 |
| Donut | 555 | 环状缺陷 |
| Near-full | 149 | 近全覆盖缺陷 |

可见类别分布**高度不平衡**（最多类是最少类的 65 倍），
这正是本项目开展类别不平衡处理与未知异常拒识研究的现实动机。

## 5. 本地存放方式

