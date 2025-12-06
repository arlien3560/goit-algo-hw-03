import argparse
import shutil
from pathlib import Path


def copy_files_recursively(source: Path, dest: Path) -> None:
    """Рекурсивно копіює файли, сортуючи їх за розширенням."""
    try:
        for item in source.iterdir():
            if item.is_dir():
                copy_files_recursively(item, dest)
            elif item.is_file():
                extension = item.suffix[1:].lower() if item.suffix else "no_extension"
                
                target_dir = dest / extension
                target_dir.mkdir(parents=True, exist_ok=True)
                
                target_file = target_dir / item.name
                shutil.copy2(item, target_file)
                print(f"Скопійовано: {item} -> {target_file}")
                
    except PermissionError as e:
        print(f"Помилка доступу: {e}")
    except OSError as e:
        print(f"Помилка файлової системи: {e}")


def main():
    parser = argparse.ArgumentParser(description="Рекурсивне копіювання файлів з сортуванням за розширенням")
    parser.add_argument("source", help="Шлях до вихідної директорії")
    parser.add_argument("dest", nargs="?", default="dist", help="Шлях до директорії призначення (за замовчуванням: dist)")
    
    args = parser.parse_args()
    
    source_path = Path(args.source)
    dest_path = Path(args.dest)
    
    if not source_path.exists():
        print(f"Помилка: директорія '{source_path}' не існує")
        return
    
    if not source_path.is_dir():
        print(f"Помилка: '{source_path}' не є директорією")
        return
    
    dest_path.mkdir(parents=True, exist_ok=True)
    
    print(f"Копіювання з '{source_path}' до '{dest_path}'...\n")
    copy_files_recursively(source_path, dest_path)
    print("\nDone!")


if __name__ == "__main__":
    raise SystemExit(main())