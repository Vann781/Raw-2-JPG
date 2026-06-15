import os
import zipfile
import tempfile
from pathlib import Path
import rawpy
from PIL import Image

def convert_arw_to_jpg(zip_path, output_dir):
    # Ensure output directory exists
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Create a temporary directory to extract ZIP contents
    with tempfile.TemporaryDirectory() as temp_dir:
        print(f"📦 Extracting {zip_path}...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(temp_dir)
        
        # Find all .ARW files (case-insensitive)
        arw_files = list(Path(temp_dir).rglob('*.[aA][rR][wW]'))
        
        if not arw_files:
            print("❌ No ARW files found in the zip archive.")
            return
        
        print(f"📸 Found {len(arw_files)} RAW images. Starting conversion...")
        
        for i, file_path in enumerate(arw_files, 1):
            print(f"[{i}/{len(arw_files)}] Converting {file_path.name}...")
            
            try:
                # Process the RAW file using rawpy
                with rawpy.imread(str(file_path)) as raw:
                    # postprocess options for maximum quality:
                    # use_camera_wb=True uses the camera's white balance
                    # half_size=False ensures full resolution
                    rgb = raw.postprocess(use_camera_wb=True, half_size=False, no_auto_bright=True)
                
                # Convert the numpy array to a PIL Image
                img = Image.fromarray(rgb)
                
                # Define output path
                jpg_filename = file_path.stem + ".jpg"
                target_file_path = output_path / jpg_filename
                
                # Save as JPG with maximum quality and keeping the ICC profile if possible
                img.save(
                    target_file_path, 
                    "JPEG", 
                    quality=100,         # 100 = Least compression / Best quality
                    subsampling=0,       # 4:4:4 chroma subsampling (no color downsampling)
                    optimize=True
                )
                
            except Exception as e:
                print(f"⚠️ Failed to convert {file_path.name}: {e}")
                
    print(f"\n🎉 Done! All converted images are saved in: {output_path.resolve()}")

# --- Configuration ---
ZIP_FILE_PATH = "photos.zip"      # Replace with your actual zip file path
OUTPUT_DIRECTORY = "converted_jpgs" # Where you want the JPGs to go

if __name__ == "__main__":
    # Check if the zip file actually exists before running
    if os.path.exists(ZIP_FILE_PATH):
        convert_arw_to_jpg(ZIP_FILE_PATH, OUTPUT_DIRECTORY)
    else:
        print(f"❌ Error: The file '{ZIP_FILE_PATH}' was not found. Please check the path.")