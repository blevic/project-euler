import re
import time
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen


SITE = "https://projecteuler.net/"
MAX_PROBLEM = 1021
PROBLEMS = Path(__file__).resolve().parents[1] / "problems"
RESOURCE_ATTRIBUTE = re.compile(r"""(\b(?:src|href)\s*=\s*)(["'])(.*?)\2""", re.I)


def download(url):
    time.sleep(1)
    with urlopen(url, timeout=30) as response:
        return response.read()


def save_file(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".part")
    temporary.write_bytes(content)
    temporary.replace(path)


def localize_resource(match):
    value = match[3]
    if value.startswith("#"):
        return match[0]
    url = urljoin(SITE, value)
    parsed = urlsplit(url)
    if parsed.netloc != "projecteuler.net":
        return match[0]
    if not parsed.path.startswith(("/resources/", "/project/", "/images/")):
        return match[1] + match[2] + url + match[2]

    relative_path = Path("projecteuler.net") / parsed.path.lstrip("/")
    destination = PROBLEMS / relative_path
    if not destination.exists():
        save_file(destination, download(url))
    fragment = f"#{parsed.fragment}" if parsed.fragment else ""
    return match[1] + match[2] + relative_path.as_posix() + fragment + match[2]


def main():
    for problem in range(1, MAX_PROBLEM + 1):
        destination = PROBLEMS / f"p{problem:04}.html"
        if destination.exists():
            continue

        statement = download(f"{SITE}minimal={problem}").decode("utf-8")
        if not statement.strip() or re.search(
            r"<(?:!doctype|html|title)\b", statement, re.I
        ):
            raise ValueError(f"Unexpected HTML for problem {problem}")

        statement = RESOURCE_ATTRIBUTE.sub(localize_resource, statement)
        document = (
            '<!doctype html>\n<html lang="en">\n<head>\n'
            '<meta charset="utf-8">\n'
            f'<title>Project Euler Problem {problem}</title>\n</head>\n<body>\n'
            f'<!-- Source: {SITE}problem={problem} (CC BY-NC-SA 4.0) -->\n'
            f"{statement}\n</body>\n</html>\n"
        )
        save_file(destination, document.encode("utf-8"))
        print(f"Saved {destination.name}", flush=True)


if __name__ == "__main__":
    main()
