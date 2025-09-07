"""
Ubuntu-Inspired Image Fetcher
Author: Bernard Syengo
Repo: https://github.com/Bennsye/Ubuntu_Requests
----------------------------------------------
This script fetches an image from a user-provided URL,
saves it in a 'Fetched_Images' directory, and handles errors gracefully.

Ubuntu Principles:
- Community: Connects to the wider web to fetch shared resources.
- Respect: Handles failures without crashing.
- Sharing: Saves and organizes fetched images.
- Practicality: A simple, usable tool.
"""

import requests
import os
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Prompt user for image URL
    url = input("Please enter the image URL: ")

    try:
        # Create 'Fetched_Images' directory if not present
        os.makedirs("Fetched_Images", exist_ok=True)

        # Send GET request to fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises error for HTTP status codes (e.g., 404, 500)

        # Extract filename from the URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If URL doesn’t provide a filename, use a default
        if not filename:
            filename = "downloaded_image.jpg"

        # Save the image in binary mode
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        # Success messages
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()
