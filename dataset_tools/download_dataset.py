import os
import requests

dataset = {
    "glass": [
        "https://images.unsplash.com/photo-1511920170033-f8396924c348",
        "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085"
    ],

    "metal": [
        "https://images.unsplash.com/photo-1523292562811-8fa7962a78c8",
        "https://images.unsplash.com/photo-1514996937319-344454492b37"
    ],

    "paper": [
        "https://images.unsplash.com/photo-1517842645767-c639042777db",
        "https://images.unsplash.com/photo-1455390582262-044cdead277a"
    ],

    "plastic": [
        "https://images.unsplash.com/photo-1523362628745-0c100150b504",
        "https://images.unsplash.com/photo-1583947215259-38e31be8751f"
    ]
}

for class_name, urls in dataset.items():

    save_dir = f"dataset_raw/{class_name}"

    os.makedirs(save_dir, exist_ok=True)

    count = 0

    for i in range(25):

        url = urls[i % len(urls)]

        try:

            response = requests.get(url)

            filename = os.path.join(
                save_dir,
                f"{class_name}_{i}.jpg"
            )

            with open(filename, "wb") as f:
                f.write(response.content)

            print("Downloaded:", filename)

            count += 1

        except Exception as e:
            print(e)

    print(f"{class_name} completed")