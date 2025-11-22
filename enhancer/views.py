from django.shortcuts import render
from diffusers import StableDiffusionImg2ImgPipeline
import torch
from PIL import Image
import requests
from io import BytesIO

def enhance_room(request):
    room_type = request.session.get("room_type")
    room_image_url = request.session.get("room_image")
    style = request.GET.get("style", "modern")

    img = Image.open("." + room_image_url).convert("RGB")

    prompt = f"Enhance this {room_type} to a {style} style interior with realistic lighting, suitable furniture, aesthetic curtains, and balanced color tones. Maintain layout."

    device = "cuda" if torch.cuda.is_available() else "cpu"

    pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5"
    ).to(device)

    result = pipe(prompt=prompt, image=img, strength=0.75, guidance_scale=8.0)

    output_img = result.images[0]
    output_path = "media/enhanced/output.png"
    output_img.save(output_path)

    return render(request, "enhanced.html", {
        "original": room_image_url,
        "enhanced": "/" + output_path,
        "style": style,
    })
