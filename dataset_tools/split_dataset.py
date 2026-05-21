import shutil
import random
from pathlib import Path

SOURCE = Path("dataset_raw")
TARGET = Path("dataset_ready")

random.seed(42)

for class_dir in SOURCE.iterdir():

    if not class_dir.is_dir():
        continue

    images = list(class_dir.glob("*.jpg"))

    random.shuffle(images)

    train = images[:17]
    valid = images[17:21]
    test = images[21:25]

    splits = {
        "train": train,
        "valid": valid,
        "test": test
    }

    for split_name, files in splits.items():

        out_dir = TARGET / split_name / class_dir.name

        out_dir.mkdir(parents=True, exist_ok=True)

        for file in files:
            shutil.copy(file, out_dir / file.name)

print("Dataset Split Completed")