from rembg import remove
from PIL import Image
from pathlib import Path

input_path = Path(r"E:\Software\4.Image Processing\picture\Gemini_Generated_Image_eubrtaeubrtaeubr.png")
output_path = input_path.parent / f"{input_path.stem}_nobg.png"

print(f"📂 输入: {input_path.name}")
print("⏳ 正在去除背景，首次运行需要下载模型，请稍候...")

input_image = Image.open(input_path)
output_image = remove(input_image)
output_image.save(output_path)

print(f"✅ 完成！输出文件: {output_path}")
print(f"📐 图片尺寸: {output_image.size[0]} x {output_image.size[1]}")
