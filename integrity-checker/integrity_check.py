import hashlib
import os
import json
import sys

# --- Configuration ---
MONITORED_DIR = "."  # Current directory
BASELINE_FILE = "baseline.json"

def calculate_hash(filepath):
    """Reads a file and returns its SHA-256 hash."""
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            # Read the file in chunks so we don't crash RAM with huge files
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except:
        return None

def create_baseline():
    """Scans files and saves their fingerprints to a JSON file."""
    files_hashes = {}
    print("Creating baseline...")
    
    for root, dirs, files in os.walk(MONITORED_DIR):
        for file in files:
            # Skip the script itself and the baseline file
            if file in ["integrity_check.py", BASELINE_FILE]:
                continue
                
            filepath = os.path.join(root, file)
            file_hash = calculate_hash(filepath)
            files_hashes[filepath] = file_hash
            print(f"  [+] Hashed: {file}")
            
    with open(BASELINE_FILE, 'w') as f:
        json.dump(files_hashes, f, indent=4)
    print(f"\nBaseline saved to {BASELINE_FILE}")

def verify_integrity():
    """Compares current files against the saved baseline."""
    if not os.path.exists(BASELINE_FILE):
        print("Error: No baseline found! Run with 'init' first.")
        return

    with open(BASELINE_FILE, 'r') as f:
        baseline = json.load(f)

    print("Verifying integrity...")
    files_checked = []
    
    # Check for Modified or Deleted files
    for filepath, stored_hash in baseline.items():
        if not os.path.exists(filepath):
            print(f"  [!] DELETED: {filepath}")
        else:
            current_hash = calculate_hash(filepath)
            if current_hash != stored_hash:
                print(f"  [!!!] ALERT! MODIFIED: {filepath}")
            else:
                pass # File is okay
            files_checked.append(filepath)

    # Check for New files (Intruders often drop new malware scripts)
    for root, dirs, files in os.walk(MONITORED_DIR):
        for file in files:
            filepath = os.path.join(root, file)
            if filepath not in baseline and file not in ["integrity_check.py", BASELINE_FILE]:
                 print(f"  [?] NEW FILE DETECTED: {filepath}")

    print("\nVerification complete.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 integrity_check.py [init|check]")
    elif sys.argv[1] == "init":
        create_baseline()
    elif sys.argv[1] == "check":
        verify_integrity()
    else:
        print("Unknown command.")
