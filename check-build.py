"""Checks the built draft, termpaper-rfc.txt and termpaper-rfc.html, for what a build that passes can still get wrong.

    python3 check-build.py <folder holding the two files>

- The authors, the license and the document's status are stated.
- No IETF submission, expiry or copyright text: this is an independent specification under CC BY 4.0.
- Every reference in the source was resolved (none is left as {{...}}), and every link within the HTML has its target.
- The text has its table of contents, and the HTML each of its sections.
"""
import html
import pathlib
import re
import sys

REQUIRED = [
    "The Termpaper Protocol (OSC 1338)",
    "S. Dunn",
    "The Termpaper authors",
    "Creative Commons Attribution 4.0 International license",
    "It is not an Internet-Draft",
    "First public draft",
]
FORBIDDEN = [
    (r"This Internet-Draft", "IETF submission text"),
    (r"\bBCP 7[89]\b", "IETF copyright text"),
    (r"IETF Trust", "IETF copyright text"),
    (r"\bExpires:? +\d", "a draft's expiry date"),
    (r"Network Working Group", "an IETF working group heading"),
    (r"\{\{.*?\}\}", "an unresolved reference"),
    (r"github\.com/hanoixan/Termpaper", "the repository's old name (it is hanoixan/termpaper)"),
]


def plain(markup: str) -> str:
    """The text of a page, without its styles and scripts."""
    markup = re.sub(r"(?s)<(style|script)\b.*?</\1>", " ", markup)
    return html.unescape(re.sub(r"<[^>]+>", " ", markup))


def check(name: str, text: str, problems: list[str]) -> str:
    """Checks a built file's text, and returns it with each run of white space made one space."""
    # A page break of the text build: its footer, its header and the blank lines around them.
    text = re.sub(r"\n+Dunn +Informational +\[Page \d+\]\s+Termpaper Protocol +\w+ \d{4}\n+", "\n", text)
    flat = re.sub(r"\s+", " ", text)
    for needed in REQUIRED:
        if needed not in flat:
            problems.append(f"{name}: missing: {needed}")
    for pattern, what in FORBIDDEN:
        matches = list(re.finditer(pattern, flat))
        if matches:
            match = matches[0]
            around = flat[max(0, match.start() - 40): match.end() + 40]
            problems.append(f"{name}: {what}, {len(matches)} time(s): ...{around}...")
    return flat


def main() -> int:
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    problems: list[str] = []
    text = (folder / "termpaper-rfc.txt").read_text(encoding="utf-8")
    page = (folder / "termpaper-rfc.html").read_text(encoding="utf-8")
    check("text", text, problems)
    check("html", plain(page), problems)

    contents = re.findall(r"(?m)^ {3,}((?:\d+|Appendix [A-Z])(?:\.\d+)*\.)  (\S.*?)(?: \.| {2,}\d+$)", text)
    if len(contents) < 50:
        problems.append(f"text: only {len(contents)} lines in the table of contents")
    squeezed = re.sub(r"\s+", "", plain(page))  # inline code in a heading leaves spaces where its tags were
    for number, title in contents:
        if re.sub(r"\s+", "", number + title) not in squeezed:
            problems.append(f"html: missing section {number} {title}")

    ids = set(re.findall(r'\bid="([^"]+)"', page))
    for target in sorted(set(re.findall(r'<a\b[^>]*\bhref="#([^"]+)"', page))):
        if html.unescape(target) not in ids:
            problems.append(f"html: a link to #{target}, which is nowhere in the page")

    for problem in problems:
        print(f"::error::{problem}")
    if not problems:
        print(f"ok: {len(contents)} sections, {len(ids)} link targets")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
