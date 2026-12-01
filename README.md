<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:0f766e&height=180&section=header&text=git-trailer-audit&fontSize=38&fontColor=ffffff&animation=fadeIn" alt="Animated wave header"/></p>
<p align="center"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=900&color=14B8A6&center=true&vCenter=true&width=700&lines=Validate+Git+commit+trailers;Keep+commit+metadata+consistent" alt="Animated typing title"/></p>
<p align="center"><img src="https://img.shields.io/github/license/CyberLoop-dev/git-trailer-audit" alt="License"/> <img src="https://img.shields.io/github/languages/top/CyberLoop-dev/git-trailer-audit" alt="Language"/> <img src="https://img.shields.io/github/stars/CyberLoop-dev/git-trailer-audit?style=flat" alt="Stars"/> <img src="https://img.shields.io/github/last-commit/CyberLoop-dev/git-trailer-audit" alt="Last commit"/></p>
<p align="center"><img src="assets/mark.svg" width="112" alt="Project mark"/></p>

# 🧾 Overview
A read-only Python CLI that checks the final trailer block in a Git commit message. It recognizes metadata such as `Signed-off-by`, `Co-authored-by`, and custom `Key: value` trailers, then reports duplicate sign-offs and malformed trailer-like lines. It reads a message file or standard input and never runs Git or edits history.

# ✨ Features
- 🔎 Finds the final non-empty trailer block
- 🧩 Supports custom keys and indented continuation lines
- ⚠️ Detects repeated `Signed-off-by` and `Co-authored-by` entries
- 📄 Prints readable text or JSON for automation
- 🛡️ Uses Python's standard library and stays read-only

# 🎬 Demo
```bash
python -m git_trailer_audit examples/commit-message.txt
```
No hosted demo is provided; the included sample runs locally.

# 🚀 Quick Start
Requires Python 3.10+.
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e .
git-trailer-audit examples/commit-message.txt
```
Pipe a message with `git log -1 --format=%B | git-trailer-audit -`.

# 🧰 Tech Stack
- 🐍 Python 3.10+
- 📦 Python standard library only
- 🧪 pytest is optional for development

# 🗂️ Folder Structure
```text
src/git_trailer_audit/   parser and CLI
examples/                sample commit message
tests/                   parser tests
assets/                  custom SVG mark
```

# 🗺️ Roadmap
- [ ] Add configurable required-trailer rules
- [ ] Support validating a local Git log export
- [ ] Add optional pre-commit integration

# 🤝 Contributing
Issues and pull requests are welcome. Keep checks read-only, deterministic, and covered by focused tests.

# 📄 License
MIT License. See [LICENSE](LICENSE).

<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f766e,100:111827&height=100&section=footer" alt="Animated wave footer"/></p>
