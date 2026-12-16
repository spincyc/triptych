# Measure a separate browser data origin locally

The Pages site remains self-contained. The optional export stages a complete
mirror of its served `browse/` directory and estimates how much space the
compressed site would need if a separate origin served the bulk packs.
It leaves the site, browser settings and deployment workflow untouched.

From the repository root, use the same environment as the public site build.
In a workspace, set `TRIPTYCH_BROWSER_DATA_ROOT=.scratch/browser-data`.
Start with the complete site from `make public-site`, then run

```sh
python -B .github/scripts/export-browser-data.py
python -B .github/scripts/export-browser-data.py --check
```

Both commands run the public artifact verifier against the checkout and
enforce the GitHub Pages target and full archive budgets. Each reads only
the verifier's private snapshot of the site. The export uses the actual
served catalogues and packed Bible books, which differ from the generator
cache. It includes neither reader build inputs nor native print assets.

The first command writes `.scratch/browser-origin-<digest>/`, where
`<digest>` is the SHA-256 of `browser-data.json` beside `browse/`. The
manifest binds every served data path, byte count and SHA-256 to the
site's publication manifest and checksum list. Installation waits for
the final site and source checks and a read-back of the complete mirror.
Existing exports are never updated in place. Use `--check` to compare the
matching export to a fresh verification of the current site.

The JSON report gives compressed byte counts for the complete snapshot
and a second archive stream omitting only `.json.gz` data packs outside
the same-origin preload list. Both use the Pages budget script's gzip
settings. The projection retains all plain JSON, HTML and checksums.
It estimates potential savings before a change in hosting. The measured
margin is relative to the full archive's hard limit. Reaching zero fails.
Archive metadata can vary between captures.

## Before enabling a separate origin

The [browser data contract](../guidance/web-data.md#packed-jsongz-transport-data-origin-seam-and-artifact-budgets)
allows one data root. Any future configuration of
`window.TRIPTYCH_DATA_BASE_URL` or `triptych-data-base` must point to
the mirror's versioned `browse/` directory, which includes the JSON
indexes as well as the packs. Cross-origin GET and HEAD requests need
CORS access without credentials. Verify the served bytes against the
matching manifest and keep each version available for existing readers.

Generated HTML preloads and the direct Encyclicals JSON download bypass
that setting. A deployment change must preserve or explicitly rework those
links, update the canonical file-set and checksum checks, and verify the
two origins together. Deleting files from the approved site invalidates
its verification. The export performs no upload or activation and grants
no permission to redistribute data.
