import requests
from PIL import Image
from io import BytesIO
from config import HF_API_KEY

API_URL = "https://router.huggingface.co/replicate/v1/models/stable-diffusion-v1-5/stable-diffusion-v1-5"

def generate_image_from_text(prompt:str)->Image.Image:
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    payload = {"inputs":prompt}

    try:
        response=requests.post(API_URL,headers=headers,json=payload,timeout=30)
        response.raise_for_status()

        if "image" in response.headers.get("Content-Type",""):
            image=Image.open(BytesIO(response.content))
            return image
        else:
            raise Exception("The response is not an image, it might be an error")
    except requests.exceptions.RequestException as e:
        raise Exception(f"requests failed {e} ")
    
def main():
    print("Welcome to Text-to Image generator!")
    while True:
        prompt=input("Enter a description for the image you would like to generate. \nIf you would like to leave then type exit ")
        if prompt.lower() == "exit":
            print("Thank you for using my program")
            break
        print("generating image......")
        try:
            image = generate_image_from_text(prompt)
            image.show()

            save_option = input("Would you like to save your image? (Yes/No)").strip().lower()
            if save_option == "yes":
                file_name = input("enter the file name without extension").strip() or "generated image"
                file_name="".join(c for c in file_name if c.isalnum() or c in("_","-")).strip()
                image.save(f"{file_name}.png")
                print("Image Saved.")
        except Exception as e:
            print("An error occurred", e)
        print("-"*80)
if __name__=="__main__":
    main()
