import requests
import os

def download_german_data(local_folder='data'):
    """
    Download the German Statlog dataset from UCI ML Repository to a local folder.
    
    Args:
        local_folder (str): Local directory to save the file. Will be created if it doesn't exist.
    """
    url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/statlog/german/german.data'
    filename = 'german.data'
    
    # Create local folder if it doesn't exist
    os.makedirs(local_folder, exist_ok=True)
    filepath = os.path.join(local_folder, filename)
    
    # Download the file
    print(f"Downloading {filename} from {url}...")
    response = requests.get(url, stream=True)
    response.raise_for_status()
    
    # Save to file
    with open(filepath, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    
    print(f"Downloaded successfully to {filepath}")
    print(f"File size: {os.path.getsize(filepath)} bytes")

if __name__ == "__main__":
    download_german_data()

