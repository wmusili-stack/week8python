# check working dir and file size
import os
print("Working dir:", os.getcwd())
filepath = "metadata.csv\metadata.csv"
print("Exists:", os.path.exists(filepath))
if os.path.exists(filepath):
    size = os.path.getsize(filepath)
    print("Size (bytes):", size)
    # human readable
    for unit in ['B','KB','MB','GB']:
        if size < 1024:
            print(f"~{size:.2f} {unit}")
            break
        size /= 1024


print(df.head())
