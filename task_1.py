import argparse
import shutil
from pathlib import Path


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Recursively copy files and sort them by extension."
    )
    parser.add_argument("source", help="Path to source directory")
    parser.add_argument("destination", nargs="?", default="dist", help="Path to destination directory")
    return parser.parse_args()

def copy_and_sort_files(source_dir: Path, destination_dir: Path):
    try:
        for item in source_dir.iterdir():
            if item.is_dir():
                copy_and_sort_files(item, destination_dir)
            elif item.is_file():
                extension = item.suffix.lower().lstrip(".")
                if not extension:
                    extension = "no_extension"

                target_folder = destination_dir / extension
                target_folder.mkdir(parents=True, exist_ok=True)

                shutil.copy2(item, target_folder / item.name)

    except Exception as error:
        print(f"Error processing {source_dir}: {error}")

def main():
    args = parse_arguments()

    source_path = Path(args.source)
    destination_path = Path(args.destination)

    if not source_path.exists() or not source_path.is_dir():
        print(f"Source directory does not exist or is not a directory: {source_path}")
        return

    destination_path.mkdir(parents=True, exist_ok=True)
    copy_and_sort_files(source_path, destination_path)

    print(f"Files have been copied and sorted into: {destination_path}")


if __name__ == "__main__":
    main()
