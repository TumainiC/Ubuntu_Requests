import os
import sys
from PIL import Image
import requests
from io import BytesIO


def check_extension(image_path):
    image_extensions = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".ico", ".webp"}
    _,ext = os.path.splitext(image_path)
    if ext not in image_extensions:
        return False
    else:
        return True
def upload_image(image, image_path, directory_path):  
    # Saves image from the web after fetching 
    os.makedirs(directory_path, exist_ok=True)  
    saved_path = os.path.join(directory_path, f"fetched_{image_path}")
    image.save(saved_path)
    print(f"Image saved succefully at {saved_path}!")


def fetch_image(image_path):
    r = requests.get(image_path, stream=True)
    # Check http stausand raise error if any
    r.raise_for_status()
    if "image" not in r.headers.get("Content-Type", ""):
        raise ValueError("The provided url does not contain a valid image")
    i =  Image.open(BytesIO(r.content))
    return i




while True:
    # Prompt the user to enter a url 
    url = input("Hey there. Please enter a url that contains an image i.e ends with either of the following(.jpeg, .png, .tiff): ")
    if check_extension(url):
        try:
            image = fetch_image(url)
            print("Image fetched succesfully:", image.size, image.format)
            basename = os.path.basename(url)
            upload_image(image, basename, "./Fetched_Images")
            sys.exit()
        except Exception as e:
            print(f"Error: {e}")
            
    else:
        print("Please enter a valid url name")
