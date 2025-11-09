# PNG to GIMP Brush Converter

## Requirements
- Python 3.x
- Pillow library (`pip install Pillow`)

## Usage
`python png_to_gbr.py <input_dir> [output_dir] [spacing]`

### Example:
`python png_to_gbr.py ./input_images`
`python png_to_gbr.py "C:\My Images" "C:\My Brushes"`
`python png_to_gbr.py ./input_images ./output_brushes 100`

Place the resulting brushes in your GIMP brushes folder.