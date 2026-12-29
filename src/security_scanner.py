
import re
from pathlib import Path


PATTERNS = {
    "API key": re.compile(
        r"""(?i)\bapi[_-]?key\b\s*[:=]\s*["'][^"']{8,}["']"""
    ),
    "Secret key": re.compile(
        r"""(?i)\bsecret[_-]?key\b\s*[:=]\s*["'][^"']{8,}["']"""
    ),
    "Password": re.compile(
        r"""(?i)\bpassword\b\s*[:=]\s*["'][^"']+["']"""
    ),
    "Token": re.compile(
        r"""(?i)\b(?:access[_-]?token|auth[_-]?token)\b\s*[:=]\s*["'][^"']{8,}["']"""
    ),
    "Private key": re.compile(
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
    ),
}

SKIP_DIRS = {
    ".git", ".venv", "venv", "__pycache__",
    "node_modules", ".idea"
}

CHECK_EXTENSIONS = {
    ".py", ".env", ".json", ".yaml", ".yml",
    ".toml", ".ini", ".txt", ".js", ".ts"
}


def scan_project():
    print("\n=== OPENDEV SECURITY SCANNER ===")

    folder_input = input(
        "Tekshiriladigan papka (Enter = joriy loyiha): "
    ).strip()

    folder = Path(folder_input or ".")

    if not folder.exists() or not folder.is_dir():
        print("Xatolik: Papka topilmadi.")
        return

    checked_files = 0
    findings = []

    for file_path in folder.rglob("*"):
        if not file_path.is_file():
            continue

        if any(part in SKIP_DIRS for part in file_path.parts):
            continue

        if file_path.suffix.lower() not in CHECK_EXTENSIONS:
            continue

        try:
            content = file_path.read_text(
                encoding="utf-8",
                errors="ignore"
            )
        except OSError:
            continue

        checked_files += 1

        for line_number, line in enumerate(
            content.splitlines(), start=1
        ):
            for issue_name, pattern in PATTERNS.items():
                if pattern.search(line):
                    findings.append(
                        (file_path, line_number, issue_name)
                    )

    print("\n--- SCAN NATIJASI ---")
    print("Tekshirilgan fayllar:", checked_files)

    if findings:
        print("Shubhali holatlar:", len(findings))

        for path, line_number, issue_name in findings:
            print(
                f"[OGOHLANTIRISH] {path} "
                f"| {line_number}-qator | {issue_name}"
            )
    else:
        print("Aniqlandi: Ushbu qoidalar bo'yicha "
              "shubhali maxfiy ma'lumot topilmadi.")

    print("\nEslatma: Bu boshlang'ich tekshiruv. "
          "Barcha xavfsizlik muammolarini aniqlamaydi.")


if __name__ == "__main__":
    scan_project()
