"""
Image Background Remover - 图片背景去除工具

使用 AI 模型自动去除图片背景，生成透明背景的 PNG 图片。
支持单张图片处理和批量文件夹处理。
"""

import argparse
import sys
from pathlib import Path

from PIL import Image
from rembg import remove


def remove_background(input_path: Path, output_path: Path) -> None:
    """去除单张图片的背景并保存为透明 PNG。"""
    print(f"📂 输入: {input_path.name}")
    print("⏳ 正在去除背景，请稍候...")

    input_image = Image.open(input_path)
    output_image = remove(input_image)
    output_image.save(output_path)

    print(f"✅ 完成！输出文件: {output_path}")
    print(f"📐 图片尺寸: {output_image.size[0]} x {output_image.size[1]}")


def process_single(input_file: str, output_file: str | None = None) -> None:
    """处理单张图片。"""
    input_path = Path(input_file)
    if not input_path.exists():
        print(f"❌ 错误: 找不到文件 '{input_path}'")
        sys.exit(1)

    if output_file:
        output_path = Path(output_file)
    else:
        output_path = input_path.parent / f"{input_path.stem}_nobg.png"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    remove_background(input_path, output_path)


def process_batch(input_dir: str, output_dir: str | None = None) -> None:
    """批量处理文件夹中的所有图片。"""
    input_path = Path(input_dir)
    if not input_path.is_dir():
        print(f"❌ 错误: '{input_path}' 不是有效的文件夹")
        sys.exit(1)

    if output_dir:
        out_path = Path(output_dir)
    else:
        out_path = input_path / "nobg_output"

    out_path.mkdir(parents=True, exist_ok=True)

    extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff"}
    images = [f for f in input_path.iterdir() if f.suffix.lower() in extensions]

    if not images:
        print(f"⚠️ 在 '{input_path}' 中没有找到支持的图片文件")
        return

    print(f"🔍 找到 {len(images)} 张图片，开始处理...\n")

    for i, img_path in enumerate(images, 1):
        print(f"[{i}/{len(images)}] ", end="")
        output_file = out_path / f"{img_path.stem}_nobg.png"
        remove_background(img_path, output_file)
        print()

    print(f"🎉 全部完成！共处理 {len(images)} 张图片")
    print(f"📁 输出目录: {out_path}")


def main():
    parser = argparse.ArgumentParser(
        description="🖼️ 图片背景去除工具 - 使用 AI 自动去除图片背景",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 处理单张图片
  python remove_bg.py photo.jpg

  # 指定输出文件名
  python remove_bg.py photo.jpg -o result.png

  # 批量处理文件夹
  python remove_bg.py ./photos --batch

  # 批量处理并指定输出目录
  python remove_bg.py ./photos --batch -o ./output
        """,
    )
    parser.add_argument("input", help="输入图片路径或文件夹路径（配合 --batch 使用）")
    parser.add_argument("-o", "--output", help="输出文件路径或文件夹路径", default=None)
    parser.add_argument(
        "--batch", action="store_true", help="批量处理模式：处理输入文件夹中的所有图片"
    )

    args = parser.parse_args()

    if args.batch:
        process_batch(args.input, args.output)
    else:
        process_single(args.input, args.output)


if __name__ == "__main__":
    main()
