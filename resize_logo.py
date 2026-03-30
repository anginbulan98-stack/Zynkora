from PIL import Image
import os

def resize_image(input_path, output_path, size):
    img = Image.open(input_path)
    img = img.resize((size, size), Image.Resampling.LANCZOS)
    img.save(output_path)
    print(f"Resized to {size}x{size}: {output_path}")

logo_path = "/home/ubuntu/Zynkora/logo_zynkora.png"
base_res_path = "/home/ubuntu/Zynkora/app/src/main/res"

# Mipmap folders and sizes
mipmap_configs = [
    ("mipmap-mdpi", 48),
    ("mipmap-hdpi", 72),
    ("mipmap-xhdpi", 96),
    ("mipmap-xxhdpi", 144),
    ("mipmap-xxxhdpi", 192)
]

for folder, size in mipmap_configs:
    folder_path = os.path.join(base_res_path, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    
    # Replace ic_launcher.png and ic_launcher_round.png
    resize_image(logo_path, os.path.join(folder_path, "ic_launcher.png"), size)
    resize_image(logo_path, os.path.join(folder_path, "ic_launcher_round.png"), size)
    resize_image(logo_path, os.path.join(folder_path, "ic_launcher_foreground.png"), size)

print("Logo resizing completed.")
