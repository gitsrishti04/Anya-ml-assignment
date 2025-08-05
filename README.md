# Ayna ML Assignment – UNet-based Polygon Colorization

## 📌 Project Overview

This project is part of the Ayna ML Assignment, where the objective is to develop a **UNet-based image segmentation model** to colorize polygonal images based on their shape and a specified color name. The project involves training a deep learning model using PyTorch, running inference on validation/test data, and tracking experiments using **Weights & Biases (W&B)**.

---

## 🚀 Features

- Polygon colorization using UNet
- 4-channel input: 3 RGB channels + 1 grayscale channel for color encoding
- Training and validation pipeline using PyTorch
- Inference script to visualize predictions
- Model performance tracking using Weights & Biases
- Insights report documenting model behavior and analysis

---

## 🗂️ Repository Structure

```bash
.
├── train.py                   # Script to train the UNet model
├── inference.py              # Script to run inference on validation/test data
├── unet_model.py             # UNet model architecture
├── dataset.py                # Custom PyTorch Dataset class
├── utils.py                  # Utility functions for training/inference
├── notebook.ipynb            # Final combined notebook (train + inference)
├── Ayna_ML_Assignment_Insights_Report.pdf  # Final insights report (PDF)
├── requirements.txt          # List of dependencies
├── README.md                 # Project documentation
└── dataset/
    ├── train/
    │   ├── inputs/
    │   └── masks/
    ├── validation/
    │   ├── inputs/
    │   └── masks/
    └── data.json             # JSON file with input, color, and output info
