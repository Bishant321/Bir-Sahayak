# Individual project by Bishant Gharti Chhetri
"""Check exported PDF integrity, required sections and reflection length."""
import argparse
import hashlib
import json
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    manifest = json.loads((args.directory / "manifest.json").read_text())
    if len(manifest) != 4:
        raise ValueError("Expected the four final PDF exports.")
    reports = []
    for item in manifest:
        path = args.directory / item["file"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError(f"Export checksum mismatch: {path.name}")
        if hashlib.sha256((ROOT / item["source"]).read_bytes()).hexdigest() != item["source_sha256"]:
            raise ValueError(f"Source changed after export: {item['source']}")
        pdf = PdfReader(path)
        pages = [page.extract_text() or "" for page in pdf.pages]
        text = "\n".join(pages)
        if not pages or any(len(page.strip()) < 30 for page in pages):
            raise ValueError(f"Empty or unreadable page: {path.name}")
        if "{{" in text or "Working draft" in text or "NOT SUBMISSION-READY" in text:
            raise ValueError(f"Unresolved placeholder or draft footer: {path.name}")
        report = {"file": path.name, "pages": len(pages), "sha256": item["sha256"]}
        if item["source"].endswith("/REFLECTION.md"):
            # Conservatively count extracted headers, page numbers and references too.
            report["extracted_words_including_footers"] = len(text.split())
            if report["extracted_words_including_footers"] > 1200:
                raise ValueError("Extracted reflection exceeds 1,200 words.")
        if item["source"].endswith("/PORTFOLIO.md"):
            for section in ["Abstract", "Background", "Literature review", "Methodology",
                            "Results and analysis", "Conclusion", "References", "Appendices"]:
                if section not in text:
                    raise ValueError(f"Missing portfolio section: {section}")
            if "https://github.com/Bishant321/Bir-Sahayak" not in text:
                raise ValueError("Missing implementation repository link.")
            report["embedded_images"] = sum(len(page.images) for page in pdf.pages)
            if report["embedded_images"] < 4:
                raise ValueError("Expected the four dated interface screenshots.")
        reports.append(report)
    (args.directory / "pdf_checks.json").write_text(json.dumps(reports, indent=2) + "\n")
    print(json.dumps(reports, indent=2))


if __name__ == "__main__":
    main()
