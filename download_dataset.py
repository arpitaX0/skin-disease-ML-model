import os

def download():
    # Dataset URL: https://www.kaggle.com/datasets/pacificrm/skindiseasedataset
    dataset_slug = "pacificrm/skindiseasedataset"
    
    print("Checking for Kaggle API...")
    try:
        import kaggle
    except ImportError:
        print("Error: Kaggle API not found. Please install it using: pip install kaggle")
        print("And ensure you have your kaggle.json in ~/.kaggle/")
        return

    os.makedirs('dataset', exist_ok=True)
    
    print(f"Downloading {dataset_slug}...")
    kaggle.api.dataset_download_files(dataset_slug, path='dataset', unzip=True)
    
    # Rename folder to match our training script if needed
    # The dataset usually unzips into a folder name like 'SkinDisease' or similar
    print("Download and extraction complete.")
    print("Please ensure the data is in: dataset/SkinDisease/Train and dataset/SkinDisease/Test")

if __name__ == "__main__":
    download()
