# 晶圆缺陷智能检测系统

**Wafer Defect Intelligent Inspection System**

## 1. 项目简介

本项目基于 WM-811K 晶圆图谱数据集，使用 PyTorch 和 ResNet18 迁移学习方法，开发一个晶圆缺陷智能检测系统。

系统以8类晶圆缺陷分类为基础，引入开放集识别方法，实现未知异常拒识，并结合 Grad-CAM、ONNX 和 Streamlit 完成模型解释与交互式部署。

## 2. 项目主要功能

### 2.1 数据准备
- 晶圆图谱数据加载
- 数据增强
- 训练集、验证集和测试集划分

### 2.2 模型构建
- ResNet18 预训练模型
- 迁移学习与模型微调
- 8类晶圆缺陷分类

### 2.3 开放集异常拒识
- Softmax 置信度阈值拒识
- 基于特征中心距离的拒识
- 未知类别留出实验

### 2.4 解释与评估
- Grad-CAM 热力图可视化
- 混淆矩阵
- Precision、Recall、F1-score
- PR 曲线

### 2.5 部署上线
- ONNX 模型导出
- ONNX Runtime 推理
- Streamlit 交互式检测界面

## 3. 技术栈

- Python
- PyTorch
- Torchvision
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Grad-CAM
- ONNX Runtime
- Streamlit

## 4. 项目技术路线

```text
WM-811K 数据集
       |
       v
数据加载与预处理
       |
       v
数据增强与分层划分
       |
       v
ResNet18 迁移学习
       |
       v
8类晶圆缺陷分类
       |
       v
开放集异常拒识
       |
       v
Grad-CAM 可解释性分析
       |
       v
指标评估
       |
       v
ONNX 模型导出
       |
       v
Streamlit 交互式检测系统
```

## 5. 项目目录结构

```text
wafer-defect-detection/
│
├── data/                   # 数据集
├── models/                 # 模型权重
├── results/                # 实验结果
├── app/                    # Streamlit应用
│
├── dataset.py              # 数据加载与增强
├── models.py               # ResNet18模型
├── train.py                # 模型训练
├── openset.py              # 开放集异常拒识
├── gradcam.py              # Grad-CAM可视化
├── evaluate.py             # 模型评估
├── export_onnx.py          # ONNX模型导出
│
├── requirements.txt        # 项目依赖
├── .gitignore              # Git忽略文件
└── README.md               # 项目说明

```

## 6. 开发计划

- [ ] 数据加载
- [ ] 数据增强
- [ ] 数据集分层划分
- [ ] ResNet18 迁移学习
- [ ] 8类缺陷分类训练
- [ ] Softmax 置信度拒识
- [ ] 特征距离拒识
- [ ] Grad-CAM 热力图
- [ ] 模型指标评估
- [ ] ONNX 模型导出
- [ ] Streamlit 交互界面
- [ ] 系统集成与测试

## 7. 项目状态

目前处于开发阶段，后续将持续更新代码、实验结果和系统功能。

## 8. 项目方向

深度学习 / 工业视觉 / 晶圆缺陷识别 / 开放集识别git add -A
git commit -m "docs: 初始化项目 README、依赖清单与 gitignore"
git branch -M main
git remote add origin https://github.com/zwki/wafer-defect-intelligence.git
git push -u origin main
