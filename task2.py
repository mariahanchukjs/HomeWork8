import os
import json
import csv
import pickle


def get_dir_size(path: str) -> int:
    total_size = 0
    for root, dirs, files in os.walk(path):
        for f in files:
            try:
                fp = os.path.join(root, f)
                total_size += os.path.getsize(fp)
            except FileNotFoundError:
                pass
    return total_size



def scan_directory(directory: str):
    results = []

    for root, dirs, files in os.walk(directory):
        # директории
        for d in dirs:
            dir_path = os.path.join(root, d)
            results.append({
                "name": d,
                "path": dir_path,
                "parent": root,
                "type": "directory",
                "size": get_dir_size(dir_path)
            })
        # файлы
        for f in files:
            file_path = os.path.join(root, f)
            try:
                size = os.path.getsize(file_path)
            except FileNotFoundError:
                size = 0
            results.append({
                "name": f,
                "path": file_path,
                "parent": root,
                "type": "file",
                "size": size
            })

    return results


def save_results(data, base_filename="results"):
    # JSON
    with open(f"{base_filename}.json", "w", encoding="utf-8") as f_json:
        json.dump(data, f_json, ensure_ascii=False, indent=4)

    # CSV
    with open(f"{base_filename}.csv", "w", encoding="utf-8", newline="") as f_csv:
        writer = csv.DictWriter(f_csv, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

    # Pickle
    with open(f"{base_filename}.pkl", "wb") as f_pkl:
        pickle.dump(data, f_pkl)


if __name__ == "__main__":
    directory = r"D:\DataScience\Python погружение\TestFolder"
    data = scan_directory(directory)
    save_results(data, "results")
    print("Обход завершён, данные сохранены")