"""
DermaVision AI — Configuration
Author: Inshrah Khalid
"""

# Project Info
PROJECT_NAME = "DermaVision AI"
PROJECT_VERSION = "1.0.0"
AUTHOR = "Inshrah Khalid"
GITHUB = "github.com/inshrahwaseem/dermavision-ai"

# Model Configuration
MODEL_ARCHITECTURE = "ResNet18"
NUM_CLASSES = 7
IMAGE_SIZE = 224
DEFAULT_MODEL_PATH = "resnet18_skin_cancer.pth"

# HAM10000 Class Labels
CLASSES = {
    "akiec": "Actinic Keratoses / Intraepithelial Carcinoma",
    "bcc":   "Basal Cell Carcinoma",
    "bkl":   "Benign Keratosis-like Lesions",
    "df":    "Dermatofibroma",
    "mel":   "Melanoma",
    "nv":    "Melanocytic Nevi",
    "vasc":  "Vascular Lesions"
}

# Dataset
DATASET_NAME = "HAM10000"
DATASET_URL = "https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000"
DATASET_SIZE = "10,015 dermatoscopic images"
