#!/usr/bin/env python3
"""Validate ohqs-pool-and-outdoor-living-scope-studio bundled OHQS v1.13.0 data (75/73/77), widened §3.5 safety, DOM safety, and link hygiene."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

EXCLUDED_STATES = {"UT", "NJ", "CT", "RI", "ID"}
STAGED_EXCLUDED_PACKS = {
    "adu.installation",
    "concrete_leveling.repair",
    "epoxy_garage_floor.installation",
    "french_drain.installation",
    "gutter_guard.installation",
    "metal_roofing.installation",
    "spray_foam_insulation.installation",
    "water_softener.installation",
}
REQUIRED_POOL_OUTDOOR_PACKS = {
    "pool_service.maintenance",
    "swimming_pool.repair",
    "pool_leak_detection.repair",
    "pool_equipment.replacement",
    "swimming_pool.installation",
    "swimming_pool.renovation",
    "lawn_mowing.maintenance",
    "artificial_turf.installation",
    "deck.installation",
    "fence.installation",
    "tree_removal.maintenance",
}
REQUIRED_LINKS = [
    "https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder",
    "https://instabids.ai/us/tools/contractor-written-scope-and-change-order-builder",
    "https://instabids.ai/us/building-permits",
    "https://instabids.ai/us/scope-checklists/coverage",
    "https://instabids.ai",
]
WIDENED_UNSAFE_PAT = re.compile(
    r"(?<!never\s)(?<!not\s)(?<!don't\s)(?:open\s+(?:only\s+)?the\s+(?:hinged\s+)?(?:outer\s+)?(?:hinged\s+)?(?:panel|breaker|door)|open\s+the\s+panel|open\s+the\s+breaker|remove\s+the\s+panel\s+cover)"
    r"|inside\s+the\s+breaker"
    r"|(?<!nunca\s)(?<!no\s)(?<!sin\s)(?:abra\s+(?:solo\s+)?la\s+puerta|abrir\s+(?:la\s+puerta\s+del\s+|el\s+)?panel)"
    r"|dentro\s+del\s+panel"
    r"|walk\s+slowly\s+from\s+the\s+leak\s+origin\s+through\s+every\s+wet\s+room"
    r"|recorra\s+lentamente\s+desde\s+el\s+origen\s+de\s+la\s+fuga\s+por\s+cada\s+habitaci"
    r"|with\s+outer\s+door\s+open|con\s+la\s+puerta\s+abatible\s+abierta"
    r"|read\s+the\s+(?:rating|number)\s+(?:stamped|printed)\s+on\s+the\s+main\s+(?:breaker|shutoff)"
    r"|lea\s+el\s+(?:valor|número)\s+(?:grabado|impreso)\s+en\s+(?:la\s+palanca\s+del|el)\s+interruptor\s+principal"
    r"|count\s+breaker\s+handles\s+visible\s+inside\s+the\s+outer\s+door"
    r"|cuente\s+los\s+interruptores\s+visibles\s+dentro\s+de\s+la\s+puerta\s+exterior"
    r"|printed\s+on\s+top\s+switch|if\s+visible\s+on\s+handle|if\s+printed\s+on\s+main\s+breaker"
    r"|brand\s+on\s+the\s+panel\s+door\s+label",
    re.I,
)


def main() -> None:
    data_js = (SITE / "studio-data.js").read_text(encoding="utf-8")
    marker = "window.OHQS_POOL_OUTDOOR_DATA = "
    idx = data_js.index(marker)
    bundle = json.loads(data_js[idx + len(marker):].strip().rstrip(";"))

    trades = bundle["trades"]
    overlays = bundle["overlays"]
    assert bundle["ohqs_version"] == "1.13.0"
    assert len(trades) == 75, f"Expected 75 published trades, got {len(trades)}"
    trade_ids = {t["pack_id"] for t in trades}
    assert REQUIRED_POOL_OUTDOOR_PACKS.issubset(trade_ids), f"Missing pool/outdoor packs: {REQUIRED_POOL_OUTDOOR_PACKS - trade_ids}"
    assert not (trade_ids & STAGED_EXCLUDED_PACKS), f"Excluded staged pack leaked: {trade_ids & STAGED_EXCLUDED_PACKS}"

    for t in trades:
        assert t["complexity_tier"] in {"light", "standard", "heavy"}, f"Bad complexity_tier on {t['pack_id']}"
        assert t["permit_relevance"] in {"none", "conditional", "typical"}, f"Bad permit_relevance on {t['pack_id']}"

    five_mod = [t for t in trades if t["has_five_module"]]
    assert len(five_mod) == 73, f"Expected 73 5-module packs, got {len(five_mod)}"
    for t in five_mod:
        assert len(t["scope_items"]) > 0, f"Empty scope_items on {t['pack_id']}"
        assert len(t["exclusions"]) > 0, f"Empty exclusions on {t['pack_id']}"

    assert len(overlays) == 77, f"Expected 77 overlays, got {len(overlays)}"
    ov_ids = {o["overlay_id"] for o in overlays}
    assert "az-phoenix__work-exempt-from-permit-building-and-electrical" in ov_ids
    assert "fl-tampa__work-exempt-and-express-permits" in ov_ids

    states = {o["state"] for o in overlays}
    cities = {(o["city"], o["state"]) for o in overlays}
    assert len(states) == 46 and "DC" in states
    assert len(cities) == 63
    assert not (states & EXCLUDED_STATES), f"Held state leaked: {states & EXCLUDED_STATES}"

    for o in overlays:
        assert "not legal advice" in o["public_disclaimer"]
        assert "InstaBids does not check, verify, or require contractor licenses or insurance." in o["public_disclaimer"]
        assert len(o["source_urls"]) >= 1

    html = (SITE / "index.html").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    for forbidden in ("innerHTML", "outerHTML", "document.write", "insertAdjacentHTML", "localStorage", "sessionStorage", "document.cookie", "indexedDB", "fetch("):
        assert forbidden not in html, f"Forbidden token {forbidden!r} in site/index.html"

    assert "Send to Any Contractor" in html
    assert "complexity_tier" in html and "permit_relevance" in html
    assert "Bidder A" in html and "Bidder B" in html and "Bidder C" in html
    assert "@media print" in html

    for label, text in (("site/index.html", html), ("README.md", readme), ("site/studio-data.js", data_js)):
        assert not WIDENED_UNSAFE_PAT.search(text), f"Widened §3.5 unsafe instruction in {label}"
        assert not re.search(r"\$\d", text), f"Unexpected dollar figure in {label}"
        assert "instabids.ai/r/" not in text, f"Unprefixed /r/ URL in {label}"
        assert "cornell" not in text.lower(), f"Cornell mention in {label}"

    for label, text in (("site/index.html", html), ("README.md", readme)):
        scrubbed = text.replace("InstaBids does not check, verify, or require contractor licenses or insurance.", "")
        for banned in (
            r"\bpilot\b",
            r"\bnon-pilot\b",
            r"\bbacked by\b",
            r"\bvetted\b",
            r"\bverified\b",
            r"\bapproved\b",
            r"\blicensed\b",
            r"\bcheapest\b",
            r"\blowest\b",
            r"\bguarantees?\b",
            r"\bguaranteed\b",
        ):
            assert not re.search(banned, scrubbed, flags=re.I), f"Banned wording {banned} in {label}"

    for url in REQUIRED_LINKS:
        assert url in html, f"Missing required canonical link {url}"

    for m in re.finditer(r"<a\b[^>]*href=[\"']https://instabids\.ai[^\"']*[\"'][^>]*>", html):
        tag = m.group(0)
        assert 'rel="nofollow noopener noreferrer"' in tag, f"Missing rel=nofollow noopener noreferrer on {tag}"

    print(
        f"POOL_OUTDOOR_STUDIO_OK trades={len(trades)} five_module={len(five_mod)} "
        f"overlays={len(overlays)} jurisdictions={len(states)} cities={len(cities)} "
        f"phoenix=live tampa=live wave20_pool=4/4 staged_excluded=8/8 zero_fetch=true zero_innerHTML=true"
    )


if __name__ == "__main__":
    main()
