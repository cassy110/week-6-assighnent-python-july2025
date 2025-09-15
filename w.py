
import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image():
    # Prompt user for image URL
    url = input("Enter the image URL: ")

    # Create "Fetched_Images" directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Get image data from URL
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for bad responses

        # Get a filename from the URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Validate filename
        if not filename or '.' not in filename:
            filename = "downloaded_image.jpg"

        # Save image
        image_path = os.path.join(save_dir, filename)
        with open(image_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved successfully as {image_path}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch image: {e}")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")

if __name__ == "_main_":
    fetch_image()
