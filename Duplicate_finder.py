import os
import hashlib
import argparse

def get_file_hash(filepath):
    """محاسبه هش فایل برای تشخیص محتوای یکسان"""
    hasher = hashlib.md5()
    try:
        with open(filepath, 'rb') as f:
            buf = f.read(65536)
            while len(buf) > 0:
                hasher.update(buf)
                buf = f.read(65536)
        return hasher.hexdigest()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return None

def find_duplicates(directory):
    """پیدا کردن فایل‌های تکراری در پوشه مشخص شده"""
    hashes = {}
    for dirpath, _, filenames in os.walk(directory):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            file_hash = get_file_hash(filepath)
            if file_hash:
                if file_hash not in hashes:
                    hashes[file_hash] = []
                hashes[file_hash].append(filepath)
    
    return {h: paths for h, paths in hashes.items() if len(paths) > 1}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Find and delete duplicate files.")
    parser.add_argument("path", help="Directory path to scan")
    parser.add_argument("--delete", action="store_true", help="Delete duplicates (keeps the first one)")
    
    args = parser.parse_args()
    
    print(f"Scanning '{args.path}' for duplicates...")
    duplicates = find_duplicates(args.path)
    
    if not duplicates:
        print("No duplicate files found.")
    else:
        total_saved = 0
        for file_hash, paths in duplicates.items():
            print("\n--- Duplicates found ---")
            original = paths[0]
            print(f"Keep: {original}")
            for dup in paths[1:]:
                print(f"Duplicate: {dup}")
                if args.delete:
                    try:
                        os.remove(dup)
                        print(f"Deleted: {dup}")
                    except Exception as e:
                        print(f"Failed to delete {dup}: {e}")
        print(f"\nScan complete. Found {len(duplicates)} sets of duplicates.")