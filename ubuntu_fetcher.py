import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract a safe filename from a URL or generate one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename:  # No filename in URL
        filename = "downloaded_image.jpg"
    return filename

def file_already_exists(filepath, content):
    """Check if an identical file already exists by comparing hashes."""
    if not os.path.exists(filepath):
        return False
    # Compare file hashes
    with open(filepath, "rb") as f:
        existing_hash = hashlib.md5(f.read()).hexdigest()
    new_hash = hashlib.md5(content).hexdigest()
    return existing_hash == new_hash

def fetch_image(url, save_dir="Fetched_Images"):
    """Download an image from the web and save it locally."""
    try:
        # Ensure directory exists
        os.makedirs(save_dir, exist_ok=True)

        # Fetch image
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise exception for HTTP errors

        # Check content type header
        content_type = response.headers.get("Content-Type", "")
        if "image" not in content_type.lower():
            print(f"✗ Skipped: {url} (Not an image)")
            return

        # Extract filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        # Avoid duplicate downloads
        if file_already_exists(filepath, response.content):
            print(f"⚠ Duplicate skipped: {filename}")
            return

        # Save the file
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Prompt user for single or multiple URLs
    urls = input("Please enter one or more image URLs (separated by commas): ")
    url_list = [url.strip() for url in urls.split(",") if url.strip()]

    for url in url_list:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
