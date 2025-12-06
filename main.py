from PIL import Image
import os

def add_watermark_to_folder(input_folder, output_folder, watermark_path):
    watermark = Image.open(watermark_path).convert("RGBA")
    wm_w, wm_h = watermark.size

    os.makedirs(output_folder, exist_ok=True)

    for filename in os.listdir(input_folder):
        if not filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            continue
        
        in_path = os.path.join(input_folder, filename)
        out_path = os.path.join(output_folder, filename)

        base = Image.open(in_path).convert("RGBA")
        bw, bh = base.size

        new_w = bw
        new_h = int(wm_h * (new_w / wm_w))
        wm = watermark.resize((new_w, new_h), Image.LANCZOS)

        x = 0
        y = bh - new_h

        base.paste(wm, (x, y), wm)

        base.convert("RGB").save(out_path, quality=95)
        print(f"Created: {out_path}")

    print(f"Done, all images are in {output_folder}")

input_folder = "C:/Users/momot/OneDrive/Desktop/su_space/code_garage/personal_projects/photoAutomation/input"
output_folder = "C:/Users/momot/OneDrive/Desktop/su_space/code_garage/personal_projects/photoAutomation/output"
watermark_path = "C:/Users/momot/OneDrive/Desktop/su_space/code_garage/personal_projects/photoAutomation/Watermark.png"

add_watermark_to_folder(input_folder, output_folder, watermark_path)
