import requests
import os
from urllib.parse import urlparse
import hashlib

# Directory to save fetched images
IMAGE_DIR = "Fetched_Images"

def get_filename_from_url(url):
    """Extracts filename from URL or generates one."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else "downloaded_image.jpg"

def calculate_hash(content):
    """Generate a SHA256 hash of the content to detect duplicates."""
    return hashlib.sha256(content).hexdigest()

def is_duplicate(hash_value, seen_hashes):
    """Check if an image with this hash already exists."""
    return hash_value in seen_hashes

def fetch_image(url, seen_hashes):
    """Fetches a single image from a URL with precautions."""
    try:
        headers = {
            "User-Agent": "UbuntuImageFetcher/1.0 (+https://example.com/)"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Only accept images based on content-type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (Not an image, content-type: {content_type})")
            return

        content_hash = calculate_hash(response.content)
        if is_duplicate(content_hash, seen_hashes):
            print(f"⚠ Duplicate skipped: {url}")
            return
        seen_hashes.add(content_hash)

        filename = get_filename_from_url(url)
        filepath = os.path.join(IMAGE_DIR, filename)

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls_input = input("Please enter one or more image URLs, separated by commas: ")
    urls = [url.strip() for url in urls_input.split(",") if url.strip()]

    os.makedirs(IMAGE_DIR, exist_ok=True)
    seen_hashes = set()  # To track duplicate images

    for url in urls:
        fetch_image(url, seen_hashes)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
