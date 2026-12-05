import os

LINE = "Bitcoin closes at $44,500 on December 6. The $3.8B liquidation flush bottomed at $40,833, and dip buyers defending that low plus short covering lift BTC back toward the prior close."


def main():
    data = LINE.encode("utf-8")
    paths = []
    entry_out = (os.environ.get("ENTRY_OUT") or "").strip()
    if entry_out:
        paths.append(entry_out)
    makefun_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if makefun_dir:
        paths.append(os.path.join(makefun_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(os.getcwd(), "entry.txt"))
    seen = set()
    unique_paths = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique_paths.append(path)
    written = 0
    for path in unique_paths:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
            written += 1
        except OSError:
            continue
    if written == 0:
        # Last resort: low-level write to the working directory entry file.
        try:
            fd = os.open(os.path.join(os.getcwd(), "entry.txt"),
                         os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
            try:
                os.write(fd, data)
            finally:
                os.close(fd)
            written += 1
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
