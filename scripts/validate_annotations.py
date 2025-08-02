import os
import json

def validate_annotation(file_path):
    required_fields = ["image_id", "annotations"]
    with open(file_path, 'r') as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            print(f"❌ Invalid JSON format in {file_path}")
            return False

        missing = [field for field in required_fields if field not in data]
        if missing:
            print(f"⚠️ {os.path.basename(file_path)} is missing fields: {missing}")
            return False
        else:
            print(f"✅ {os.path.basename(file_path)} is valid.")
            return True

def validate_all_annotations(folder):
    total = 0
    valid = 0
    for file in os.listdir(folder):
        if file.endswith(".json"):
            total += 1
            path = os.path.join(folder, file)
            if validate_annotation(path):
                valid += 1
    print(f"\n📋 Validated {valid}/{total} annotation files successfully.")

if __name__ == "__main__":
    folder = "../sample_data"
    validate_all_annotations(folder)
