import sys
from typing import IO


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        file: IO[str] = open(filename, "r")
        try:
            content: str = file.read()
        finally:
            file.close()
    except OSError as error:
        print(f"[STDERR] Error opening file '{filename}': {error}",
              file=sys.stderr)
        return

    print("---")
    print(content, end="" if content.endswith("\n") else "\n")
    print("---")
    print(f"File '{filename}' closed.")

    transformed: str = ""
    for line in content.splitlines():
        transformed += line + "#\n"

    print("Transform data:")
    print("---")
    print(transformed, end="" if transformed.endswith("\n") else "\n")
    print("---")

    print("Enter new file name (or empty): ", end="")
    new_filename: str = sys.stdin.readline().rstrip("\r\n")

    if new_filename == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")
    try:
        output_file: IO[str] = open(new_filename, "w")
        try:
            output_file.write(transformed)
        finally:
            output_file.close()
    except OSError as error:
        print(f"[STDERR] Error opening file '{new_filename}': {error}",
              file=sys.stderr)
        print("Data not saved.")
        return

    print(f"Data saved in file '{new_filename}'.")


if __name__ == "__main__":
    main()
