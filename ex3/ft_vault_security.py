def secure_archive(
    filename: str,
    action: str = "read",
    content: str = ""
) -> tuple[bool, str]:
    """Read a file or write content to it safely."""
    try:
        if action == "read":
            with open(filename, "r") as file:
                return True, file.read()
        if action == "write":
            with open(filename, "w") as file:
                file.write(content)
            return True, "Content successfully written to file"
        return False, "Invalid action. Use 'read' or 'write'."
    except OSError as error:
        return False, str(error)


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))

    print("Using 'secure_archive' to read from a regular file:")
    read_result: tuple[bool, str] = secure_archive("ancient_fragment.txt")
    print(read_result)

    print("Using 'secure_archive' to write previous content to a new file:")
    if read_result[0]:
        write_result: tuple[bool, str] = secure_archive(
            "new_fragment.txt", "write", read_result[1]
        )
        print(write_result)
    else:
        print((False, "No content available to write"))


if __name__ == "__main__":
    main()
