#!/usr/bin/env python3
"""
Generate README.md (English) and README.zh-CN.md (Chinese) from papers.yml.

Usage:
    pip install pyyaml
    python generate.py
"""

import re
import yaml
from pathlib import Path

TAG_EMOJI = {
    "paper": "📄",
    "tool": "🔧",
    "dataset": "📊",
    "benchmark": "📊",
    "star": "⭐",
}


def github_anchor(heading: str) -> str:
    """Convert a markdown heading to a GitHub-compatible anchor link."""
    anchor = heading.lower()
    # Remove characters that are not alphanumeric, space, or hyphen
    anchor = re.sub(r"[^\w\s-]", "", anchor)
    # GitHub replaces each whitespace character with a hyphen. Keep repeated
    # hyphens because punctuation removal can leave adjacent spaces.
    anchor = re.sub(r"\s", "-", anchor)
    # Remove leading/trailing hyphens
    anchor = anchor.strip("-")
    return anchor


def render_entry(paper: dict, lang: str) -> str:
    """Render a single paper entry as a markdown list item."""
    title = paper["title"]
    url = paper["url"]
    tags = " ".join(dict.fromkeys(TAG_EMOJI[t] for t in paper.get("tags", []) if t in TAG_EMOJI))
    desc = paper.get(f"desc_{lang}", "")

    submitted = paper.get("submitted")
    arxiv = re.search(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", url)
    prefix = f"**{submitted}** · " if submitted else ""
    parts = [f"- {prefix}[{title}]({url})"]
    if arxiv and submitted:
        parts.append(f" · `arXiv:{arxiv.group(1)}`")
    if desc:
        parts.append(f" - {desc}")
    if tags:
        parts.append(f" {tags}")
    return "".join(parts)


def render_section(section: dict, lang: str) -> str:
    """Render a full section with heading and entries."""
    title = section[f"title_{lang}"]
    lines = [f"## {title}", ""]
    for paper in section["papers"]:
        lines.append(render_entry(paper, lang))
    lines.append("")
    return "\n".join(lines)


def generate(data: dict, lang: str, output_path: Path):
    """Generate a full README file."""
    meta = data["meta"]
    title = meta[f"title_{lang}"]
    desc = meta[f"description_{lang}"]
    project = "https://codeofwhite.github.io/awesome-deformable-embodied-ai/"
    readme = "https://github.com/codeofwhite/awesome-deformable-embodied-ai/blob/main/"
    badges = "https://img.shields.io/badge/"

    lines = [
        f"# {title} 🧸 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "",
        "**A project by iPPLab**",
        "",
        f"[![Project Page]({badges}Project-Page-803d2a)]({project})",
        f"[![English]({badges}English-57534e)]({readme}README.md)",
        f"[![中文]({badges}%E4%B8%AD%E6%96%87-57534e)]({readme}README.zh-CN.md)",
        f"[![iPPLab homepage]({badges}iPPLab-Homepage-57534e)](https://weihaoyu.com/)",
        "",
        f"> {desc}",
        "",
        "![Soft Body Atlas cover with a cloth mesh lifted at one corner](assets/deformable-manipulation.svg)",
        "",
        f"[Cloth dataset directory / 衣物数据集目录]({project}datasets/cloth-datasets.html)",
        "",
        "---",
        "",
    ]

    # Table of Contents
    toc_label = "Contents" if lang == "en" else "目录"
    legend_title = "Legend" if lang == "en" else "图例"
    lines.append(f"## {toc_label}")
    lines.append("")
    for section in data["sections"]:
        stitle = section[f"title_{lang}"]
        anchor = github_anchor(stitle)
        lines.append(f"- [{stitle}](#{anchor})")
    lines.append(f"- [{legend_title}](#{github_anchor(legend_title)})")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Sections
    for section in data["sections"]:
        lines.append(render_section(section, lang))

    # Legend
    lines.extend([
        "---",
        "",
        f"## {legend_title}",
        "",
    ])
    if lang == "en":
        lines.extend([
            "| Tag | Meaning                   |",
            "| --- | ------------------------- |",
            "| 📄  | Paper                     |",
            "| 🔧  | Tool / Framework / Engine |",
            "| 📊  | Benchmark / Dataset       |",
            "| ⭐   | Recommended / Important   |",
        ])
    else:
        lines.extend([
            "| 标签 | 含义                 |",
            "| ---- | -------------------- |",
            "| 📄   | 论文                 |",
            "| 🔧   | 工具 / 框架 / 引擎  |",
            "| 📊   | 基准测试 / 数据集    |",
            "| ⭐   | 推荐 / 重要          |",
        ])
    lines.append("")

    # Contributing
    if lang == "en":
        lines.extend([
            "---",
            "",
            "## Contributing",
            "",
            "Contributions welcome! Please read the [contribution guidelines](CONTRIBUTING.md) first.",
            "",
            "**Quick way to add a paper:**",
            "",
            "1. Edit `papers.yml` — add your entry under the appropriate section",
            "2. Run `python generate.py`",
            "3. Submit a Pull Request",
        ])
    else:
        lines.extend([
            "---",
            "",
            "## 贡献",
            "",
            "欢迎贡献！请先阅读 [贡献指南](CONTRIBUTING.md)。",
            "",
            "**快速添加论文：**",
            "",
            "1. 编辑 `papers.yml` — 在对应分类下添加条目",
            "2. 运行 `python generate.py`",
            "3. 提交 Pull Request",
        ])

    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated: {output_path}")


def main():
    root = Path(__file__).parent
    with open(root / "papers.yml", "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    generate(data, "en", root / "README.md")
    generate(data, "zh", root / "README.zh-CN.md")
    print("Done!")


if __name__ == "__main__":
    main()
