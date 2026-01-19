import os

# Fake malware signature list (demo purpose)
MALWARE_SIGNATURES = ["virus", "malware", "trojan", "hacktool", "eicar"]

def scan_folder(folder_path):
    if not os.path.exists(folder_path):
        return {"status": "error", "message": "Folder not found"}

    scanned_files = []
    infected_files = []

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            scanned_files.append(file_path)

            # Simple signature check in filename only (fast demo)
            lower_name = file.lower()
            for sig in MALWARE_SIGNATURES:
                if sig in lower_name:
                    infected_files.append(file_path)

    result = {
        "status": "success",
        "total_files": len(scanned_files),
        "infected_files": infected_files
    }

    return result
