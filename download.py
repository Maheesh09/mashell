
import random
import time

import vfs

KNOWN_SIZES = {"firefox.exe": 98.4, "python.exe": 25.6, "vscode.exe": 94.2, "linux.iso": 4300}


def progress_bar(fraction, width=30):

    filled = int(fraction * width)
    return "[" + "█" * filled + "░" * (width - filled) + "]"


def download(name):
    size = KNOWN_SIZES.get(name, round(random.uniform(1, 90), 1))

    # 1. fake network steps, like the real wget tool prints
    print(f"Resolving downloads.mashell.dev... 104.21.{random.randint(1, 254)}.{random.randint(1, 254)}")
    time.sleep(0.4)
    print("Connecting to downloads.mashell.dev:443... connected.")
    time.sleep(0.3)
    print("HTTP request sent, awaiting response... 200 OK")
    print(f"Length: {size} MB   Saving to: ~/downloads/{name}")

    # 2. the progress bar: about 50 small steps, each a slightly different size
    done = 0.0
    start = time.time()
    step = size / 50
    while done < size:
        speed = random.uniform(0.5, 1.5)    
        if random.random() < 0.1:
            speed = 0.1                    
        done = min(size, done + step * speed)
        fraction = done / size
        mb_per_sec = done / (time.time() - start + 0.001)

        print(f"\r{progress_bar(fraction)} {fraction * 100:5.1f}%  "
              f"{done:7.1f} / {size} MB  {mb_per_sec:6.1f} MB/s", end="", flush=True)
        time.sleep(0.08)
    print()

    # 3. save a small pretend file so `ls downloads` and `cat` can see it
    vfs.write(f"downloads/{name}", f"This is a pretend download of {name}.\nSize: {size} MB\n")
    print(f"✓ Download complete in {time.time() - start:.1f}s. Saved to ~/downloads/{name}")