import os
import requests
from urllib.parse import urlparse
from pathlib import Path
import hashlib

MAX_FILE_SIZE_MB = 10
VALID_IMAGE_TYPES = ['image/jpeg', 'image/png', 'image/gif', 'image/webp']
FOLDER_NAME = "Fetched_Images"

def get_urls():
    input_mode = input("Enter [1] to input URLs manually or [2] to load from a file: ").strip()
    
    if input_mode == '1':
        urls = input("Enter image URLs (comma-separated): ").strip().split(',')
        return [url.strip() for url in urls if url.strip()]
    
    elif input_mode == '2':
        file_path = input("Enter the path to the file containing image URLs: ").strip()
        if not os.path.exists(file_path):
            print("⚠️ File does not exist.")
            return []
        with open(file_path, 'r') as f:
            return [line.strip() for line in f if line.strip()]
    else:
        print("⚠️ Invalid choice.")
        return []

def is_valid_image(response):
    content_type = response.headers.get('Content-Type', '')
    if not any(img_type in content_type for img_type in VALID_IMAGE_TYPES):
        print("⚠️ URL does not point to a valid image type.")
        return False

    content_length = response.headers.get('Content-Length')
    if content_length and int(content_length) > MAX_FILE_SIZE_MB * 1024 * 1024:
        print("⚠️ File is too large to download.")
        return False

    return True

def get_image_hash(content):
    return hashlib.sha256(content).hexdigest()

def is_duplicate_image(image_hash, folder_path):
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)
        if os.path.isfile(file_path):
            with open(file_path, 'rb') as existing_file:
                existing_hash = hashlib.sha256(existing_file.read()).hexdigest()
                if existing_hash == image_hash:
                    return True
    return False

def sanitize_filename(filename):
    return "".join(c for c in filename if c.isalnum() or c in (' ', '.', '_')).rstrip()

def fetch_image(url):
    if not url.lower().startswith(('http://', 'https://')):
        print(f"⚠️ Invalid URL: {url}")
        return

    try:
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()

        if not is_valid_image(response):
            return

        content = response.content
        image_hash = get_image_hash(content)

        os.makedirs(FOLDER_NAME, exist_ok=True)

        if is_duplicate_image(image_hash, FOLDER_NAME):
            print(f"⚠️ Duplicate image detected. Skipping: {url}")
            return

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = f"downloaded_{image_hash[:8]}.jpg"
        filename = sanitize_filename(filename)

        file_path = os.path.join(FOLDER_NAME, filename)
        with open(file_path, "wb") as file:
            file.write(content)

        print(f"✅ Downloaded and saved: {filename}")
    
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"❌ Network error: {req_err}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def main():
    print("Ubuntu Image Fetcher - 'I am because we are'")
    urls = get_urls()
    if not urls:
        print("⚠️ No URLs to process.")
        return
    
    for url in urls:
        fetch_image(url)

if __name__ == "__main__":
    main()
