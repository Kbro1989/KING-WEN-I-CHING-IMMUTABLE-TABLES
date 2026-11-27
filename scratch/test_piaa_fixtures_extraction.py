import json
import pymupdf
from pathlib import Path

manifest_path = Path("DATASETS/structural_preservation/piaa_fixture_manifest.json")
with open(manifest_path, encoding="utf-8") as f:
    manifest = json.load(f)

pdf_path = manifest["source_document"]["local_pdf_path"]
doc = pymupdf.open(pdf_path)

print(f"Loaded {pdf_path}")
print(f"Total pages: {len(doc)}")

for fix in manifest["fixtures"]:
    fix_id = fix["fixture_id"]
    page_idx = fix.get("page_0based")
    title = fix["fixture_title"]
    print(f"\n--- {fix_id}: {title} (Page {page_idx + 1}) ---")
    page = doc[page_idx]
    
    # Check target tiers
    target_tiers = fix.get("target_tiers", {})
    for tier_name, tier_data in target_tiers.items():
        if isinstance(tier_data, dict) and "bbox" in tier_data:
            b = tier_data["bbox"]
            clip_rect = pymupdf.Rect(b)
            text = page.get_text("text", clip=clip_rect).strip()
            print(f"  [{tier_name}] bbox={b} -> text: {text!r}")
            if "latex" in tier_data:
                print(f"    latex: {tier_data['latex']}")

