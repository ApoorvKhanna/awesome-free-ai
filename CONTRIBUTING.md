# Contributing

1. Add or fix a row in `data/providers.json` (fields: id, name, cat, tier, url, base_url, free, limits, card).
2. The free claim must be provable from the provider's **own** page. Third-party blogs don't count.
3. Run `python scripts/build.py` and `python scripts/check_links.py`.
4. Open a PR with the evidence link.

If a free tier ended, open an issue and the row will be removed.
