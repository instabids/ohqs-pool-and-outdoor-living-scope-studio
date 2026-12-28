# OHQS Pool, Leak & Outdoor Living Adaptive Scope Studio

Offline-first, zero-cookie, zero-fetch client-side **Pool, Leak Detection, Lawn/Artificial Turf, Deck, Fence & Outdoor Living Scope Studio** powered by the **Open Home Quote Standard (`OHQS v1.16.0`)** — bundling all **91 published adaptive trade packs**, **89 live 5-module trade packs**, and **77 published flagship municipal `.gov` permit overlays across 45 U.S. states + DC (`63` cities, including Phoenix, AZ & Tampa, FL)**.

- **Live Studio (GitHub Pages):** [instabids.github.io/ohqs-pool-and-outdoor-living-scope-studio](https://instabids.github.io/ohqs-pool-and-outdoor-living-scope-studio/)
- **Canonical Spec:** [instabids/open-home-quote-standard (`v1.16.0`)](https://github.com/instabids/open-home-quote-standard)

## Highlights

- **Wave 20 Pool & Leak Family + Outdoor Living Presets:** 1-click access to `pool_service.maintenance`, `swimming_pool.repair`, `pool_leak_detection.repair`, `pool_equipment.replacement`, `swimming_pool.installation`, `swimming_pool.renovation`, `lawn_mowing.maintenance`, `artificial_turf.installation`, `artificial_turf.repair`, `landscaping.installation`, `deck.installation`, `fence.installation`, `concrete.installation`, and `tree_removal.maintenance` — plus all **91 OHQS v1.16.0 packs**.
- **Adaptive `v1.1` Light-Job Streamlining:** Automatically hides heavy municipal permit clutter on `complexity_tier: "light"` / `permit_relevance: "none"` scopes (e.g., `pool_service.maintenance`, `lawn_mowing.maintenance`) with a 1-tap override toggle, while surfacing dated `.gov` pool-barrier, fence, and deck permit summaries on structural jobs.
- **Pure-Math Pool & Outdoor Geometry Strip:** Deterministic local calculations for pool gallons & 8-hr turnover GPM, fence posts & concrete bags, deck board rows, and artificial turf roll length & infill — strictly zero invented dollar prices.
- **1-Tap `Send to Any Contractor` Exports:** Print/PDF, Markdown (`.md`), CSV (`.csv`), and JSON (`.json`) packets with anonymous `Bidder A / Bidder B / Bidder C` comparison slots, zero cookies, zero browser storage, zero `innerHTML`, and `STANDARD.md §3.5` ground-level / dry-footing safe photo prompts.

## Regenerate & Validate Locally

```bash
python3 scripts/sync_pool_outdoor_data.py
python3 tests/validate_pool_outdoor_studio.py
```

## License

- Studio HTML/JS/CSS & scripts: **MIT License** ([LICENSE](LICENSE))
- Bundled OHQS v1.16.0 packs & municipal `.gov` overlays: **CC BY 4.0** ([DATA-LICENSE.md](DATA-LICENSE.md)) — InstaBids Labs, Inc. ([instabids.ai](https://instabids.ai)).
