# Individual project by Bishant Gharti Chhetri
"""Capture real app screens using an isolated browser; never autoplay audio."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8503")
    parser.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    args = parser.parse_args()
    out = ROOT / "docs/evidence"
    out.mkdir(exist_ok=True)
    records = []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chrome, headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 1050}, device_scale_factor=1)
        page.goto(args.url, wait_until="domcontentloaded")
        page.get_by_role("heading", name="Your spending snapshot").wait_for(timeout=120000)
        overview = page.get_by_role("tabpanel", name="Spending overview")
        overview.locator(".js-plotly-plot").first.wait_for()
        page.screenshot(path=str(out / "01_overview.png"))
        records.append({"file": "01_overview.png", "caption": "The running overview with 400 fictional transactions and exact total £22,082.25. This is interface evidence, not participant evaluation."})
        page.get_by_role("tab", name="Classify a transaction").click()
        page.get_by_role("textbox", name="Description", exact=True).fill("TESCO EXPRESS 0831")
        page.get_by_role("button", name="Predict category", exact=True).click()
        panel = page.get_by_role("tabpanel", name="Classify a transaction")
        panel.locator('[data-testid="stMetricValue"]').filter(has_text="Transport").wait_for(timeout=30000)
        panel.locator(".js-plotly-plot").wait_for()
        page.screenshot(path=str(out / "02_known_failure.png"))
        records.append({"file": "02_known_failure.png", "caption": "The previously documented TESCO EXPRESS 0831 probe is again suggested as transport, although its intended reference category is groceries. The high score does not guarantee correctness."})
        page.get_by_role("tab", name="Model evaluation", exact=True).click()
        panel = page.get_by_role("tabpanel", name="Model evaluation", exact=True)
        panel.get_by_role("heading", name="Measured performance, with a held-out test set").wait_for()
        panel.locator(".js-plotly-plot").first.wait_for()
        page.screenshot(path=str(out / "03_evaluation.png"))
        records.append({"file": "03_evaluation.png", "caption": "The model evaluation screen shows baseline comparisons, a confusion matrix and learning curves. Results concern the synthetic fixture and do not establish real-bank accuracy."})
        page.get_by_role("tab", name="Spending overview").click()
        page.get_by_role("button", name="Generate spoken summary", exact=True).click()
        page.locator("audio").wait_for(timeout=90000)
        page.get_by_role("heading", name="Listen to your spending summary").scroll_into_view_if_needed()
        page.screenshot(path=str(out / "04_voice_controls.png"))
        assert page.locator("audio").evaluate("a => a.paused && !a.autoplay")
        records.append({"file": "04_voice_controls.png", "caption": "Offline speech was generated and the audio player is paused. This demonstrates controls and audio availability, not pronunciation, audible delivery or a physical speaker test."})
        browser.close()
    for row in records:
        row["sha256"] = hashlib.sha256((out / row["file"]).read_bytes()).hexdigest()
    manifest = {"captured_utc": datetime.now(timezone.utc).isoformat(),
                "source": "Actual local Streamlit app, automated Chrome session", "viewport": {"width": 1440, "height": 1050},
                "screenshots": records, "participant_study": False, "hardware_test": False, "audio_played": False}
    (out / "capture_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
