import os
import shutil

def organize(results, output_dir="organized_files"):
    if not results:
        print("No files to organize.")
        return

    # Create the folder
    os.makedirs(output_dir, exist_ok=True)
    print(f"\nCopying {len(results)} files to '{output_dir}'...")

    for path, score in results:
        filename = os.path.basename(path)
        
        # We put everything in one folder for simplicity
        target_path = os.path.join(output_dir, filename)
        
        # copy2 preserves file metadata (dates, etc.)
        shutil.copy2(path, target_path)
        print(f" -> Copied {filename}")
