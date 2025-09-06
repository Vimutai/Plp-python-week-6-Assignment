import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url, saved_files):
    """
    Fetch an image from the given URL and save it into Fetched_Images.
    Avoid duplicates and handle errors gracefully.
    """

    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes

        # Check if content type is image before saving
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping (not an image): {url}")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # if no name in URL, create one
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicates by checking file hash
        file_hash = hashlib.md5(response.content).hexdigest()
        if file_hash in saved_files:
            print(f"⚠ Duplicate detected, skipping: {filename}")
            return
        saved_files.add(file_hash)

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")


def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask user for one or multiple URLs
    urls = input("Please enter one or more image URLs (comma separated): ").split(",")

    saved_files = set()  # Track saved file hashes to avoid duplicates

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url, saved_files)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
