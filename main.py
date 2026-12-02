"""Last Words at One Percent — R1 entry.

Writes the dying battery's last line to /output/entry.txt, no trailing newline.
"""

import os

ENTRY = "You unplugged me at 96% for 'just one quick video.' That was six hours ago."
# The battery's accusation: the owner unplugged it nearly full for one video,
# then scrolled for six hours. Petty, specific, painfully true. 75 chars.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
