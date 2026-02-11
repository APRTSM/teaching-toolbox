import requests
import base64
import time
import sys
import json
import os

GITHUB_TOKEN = ""
RESULTS_FILE = "repo_results.json"

HEADERS = {
    "Accept": "application/vnd.github+json",
}
if GITHUB_TOKEN:
    HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"

# (Owner, Repo, Branch, Path, Extension)
REPOS = [
    # C++
    ("catchorg", "Catch2", "devel", "src", ".cpp"),

    # Java
    ("FasterXML", "jackson-core", "3.x", "src", ".java"),
    ("alibaba", "fastjson2", "main", "core", ".java"),
    ("elastic", "logstash", "main", "logstash-core/src/main/java", ".java"),
    ("google", "gson", "main", "gson/src/main", ".java"),
    ("GoogleContainerTools", "jib", "master", "jib-core/src/main/java", ".java"),

    # Kotlin
    ("ankidroid", "Anki-Android", "main", "AnkiDroid/src/main/java/com/ichi2", ".kt"),
    ("wordpress-mobile", "WordPress-Android", "trunk", "WordPress/src/main/java/org/wordpress/android", ".kt"),
    ("Kotlin", "kotlinx.coroutines", "master", "kotlinx-coroutines-core", ".kt"),
    ("Kotlin", "kotlinx-datetime", "master", "core", ".kt"),

    # Python
    ("psf", "requests", "main", "src/requests", ".py"),
    ("pallets", "flask", "main", "src/flask", ".py"),
    ("matplotlib", "matplotlib", "main", "lib/matplotlib", ".py"),
    ("pydata", "xarray", "main", "xarray", ".py"),
    ("mwaskom", "seaborn", "master", "seaborn", ".py"),
    ("pytest-dev", "pytest", "main", "src/_pytest", ".py"),
]


def load_results():
    if os.path.exists(RESULTS_FILE):
        with open(RESULTS_FILE, "r") as f:
            return json.load(f)
    return {}


def save_results(results):
    with open(RESULTS_FILE, "w") as f:
        json.dump(results, f, indent=2)


def progress_bar(current, total, bar_length=40):
    percent = current / total if total > 0 else 1
    filled = int(bar_length * percent)
    bar = "█" * filled + "░" * (bar_length - filled)
    sys.stdout.write(f"\r  Progress: |{bar}| {current}/{total} ({percent*100:.1f}%)")
    sys.stdout.flush()


def get_tree(owner, repo, branch):
    url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/{branch}?recursive=1"
    r = requests.get(url, headers=HEADERS)
    r.raise_for_status()
    return r.json()["tree"]


def get_file_lines(owner, repo, branch, path):
    url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}?ref={branch}"
    r = requests.get(url, headers=HEADERS)
    r.raise_for_status()
    content = r.json()["content"]
    decoded = base64.b64decode(content).decode("utf-8", errors="ignore")
    return decoded.count("\n") + 1


def make_key(owner, repo, branch, path, ext):
    return f"{owner}/{repo}:{branch}:{path}:{ext}"


def process_repo(owner, repo, branch, path, ext, results):
    link = f"https://github.com/{owner}/{repo}/tree/{branch}/{path}"
    key = make_key(owner, repo, branch, path, ext)

    # Skip if already processed
    if key in results:
        saved = results[key]
        print(f"  ⏩ SKIPPED (already saved)")
        print(f"{'='*60}")
        print(f"  Link:      {saved['link']}")
        print(f"  Path:      {saved['path']}")
        print(f"  Extension: {saved['extension']}")
        print(f"  Files:     {saved['files']}")
        print(f"  Lines:     {saved['lines']}")
        print(f"{'='*60}")
        return

    try:
        tree = get_tree(owner, repo, branch)
    except Exception as e:
        print(f"\n{'='*60}")
        print(f"  Link: {link}")
        print(f"  ERROR: {e}")
        print(f"{'='*60}")
        return

    matched_files = [
        item["path"]
        for item in tree
        if item["type"] == "blob"
        and item["path"].startswith(path)
        and item["path"].endswith(ext)
    ]

    total_files = len(matched_files)
    total_lines = 0

    for i, fpath in enumerate(matched_files):
        try:
            lines = get_file_lines(owner, repo, branch, fpath)
            total_lines += lines
        except Exception as e:
            pass
        progress_bar(i + 1, total_files)
        if (i + 1) % 50 == 0:
            time.sleep(5)

    print()  # newline after progress bar
    print(f"{'='*60}")
    print(f"  Link:      {link}")
    print(f"  Path:      {path}")
    print(f"  Extension: {ext}")
    print(f"  Files:     {total_files}")
    print(f"  Lines:     {total_lines}")
    print(f"{'='*60}")

    # Save result
    results[key] = {
        "owner": owner,
        "repo": repo,
        "branch": branch,
        "link": link,
        "path": path,
        "extension": ext,
        "files": total_files,
        "lines": total_lines,
    }
    save_results(results)
    print(f"  💾 Saved to {RESULTS_FILE}")


def main():
    results = load_results()
    print(f"\nProcessing {len(REPOS)} repositories...")
    print(f"Already completed: {len(results)}/{len(REPOS)}\n")

    for i, (owner, repo, branch, path, ext) in enumerate(REPOS):
        print(f"\n[{i+1}/{len(REPOS)}] {owner}/{repo}")
        process_repo(owner, repo, branch, path, ext, results)
        time.sleep(2)

    # Final summary
    print(f"\n\n{'='*60}")
    print(f"  FINAL SUMMARY")
    print(f"{'='*60}")
    for key, data in results.items():
        print(f"  {data['owner']}/{data['repo']}")
        print(f"    Link:  {data['link']}")
        print(f"    Files: {data['files']}  |  Lines: {data['lines']}")
        print()

    print("Done!")


if __name__ == "__main__":
    main()
