
from pathlib import Path


def validate_python_code(source_code, filename="<string>"):
    """Python kodining sintaksisini tekshiradi."""
    compile(source_code, filename, "exec")
    return True


def check_python_file():
    print("\n=== PYTHON CODE CHECKER ===")

    file_path = input("Python fayl manzilini kiriting: ").strip()
    file_path = file_path.strip('"')

    path = Path(file_path)

    if not path.exists():
        print("Xatolik: Fayl topilmadi.")
        return

    if not path.is_file() or path.suffix.lower() != ".py":
        print("Xatolik: Faqat .py fayllar tekshiriladi.")
        return

    try:
        source_code = path.read_text(encoding="utf-8")
        validate_python_code(source_code, str(path))

        print("\nNatija: Kodda sintaksis xatosi topilmadi!")
        print("Python fayli muvaffaqiyatli tekshirildi.")

    except SyntaxError as error:
        print("\nSINTAKSIS XATOSI TOPILDI!")
        print("Xato qator:", error.lineno)
        print("Xato turi:", error.msg)
        print("Xato kodi:", error.text or "Mavjud emas")

    except UnicodeDecodeError:
        print("Xatolik: Fayl UTF-8 formatida o'qilmadi.")

    except OSError as error:
        print("Faylni o'qishda xatolik:", error)


if __name__ == "__main__":
    check_python_file()
