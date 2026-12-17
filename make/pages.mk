# SPDX-License-Identifier: MIT
# Actions owns runner selection, permissions, cache and artifact transport.
# The root Makefile loads these stages too. Setup and the sparse receipt worker
# invoke this file directly so they need neither document discovery nor PyYAML.
PYTHON ?= python

.PHONY: pages-index-history pages-check-revision pages-dependencies pages-check-mirrors \
	pages-runtime pages-bootstrap-products pages-pandoc pages-check-notices \
	pages-bootstrap-figures pages-verify-site pages-retain-figures \
	pages-artifact pages-artifact-budget pages-site-key \
	pages-prepare-print pages-print-pins pages-print-reference pages-print-toolchain \
	pages-print-compile pages-print-summary pages-verify-print

pages-print-pins pages-index-history: private SHELL := /bin/bash

pages-index-history:
	git config core.untrackedCache true
	set -o pipefail; git rev-parse HEAD | git commit-graph write --stdin-commits --changed-paths

pages-check-revision:
	@test "$$(git rev-parse HEAD)" = "$${GITHUB_SHA:?}"

pages-dependencies:
	$(PYTHON) -m pip install --disable-pip-version-check -r requirements-public-alpha.txt -r requirements-tools.txt

pages-check-mirrors:
	$(PYTHON) -m unittest tools.tests.test_site_languages.RepositoryParityTest.test_every_mirror_matches_its_english_page

pages-runtime:
	$(PYTHON) scripts/_native_tex_assets.py hydrate --fetch

pages-bootstrap-products:
	$(PYTHON) scripts/_browser_cache_bootstrap.py --fetch

# GITHUB_PATH takes effect at the next step. Verify the actual binary there.
pages-pandoc:
	$(PYTHON) scripts/_install_web_edition_pandoc.py --fetch --bin-dir "$${RUNNER_TEMP:?}/web-edition-toolchain"
	@printf '%s\n' "$$RUNNER_TEMP/web-edition-toolchain" >> "$${GITHUB_PATH:?}"

pages-check-notices:
	@test "$$(command -v pandoc)" = "$${RUNNER_TEMP:?}/web-edition-toolchain/pandoc"
	$(PYTHON) -m unittest tools.tests.test_site_languages.WebEditionNoticeTest.test_pandoc_renders_the_spanish_notices

pages-bootstrap-figures:
	timeout 15s $(PYTHON) .github/scripts/bootstrap-web-figures.py .scratch/pages-web-figures || \
		echo "Continuing with available figure candidates"

# The coordinator keeps independent source snapshots open across Make's
# protected writer and read-back, and authenticates the other jobs' gates.
pages-verify-site:
	$(PYTHON) .github/scripts/pages-native-reference.py --verify-site

pages-retain-figures:
	rm -rf -- .scratch/pages-web-figures
	cp -R build/web-figures .scratch/pages-web-figures

# Work from the verified, read-only site. Export the key to the receipt worker
# only after both checks pass, including on a retry with a prior key on disk.
pages-artifact: pages-artifact-budget pages-site-key
	@set -eu; key=$$(cat "$${RUNNER_TEMP:?}/pages-site-key"); \
		case "$$key" in *[!0-9a-f]*) exit 1;; esac; \
		test "$${#key}" -eq 64; \
		printf 'key=%s\n' "$$key" >> "$${GITHUB_OUTPUT:?}"

pages-artifact-budget:
	$(PYTHON) .github/scripts/check-pages-artifact-budget.py build/public-alpha/site

pages-site-key:
	$(PYTHON) .github/scripts/verify-native-print.py site-key --site build/public-alpha/site \
		--revision "$${GITHUB_SHA:?}" > "$${RUNNER_TEMP:?}/pages-site-key"

# Use the root Makefile for this goal. Only two shards have canonical gates.
# Each can run beside the reference preparation, and both must pass before
# Actions may upload that partition's source-derived reference.
pages-prepare-print: pages-print-reference \
	$(if $(filter 2/%,$(PRINT_SHARD)),check-proper-chronology-current) \
	$(if $(filter 3/%,$(PRINT_SHARD)),check-source-graph)

pages-print-pins:
	@[[ "$$TEXLIVE_IMAGE" =~ ^ghcr\.io/[a-z0-9._/-]+@sha256:[0-9a-f]{64}$$ ]] || \
		{ echo 'TEXLIVE_IMAGE must name an immutable digest' >&2; exit 1; }
	@[[ "$$ARCH_SNAPSHOT" =~ ^[0-9]{4}/[0-9]{2}/[0-9]{2}$$ ]] || \
		{ echo 'ARCH_SNAPSHOT must name a daily archive' >&2; exit 1; }

pages-print-reference: pages-print-pins
	$(PYTHON) tools/tpt native-print-compile prepare --shard "$${PRINT_SHARD:?}" --out "$${PRINT_COMPILE_OUT:?}" \
		--publication-sources --export-reference "$${RUNNER_TEMP:?}/native-print-reference" \
		--run-id "$${GITHUB_RUN_ID:?}" --run-attempt "$${GITHUB_RUN_ATTEMPT:?}"

pages-print-toolchain: pages-print-pins
	docker build --target toolchain \
		--build-arg "PRINT_BASE=$$TEXLIVE_IMAGE" --build-arg "ARCH_SNAPSHOT=$$ARCH_SNAPSHOT" \
		--tag "triptych-print-compile:$${GITHUB_RUN_ID:?}" containers/native-print

pages-print-compile: pages-print-toolchain
	docker run --rm --network none --user "$$(id -u):$$(id -g)" \
		--volume "$${GITHUB_WORKSPACE:?}:$$GITHUB_WORKSPACE" --workdir "$$GITHUB_WORKSPACE" \
		--tmpfs /tmp --env HOME=/tmp --env PYTHONDONTWRITEBYTECODE=1 \
		"triptych-print-compile:$${GITHUB_RUN_ID:?}" \
		python tools/tpt native-print-compile compile --out "$${PRINT_COMPILE_OUT:?}" --jobs "$$(nproc)"

pages-print-summary:
	cat "$${PRINT_COMPILE_OUT:?}/summary.json" || true

pages-verify-print:
	$(PYTHON) .github/scripts/verify-native-print.py join --receipts .scratch/print-shards \
		--shards "$${PAGES_PRINT_SHARDS:?}" --revision "$${GITHUB_SHA:?}" --site-key "$${SITE_KEY:?}"
