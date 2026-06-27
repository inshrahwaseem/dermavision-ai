# 🔬 DermaVision AI — Skin Lesion Classification

> An intelligent deep learning system for skin lesion classification using ResNet18 transfer learning on the HAM10000 dataset — built with PyTorch and deployed with Streamlit.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red?style=flat-square&logo=pytorch)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-orange?style=flat-square&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![GitHub](https://img.shields.io/badge/GitHub-inshrahwaseem-black?style=flat-square&logo=github)

---

## 🎯 What It Does

DermaVision AI classifies dermatoscopic skin images into 7 lesion categories using a fine-tuned ResNet18 model trained on the HAM10000 dataset — helping identify potentially malignant conditions early.

**Input:** Dermatoscopic skin image (JPG/PNG)  
**Output:** Lesion type + confidence probabilities across all 7 classes + downloadable CSV report

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🧠 **Transfer Learning** | Fine-tuned ResNet18 pre-trained on ImageNet |
| 🔬 **7-Class Classification** | Melanoma, BCC, Actinic Keratoses, and 4 more |
| 📊 **Confidence Scores** | Probability distribution across all classes |
| 📤 **Batch Processing** | Upload and classify multiple images at once |
| 📥 **CSV Export** | Download full prediction report |
| 🌐 **Web Interface** | Clean Streamlit UI — no coding needed |

---

## 🏗️ Architecture

```
Input Image (JPG/PNG)
       │
       ▼
┌─────────────────────────────────────────┐
│         Image Preprocessing             │
│  Resize 256px → CenterCrop 224px        │
│  Normalize (ImageNet mean/std)          │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│         ResNet18 Backbone               │
│  Pre-trained on ImageNet (frozen)       │
│  Feature extraction layers              │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│         Custom Classifier Head          │
│  Linear(512 → 7)                        │
│  Softmax → Class Probabilities          │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│              Output                     │
│  Top-1 Predicted Class + Confidence     │
│  Full probability bar chart             │
│  CSV export of batch results            │
└─────────────────────────────────────────┘
```

---

## 🩺 Skin Lesion Categories

| Code | Condition | Type |
|------|-----------|------|
| `mel` | Melanoma | ⚠️ Malignant |
| `bcc` | Basal Cell Carcinoma | ⚠️ Malignant |
| `akiec` | Actinic Keratoses / Bowen's Disease | ⚠️ Pre-malignant |
| `bkl` | Benign Keratosis-like Lesions | ✅ Benign |
| `nv` | Melanocytic Nevi | ✅ Benign |
| `df` | Dermatofibroma | ✅ Benign |
| `vasc` | Vascular Lesions | ✅ Benign |

---



## 📂 Project Structure

```
dermavision-ai/
├── main.py                        # Streamlit web application
├── config.py                      # Project configuration constants
├── DermaVision_AI_Training.ipynb  # Training notebook (Google Colab)
├── resnet18_skin_cancer.pth       # Pre-trained model weights
├── requirements.txt               # Python dependencies
├── docs/
│   └── DATASET.md                 # Dataset documentation
└── README.md                      # This file
```

---

## 🧰 Tech Stack

| Technology | Role |
|------------|------|
| **PyTorch** | Deep learning framework |
| **ResNet18** | CNN architecture (transfer learning) |
| **Torchvision** | Image transforms + pre-trained models |
| **Streamlit** | Web interface |
| **Pandas** | Results table + CSV export |
| **Matplotlib** | Probability bar charts |
| **Scikit-learn** | Evaluation metrics |
| **HAM10000** | Training dataset (10,015 images) |

---

## ⚠️ Disclaimer

This tool is for **educational and research purposes only**. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified dermatologist for medical decisions.

---

## 📄 License

MIT License — free to use, modify, and deploy.

---

