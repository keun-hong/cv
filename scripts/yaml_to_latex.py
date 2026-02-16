#!/usr/bin/env python3
"""
YAML to LaTeX converter for academic CV.
Reads YAML data files and generates LaTeX .tex files that can be \input{} in cv.tex.
"""

import yaml
import os
import re
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
GEN_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "generated")


def load_yaml(filename):
    """Load a YAML file from the data directory."""
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def escape_latex(text):
    """Escape special LaTeX characters, preserving already-escaped ones."""
    if not text:
        return ""
    text = str(text)
    # Don't double-escape already escaped characters
    # Handle & that's not already escaped
    text = re.sub(r'(?<!\\)&', r'\\&', text)
    # Handle % that's not already escaped
    text = re.sub(r'(?<!\\)%', r'\\%', text)
    # Handle # that's not already escaped
    text = re.sub(r'(?<!\\)#', r'\\#', text)
    # Handle _ that's not already escaped and not in URLs
    # (skip URLs by not escaping _ after :// or within common URL patterns)
    return text


def bold_author(authors_str, highlight, highlight_alt=None):
    """Bold the highlighted author name in the authors string."""
    result = authors_str
    if highlight:
        result = result.replace(highlight, "\\textbf{" + highlight + "}")
    if highlight_alt and highlight_alt in result and highlight not in highlight_alt:
        # Only replace alt if the primary didn't already cover it
        if "\\textbf{" + highlight_alt + "}" not in result:
            result = result.replace(highlight_alt, "\\textbf{" + highlight_alt + "}")
    return result


def escape_display(text):
    """Escape underscores and other chars for LaTeX display text (not URLs)."""
    return text.replace("_", "\\_")


def generate_header():
    """Generate the header section."""
    data = load_yaml("personal.yaml")
    twitter = data['twitter']
    twitter_display = escape_display(twitter)
    avatar = data.get('avatar', '')
    orcid = data.get('orcid', '')
    scholar = data.get('scholar', '')
    youtube = data.get('youtube', '')
    youtube_display = escape_display(youtube)

    lines = []
    lines.append(f"\\cvname{{{data['name']}, {data['suffix']}}}")

    # Line 1: Email (on its own line)
    lines.append(
        f"\\faEnvelope\\ \\href{{mailto:{data['email']}}}{{{data['email']}}}"
        f"\\par\\vspace{{0.2em}}"
    )

    # Line 2: Website (with avatar) | GitHub | X | LinkedIn
    avatar_icon = f"\\raisebox{{-0.25em}}{{\\includegraphics[height=1.2em]{{data/{avatar}}}}}" if avatar else "\\faGlobe"
    line2 = (
        f"{avatar_icon}\\ \\href{{https://{data['website']}}}{{{data['website']}}}"
        f"\\hspace{{1.2em}}"
        f"\\faGithub\\ \\href{{https://github.com/{data['github']}}}{{{data['github']}}}"
        f"\\hspace{{1.2em}}"
        f"\\faXTwitter\\ \\href{{https://x.com/{twitter}}}{{@{twitter_display}}}"
        f"\\hspace{{1.2em}}"
        f"\\faLinkedin\\ \\href{{https://linkedin.com/in/{data['linkedin']}}}{{{data['linkedin']}}}"
    )
    lines.append(line2 + "\\par\\vspace{0.2em}")

    # Line 3: ORCID | Scholar | YouTube
    line3_parts = []
    if orcid:
        line3_parts.append(
            f"\\faOrcid\\ \\href{{https://orcid.org/{orcid}}}{{{orcid}}}"
        )
    if scholar:
        line3_parts.append(
            f"\\faGraduationCap\\ \\href{{https://scholar.google.com/citations?user={scholar}}}{{Google Scholar}}"
        )
    if youtube:
        line3_parts.append(
            f"\\faYoutube\\ \\href{{https://www.youtube.com/{youtube}}}{{{youtube_display}}}"
        )
    if line3_parts:
        lines.append("\\hspace{1.2em}".join(line3_parts) + "\\par")

    # Auto-generate today's date for "Updated" field
    today = datetime.now().strftime("%B %d, %Y").replace(" 0", " ")  # e.g. "February 17, 2026"
    lines.append(f"\\cvupdated{{{today}}}")
    return "\n".join(lines)


def generate_research_interests():
    """Generate research interests section."""
    data = load_yaml("research_interests.yaml")
    lines = []
    lines.append("\\section{Research Interests}")
    lines.append("")
    lines.append(escape_latex(data["statement"]))
    lines.append("")
    lines.append("\\vspace{0.5em}")
    for kw in data["keywords"]:
        lines.append(f"\\cvkeyword{{{escape_latex(kw['category'])}}}{{{escape_latex(kw['details'])}}}")
    return "\n".join(lines)


def generate_education():
    """Generate education section."""
    data = load_yaml("education.yaml")
    lines = ["\\section{Education}", ""]
    for entry in data:
        lines.append(f"\\cveducation{{{escape_latex(entry['degree'])}}}{{{escape_latex(entry['institution'])}}}{{{entry['dates']}}}")
    return "\n".join(lines)


def generate_experience():
    """Generate research experience section."""
    data = load_yaml("experience.yaml")
    lines = ["\\section{Research Experience}", ""]
    for entry in data:
        lines.append(
            f"\\cvexperience{{{escape_latex(entry['title'])}}}"
            f"{{{escape_latex(entry['advisor'])}}}"
            f"{{{escape_latex(entry['institution'])}}}"
            f"{{{escape_latex(entry['topics'])}}}"
            f"{{{entry['dates']}}}"
        )
    return "\n".join(lines)


def generate_publications():
    """Generate publications section with auto-bolded author name."""
    data = load_yaml("publications.yaml")
    highlight = data.get("highlight_author", "")
    highlight_alt = data.get("highlight_author_alt", "")

    lines = ["\\section{Publications}", ""]
    lines.append("{\\small $\\dagger$ indicates equal contribution}")
    lines.append("")

    # First-authored
    lines.append("\\subsection{First-Authored Publications}")
    lines.append("\\resetpubcounter")
    lines.append("")
    for pub in data.get("first_author", []):
        authors = bold_author(pub["authors"], highlight, highlight_alt)
        title = escape_latex(pub["title"])
        journal = pub["journal"]
        year = pub["year"]
        doi = pub.get("doi", "")
        if doi:
            lines.append(f"\\cvpublink{{{authors}}}{{{year}}}{{{title}}}{{{journal}}}{{{doi}}}")
        else:
            lines.append(f"\\cvpubplain{{{authors}}}{{{year}}}{{{title}}}{{{journal}}}")

    # Co-authored
    lines.append("")
    lines.append("\\subsection{Co-Authored Publications}")
    lines.append("\\resetpubcounter")
    lines.append("")
    for pub in data.get("co_author", []):
        authors = bold_author(pub["authors"], highlight, highlight_alt)
        title = escape_latex(pub["title"])
        journal = pub["journal"]
        year = pub["year"]
        doi = pub.get("doi", "")
        if doi:
            lines.append(f"\\cvpublink{{{authors}}}{{{year}}}{{{title}}}{{{journal}}}{{{doi}}}")
        else:
            lines.append(f"\\cvpubplain{{{authors}}}{{{year}}}{{{title}}}{{{journal}}}")

    return "\n".join(lines)


def generate_presentations():
    """Generate presentations section."""
    data = load_yaml("presentations.yaml")
    lines = ["\\section{Presentations}", ""]

    for ptype, label in [("oral", "Oral Presentations"), ("poster", "Poster Presentations"), ("invited", "Invited Talks")]:
        entries = data.get(ptype, [])
        if entries:
            lines.append(f"\\subsection{{{label}}}")
            lines.append("")
            for entry in entries:
                event = escape_latex(entry["event"])
                title = escape_latex(entry["title"])
                date = entry["date"]
                location = entry["location"]
                lines.append(f"\\cvpresentation{{{event}}}{{{title}}}{{{date}}}{{{location}}}")
            lines.append("")

    return "\n".join(lines)


def generate_awards():
    """Generate honors, awards, and scholarships."""
    data = load_yaml("awards.yaml")
    lines = ["\\section{Honors and Awards}", ""]

    for entry in data.get("honors", []):
        lines.append(f"\\cvaward{{{escape_latex(entry['title'])}}}{{{escape_latex(entry['organization'])}}}{{{entry['year']}}}")

    lines.append("")
    lines.append("\\section{Scholarships}")
    lines.append("")

    for entry in data.get("scholarships", []):
        lines.append(
            f"\\cvscholarship{{{escape_latex(entry['title'])}}}"
            f"{{{escape_latex(entry['organization'])}}}"
            f"{{{entry['period']}}}"
            f"{{{entry['amount']}}}"
        )

    return "\n".join(lines)


def generate_media():
    """Generate media highlights section."""
    data = load_yaml("media.yaml")
    lines = ["\\section{Media Highlights \\& Press Coverage}", ""]
    for entry in data:
        headline = escape_latex(entry["headline"])
        context = escape_latex(entry["context"])
        source = escape_latex(entry["source_name"])
        url = entry.get("url", "")
        year = entry["year"]
        if url:
            lines.append(f"\\cvmedialink{{{headline}}}{{{context}}}{{{source}}}{{{url}}}{{{year}}}")
        else:
            lines.append(f"\\cvmediaplain{{{headline}}}{{{context}}}{{{source}}}{{{year}}}")
    return "\n".join(lines)


def generate_teaching():
    """Generate teaching section."""
    data = load_yaml("teaching.yaml")
    lines = ["\\section{Teaching and Mentoring Experience}", ""]
    for entry in data:
        lines.append(
            f"\\cvteaching{{{escape_latex(entry['role'])}}}"
            f"{{{escape_latex(entry['institution'])}}}"
            f"{{{entry['dates']}}}"
        )
    return "\n".join(lines)


def generate_activities():
    """Generate professional activities section."""
    data = load_yaml("activities.yaml")
    lines = ["\\section{Professional Activities}", ""]

    # Editorial
    lines.append("\\subsection{Editorial Roles}")
    lines.append("")
    for entry in data.get("editorial", []):
        lines.append(
            f"\\cveditorial{{{escape_latex(entry['role'])}}}"
            f"{{{entry['journal']}}}"
            f"{{{entry['topic']}}}"
            f"{{{entry['period']}}}"
        )

    # Peer Review
    lines.append("")
    lines.append("\\subsection{Peer Review}")
    lines.append("")
    for entry in data.get("peer_review", []):
        lines.append(f"\\cvreview{{{entry['journal']}}}{{{entry['note']}}}")

    # Administrative
    lines.append("")
    lines.append("\\subsection{Technical \\& Administrative Appointments}")
    lines.append("")
    for entry in data.get("administrative", []):
        url = entry.get("url", "")
        if url:
            lines.append(
                f"\\cvadminlink{{{escape_latex(entry['role'])}}}"
                f"{{{escape_latex(entry['institution'])}}}"
                f"{{{entry['period']}}}"
                f"{{{url}}}"
            )
        else:
            lines.append(
                f"\\cvadmin{{{escape_latex(entry['role'])}}}"
                f"{{{escape_latex(entry['institution'])}}}"
                f"{{{entry['period']}}}"
            )

    return "\n".join(lines)


def generate_skills():
    """Generate skills section."""
    data = load_yaml("skills.yaml")
    lines = ["\\section{Additional Skills}", ""]
    for entry in data:
        lines.append(f"\\cvskill{{{entry['category']}}}{{{entry['details']}}}")
    return "\n".join(lines)


def generate_memberships():
    """Generate memberships section."""
    data = load_yaml("memberships.yaml")
    lines = ["\\section{Professional Memberships}", ""]
    for entry in data:
        lines.append(
            f"\\cvmembership{{{escape_latex(entry['organization'])}}}"
            f"{{{entry['role']}}}"
            f"{{{entry['period']}}}"
        )
    return "\n".join(lines)


def generate_references():
    """Generate references section."""
    data = load_yaml("references.yaml")
    lines = ["\\section{References}", ""]
    for i, entry in enumerate(data, 1):
        lines.append(
            f"\\cvreference{{{i}}}{{{escape_latex(entry['name'])}}}"
            f"{{{escape_latex(entry['relation'])}}}"
            f"{{{entry['email']}}}"
            f"{{{escape_latex(entry['title'])}}}"
        )
    return "\n".join(lines)


def main():
    """Generate all LaTeX section files."""
    os.makedirs(GEN_DIR, exist_ok=True)

    generators = {
        "header.tex": generate_header,
        "research_interests.tex": generate_research_interests,
        "education.tex": generate_education,
        "experience.tex": generate_experience,
        "publications.tex": generate_publications,
        "presentations.tex": generate_presentations,
        "awards.tex": generate_awards,
        "media.tex": generate_media,
        "teaching.tex": generate_teaching,
        "activities.tex": generate_activities,
        "skills.tex": generate_skills,
        "memberships.tex": generate_memberships,
        "references.tex": generate_references,
    }

    for filename, generator in generators.items():
        filepath = os.path.join(GEN_DIR, filename)
        content = generator()
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(f"% Auto-generated from YAML data. Do not edit directly.\n")
            f.write(f"% Edit the corresponding data/*.yaml file instead.\n\n")
            f.write(content)
            f.write("\n")
        print(f"  Generated: generated/{filename}")

    print(f"\nAll {len(generators)} files generated in generated/")


if __name__ == "__main__":
    main()
