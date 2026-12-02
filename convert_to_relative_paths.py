import json
import sys

# Fix encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Paths
JSON_FILE = r'C:\Users\Mella_Xu\lh_skill_repo\drama-tracker-public\dramas_data.json'
OUTPUT_FILE = r'C:\Users\Mella_Xu\lh_skill_repo\drama-tracker-public\dramas_data.json'

def main():
    print("Reading JSON file...")
    with open(JSON_FILE, 'r', encoding='utf-8') as f:
        dramas = json.load(f)

    print("Converting image paths to relative paths for GitHub Pages...")
    for drama in dramas:
        if drama['image_url']:
            # Convert absolute path to relative path
            absolute_path = drama['image_url']
            # Extract just the filename from the absolute path
            filename = absolute_path.split('/')[-1]
            # Create relative path
            relative_path = f'images/{filename}'
            drama['image_url'] = relative_path
            print(f"  {drama['title']}: {relative_path}")

    print(f"\nSaving to {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(dramas, f, ensure_ascii=False, indent=2)

    print("Done!")
    print("\nNow the images will work on GitHub Pages!")

if __name__ == '__main__':
    main()
