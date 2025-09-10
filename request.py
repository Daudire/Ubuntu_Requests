import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url, content):
    """Extract filename from URL or generate one based on hash."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename or "." not in filename:  # If no filename in URL
        # Generate filename using hash of content
        hash_digest = hashlib.md5(content).hexdigest()[:10]
        filename = f"image_{hash_digest}.jpg"
    
    return filename

def download_image(url, folder="Fetched_Images"):
    """Download and save an image from the web."""
    try:
        # Make directory if not exists
        os.makedirs(folder, exist_ok=True)

        # Fetch image
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Verify it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ The URL does not point to an image: {url}")
            return

        # Get filename
        filename = get_filename_from_url(url, response.content)
        filepath = os.path.join(folder, filename)

        # Prevent duplicates
        if os.path.exists(filepath):
            print(f"⚠ Skipped duplicate: {filename}")
            return

        # Save file
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter image URL(s) (comma separated): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        download_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
