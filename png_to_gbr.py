import struct
import sys
from pathlib import Path
from PIL import Image


def create_gbr_brush(png_path, output_path, spacing=25):
    img = Image.open(png_path)
    
    if img.mode != 'RGBA':
        img = img.convert('RGBA')
    
    width, height = img.size
    brush_name = Path(png_path).stem
    brush_name_bytes = brush_name.encode('utf-8') + b'\x00'
    header_size = 28 + len(brush_name_bytes)
    magic_number = ord('G') << 24 | ord('I') << 16 | ord('M') << 8 | ord('P')
    
    header = struct.pack('>7I', header_size, 2, width, height, 4, magic_number, spacing)
    pixel_data = img.tobytes('raw', 'RGBA')
    
    with open(output_path, 'wb') as f:
        f.write(header)
        f.write(brush_name_bytes)
        f.write(pixel_data)


def batch_convert(input_dir, output_dir=None, spacing=25):
    input_path = Path(input_dir)
    output_path = Path(output_dir) if output_dir else input_path / 'brushes'
    output_path.mkdir(exist_ok=True)
    
    png_files = list(input_path.glob('*.png'))
    
    if not png_files:
        print(f"No PNG files found in {input_dir}")
        return
    
    for png_file in png_files:
        output_file = output_path / f"{png_file.stem}.gbr"
        create_gbr_brush(png_file, output_file, spacing)
        print(f"{png_file.name} → {output_file.name}")
    
    print(f"\nConverted {len(png_files)} files to {output_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python png_to_gbr.py <input_dir> [output_dir] [spacing]")
        sys.exit(1)
    
    input_dir = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None
    spacing = int(sys.argv[3]) if len(sys.argv) > 3 else 25
    
    batch_convert(input_dir, output_dir, spacing)
