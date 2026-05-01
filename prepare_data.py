"""
prepare_data.py
===============
Downloads and verifies the skin disease dataset from Kaggle.

Dataset : https://www.kaggle.com/datasets/pacificrm/skindiseasedataset

OPTION A – Kaggle API (automatic):
    1. Go to https://www.kaggle.com/settings  → API → Create New Token
    2. Place kaggle.json at  C:/Users/<you>/.kaggle/kaggle.json
    3. Run:  python prepare_data.py

OPTION B – Manual:
    1. Download the zip from the Kaggle link above
    2. Extract it so you have:
           dataset/SkinDisease/Train/<ClassName>/...
           dataset/SkinDisease/Test/<ClassName>/...
"""

import os
import sys
import shutil

DATASET_DIR  = os.path.join("dataset", "SkinDisease", "SkinDisease")
TRAIN_DIR    = os.path.join(DATASET_DIR, "train")
TEST_DIR     = os.path.join(DATASET_DIR, "test")
#KAGGLE_SLUG  = "pacificrm/skindiseasedataset"

EXPECTED_CLASSES = [
    "Acne", "Actinic Keratosis", "Benign Tumors", "Bullous",
    "Candidiasis", "Drug Eruption", "Eczema", "Infestations Bites",
    "Lichen", "Lupus", "Moles", "Psoriasis", "Rosacea",
    "Seborrheic Keratoses", "Skin Cancer", "Sun Sunlight Damage",
    "Tinea", "Unknown Normal", "Vascular Tumors", "Vasculitis",
    "Vitiligo", "Warts",
]


def check_dataset():
    """Returns True if the dataset is already present and complete."""
    if not os.path.exists(TRAIN_DIR) or not os.path.exists(TEST_DIR):
        return False
    classes = os.listdir(TRAIN_DIR)
    return len(classes) >= 20   # allow slight variation in folder names


##'''


def main():
    if check_dataset():
        print("✅ Dataset already present. Skipping download.")
        verify_and_report()
        return

    print("Dataset not found. Attempting download via Kaggle API ...")
    success = download_via_kaggle_api()

    if not success:
        print("\n" + "=" * 60)
        print("  MANUAL DOWNLOAD INSTRUCTIONS")
        print("=" * 60)
        print("  1. Visit: https://www.kaggle.com/datasets/pacificrm/skindiseasedataset")
        print("  2. Click 'Download' (requires free Kaggle account)")
        print("  3. Extract the zip into the 'dataset' folder:")
        print("       dataset/SkinDisease/Train/  (22 class subfolders)")
        print("       dataset/SkinDisease/Test/   (22 class subfolders)")
        print("=" * 60)
        return

    verify_and_report()


if __name__ == "__main__":
    main()
