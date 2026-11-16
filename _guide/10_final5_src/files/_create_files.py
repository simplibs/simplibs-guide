
from pathlib import Path
import re


MARKER = re.compile(r"^# >>> (.+?)\s*$", re.MULTILINE)


def create_files() -> None:
    root = Path(__file__).resolve().parent
    source = root / "_create_files_batch.txt"

    text = source.read_text(encoding="utf-8")
    matches = list(MARKER.finditer(text))

    if not matches:
        raise ValueError("No '# >>> path' markers found.")

    for index, match in enumerate(matches):
        relative_path = Path(match.group(1))

        if relative_path.is_absolute() or ".." in relative_path.parts:
            raise ValueError(f"Invalid relative path: {relative_path}")

        # if relative_path.parts and relative_path.parts[0] != "src":
        #     raise ValueError(f"Path must start with 'src': {relative_path}")

        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        content = text[start:end].strip("\r\n")

        destination = root / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content + "\n", encoding="utf-8", newline="\n")

        print(f"Created: {relative_path}")

    print(f"\nFinished: {len(matches)} files processed.")


if __name__ == "__main__":
    create_files()
