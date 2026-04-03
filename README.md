# 🖼️ Image Background Remover

使用 AI 自动去除图片背景，生成透明背景的 PNG 图片。

基于 [rembg](https://github.com/danielgatis/rembg) 和 [U2-Net](https://github.com/xuebinqin/U-2-Net) 模型。

## ✨ 功能特点

- 🤖 AI 自动识别前景，无需手动抠图
- 📄 支持单张图片处理
- 📁 支持批量文件夹处理
- 🖼️ 支持多种图片格式：JPG、PNG、BMP、WebP、TIFF
- 💻 纯本地运行，无需联网（模型首次使用时自动下载）

## 📦 安装

```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/image-bg-remover.git
cd image-bg-remover

# 安装依赖
pip install -r requirements.txt
```

## 🚀 使用方法

### 处理单张图片

```bash
# 基本用法（输出文件自动命名为 原名_nobg.png）
python remove_bg.py photo.jpg

# 指定输出文件名
python remove_bg.py photo.jpg -o result.png
```

### 批量处理

```bash
# 处理文件夹中的所有图片（输出到子目录 nobg_output/）
python remove_bg.py ./photos --batch

# 指定输出目录
python remove_bg.py ./photos --batch -o ./output
```

### 命令行参数

| 参数 | 说明 |
|------|------|
| `input` | 输入图片路径，或文件夹路径（配合 `--batch`） |
| `-o, --output` | 输出文件路径或文件夹路径（可选） |
| `--batch` | 启用批量处理模式 |

## 📋 支持的图片格式

| 格式 | 扩展名 |
|------|--------|
| JPEG | `.jpg`, `.jpeg` |
| PNG | `.png` |
| BMP | `.bmp` |
| WebP | `.webp` |
| TIFF | `.tiff` |

## 🔧 系统要求

- Python 3.10+
- 约 200MB 磁盘空间（用于下载 AI 模型）
- 建议 4GB+ 内存

## 📄 License

[MIT License](LICENSE)
