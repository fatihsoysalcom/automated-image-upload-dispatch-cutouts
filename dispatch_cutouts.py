import os
import io
from PIL import Image

# Simulated storage directory for our Digital Asset Management (DAM)
UPLOAD_DIR = "storage/originals"
TRANSFORMED_DIR = "storage/cutouts"

# Define named transformations (Dispatch Cutouts)
NAMED_TRANSFORMATIONS = {
    "thumbnail": (150, 150),
    "medium": (600, 600),
    "banner": (1200, 400)
}

def setup_directories():
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    for name in NAMED_TRANSFORMATIONS:
        os.makedirs(os.path.join(TRANSFORMED_DIR, name), exist_ok=True)

def process_upload(file_path, filename):
    """
    Simulates the dispatch cutouts mechanism: on every upload,
    automatically apply named transformations.
    """
    print(f"[Dispatch] Processing upload: {filename}")
    
    try:
        with Image.open(file_path) as img:
            # Save original file
            original_dest = os.path.join(UPLOAD_DIR, filename)
            img.save(original_dest)
            print(f"  -> Saved original to {original_dest}")
            
            # Apply each named transformation dynamically
            for profile_name, dimensions in NAMED_TRANSFORMATIONS.items():
                img_copy = img.copy()
                # Maintain aspect ratio while fitting into dimensions
                img_copy.thumbnail(dimensions)
                
                # Convert and save as optimized WebP format
                base_name, _ = os.path.splitext(filename)
                output_filename = f"{base_name}.webp"
                output_path = os.path.join(TRANSFORMED_DIR, profile_name, output_filename)
                
                img_copy.save(output_path, "WEBP", quality=80)
                print(f"  -> Generated cutout [{profile_name}] -> {output_path}")
                
    except Exception as e:
        print(f"[Error] Failed to process {filename}: {e}")

def create_dummy_image(filename):
    # Helper to generate a test image using Pillow
    img = Image.new('RGB', (2000, 1500), color=(73, 109, 137))
    img.save(filename)
    return filename

if __name__ == "__main__":
    print("--- Starting Dispatch Cutouts DAM Pipeline ---")
    setup_directories()
    
    # Create a sample uploaded file
    sample_file = create_dummy_image("sample_upload.jpg")
    
    # Run the upload dispatch routine
    process_upload(sample_file, "product_123.jpg")
    
    # Cleanup sample input
    if os.path.exists(sample_file):
        os.remove(sample_file)
        
    print("--- Pipeline Finished Successfully ---")
