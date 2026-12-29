
from github_analyzer import analyze_repository
from code_checker import check_python_file
from security_scanner import scan_project


def main():
    while True:
        print("\n" + "=" * 45)
        print("          OPENDEV TOOLS")
        print("=" * 45)
        print("1. GitHub Repository Analyzer")
        print("2. Python Code Checker")
        print("3. Security Scanner")
        print("4. Exit")
        print("=" * 45)

        choice = input("Tanlovingizni kiriting: ").strip()

        if choice == "1":
            analyze_repository()

        elif choice == "2":
            check_python_file()

        elif choice == "3":
            scan_project()

        elif choice == "4":
            print("OpenDev Tools bilan ishlaganingiz uchun rahmat!")
            break

        else:
            print("Noto'g'ri tanlov. 1 dan 4 gacha kiriting.")


if __name__ == "__main__":
    main()
