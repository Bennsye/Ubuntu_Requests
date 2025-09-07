"""
Ubuntu-Inspired Image Fetcher (Advanced)
Author: Bernard Syengo
Repo: https://github.com/Bennsye/Ubuntu_Requests
----------------------------------------------
Enhanced version with:
- Multiple URL support
- Duplicate prevention
- File type safety checks
- Respectful error handling
"""

import requests
import os
from urllib.parse import urlparse

def fetch_image(url):
    try:
        # Create directory if not exists
        os.makedirs("Fetched_Images", exist_ok=True)

        # Request the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Check Content-Type (only allow images)
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # Extract filename
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicates
        if os.path.exists(filepath):
            print(f"⚠ Duplicate skipped: {filename}")
            return

        # Save image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ Error: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher (Advanced)")
    print("Now supporting multiple URLs!\n")

    # Ask for multiple URLs (comma-separated)
    urls = input("Enter one or more image URLs (comma-separated): ").split(",")

    for url in urls:
        fetch_image(url.strip())

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
