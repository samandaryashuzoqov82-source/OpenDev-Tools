
import requests


def analyze_repository():
    print("\n=== GITHUB REPOSITORY ANALYZER ===")

    username = input("GitHub username kiriting: ").strip()
    repo_name = input("Repository nomini kiriting: ").strip()

    if not username or not repo_name:
        print("Xatolik: username va repository nomi kerak.")
        return

    url = f"https://api.github.com/repos/{username}/{repo_name}"

    try:
        response = requests.get(url, timeout=15)

        if response.status_code == 404:
            print("Repository topilmadi.")
            return

        response.raise_for_status()
        data = response.json()

        print("\n--- REPOSITORY MA'LUMOTLARI ---")
        print("Nomi:", data["full_name"])
        print("Tavsifi:", data["description"] or "Mavjud emas")
        print("Stars:", data["stargazers_count"])
        print("Forks:", data["forks_count"])
        print("Open issues:", data["open_issues_count"])
        print("Til:", data["language"] or "Noma'lum")
        print("URL:", data["html_url"])

    except requests.RequestException as error:
        print("Internet yoki GitHub API xatosi:", error)
