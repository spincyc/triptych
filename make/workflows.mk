# SPDX-License-Identifier: MIT
# The sparse hygiene and image checkouts use this file directly. Workflow
# inputs travel through the environment, including names with shell syntax.
PYTHON ?= python3

.PHONY: check-tracked-ignored-paths check-tracked-file-sizes ci-tools-dependencies
check-tracked-ignored-paths:
	@$(PYTHON) scripts/check_tracked_ignored_paths.py

check-tracked-file-sizes:
	@$(PYTHON) scripts/check_tracked_file_sizes.py

ci-tools-dependencies:
	@$(PYTHON) -m pip install --disable-pip-version-check -r requirements-tools.txt

# Manual printing and the image release read the same pins. Docker and its
# registry token are deliberately absent from selection and receipt checks.
.PHONY: ci-texlive-pins ci-registry-login ci-print-select ci-print-pull \
	ci-print-build ci-print-verify ci-texlive-build ci-texlive-verify ci-texlive-publish

ci-texlive-pins:
	@$(PYTHON) .github/scripts/texlive-pins.py

ci-registry-login:
	@test -n "$${REGISTRY_TOKEN:?}"
	@printf '%s' "$${REGISTRY_TOKEN:?}" | docker login ghcr.io --username "$${REGISTRY_USER:?}" --password-stdin

ci-print-select:
	@set -eu; mkdir -p "$$PRINT_OUT"; \
	tmp=$$(mktemp "$$PRINT_OUT/selection.XXXXXX"); trap 'rm -f "$$tmp"' EXIT; \
	$(PYTHON) tools/tpt print-document check --document "$$DOCUMENT" --edition "$$PRINT_EDITION" --json > "$$tmp"; \
	mv "$$tmp" "$$PRINT_OUT/selection.json"

ci-print-pull: ci-registry-login
	@docker pull "$${PRINT_BASE:?}"

# In Actions the selected identity crosses the toolchain and credential
# boundary on disk. Honor the same ordering for a combined local invocation.
ci-print-build: $(filter ci-print-select,$(MAKECMDGOALS))
	@set -eu; test -s "$$PRINT_OUT/selection.json"; \
	docker run --rm --network none --user "$$(id -u):$$(id -g)" \
		--volume "$$GITHUB_WORKSPACE:$$GITHUB_WORKSPACE" --workdir "$$GITHUB_WORKSPACE" \
		--env DOCUMENT --env PRINT_EDITION --env PRINT_OUT --env PYTHONDONTWRITEBYTECODE=1 \
		"$$PRINT_IMAGE" python tools/tpt print-document build --document "$$DOCUMENT" \
		--edition "$$PRINT_EDITION" --out "$$PRINT_OUT" --json

ci-print-verify: ci-print-build
	@$(PYTHON) .github/scripts/check-printed-document.py

ci-texlive-build: containers/texlive/Dockerfile
	@set -eu; docker build --tag "$$IMAGE_TAG" \
		--build-arg "BASE=$$BASE" --build-arg "SNAPSHOT=$$SNAPSHOT" \
		--build-arg "PACKAGES=$$PACKAGES" --build-arg "REPOSITORY=$$GITHUB_REPOSITORY" containers/texlive

ci-texlive-verify: ci-texlive-build
	@docker run --rm --interactive --env PACKAGES "$${IMAGE_TAG:?}" bash -s < .github/scripts/verify-texlive.sh

# The token is scoped to this step, after the image probes have passed.
ci-texlive-publish: ci-registry-login
	@set -eu; docker push "$$IMAGE_TAG"; \
	digest=$$(docker inspect --format='{{index .RepoDigests 0}}' "$$IMAGE_TAG"); test -n "$$digest"; \
	bytes=$$(docker image inspect --format='{{.Size}}' "$$IMAGE_TAG"); \
	{ printf '## TeX Live toolchain published\n\n'; \
	  printf 'Tag (mutable, for browsing): `%s`\n\n' "$$IMAGE_TAG"; \
	  printf 'Uncompressed image size: %s bytes (%s MiB)\n\n' "$$bytes" "$$((bytes / 1048576))"; \
	  printf 'Pin this digest in `.github/workflows/pages.yml`:\n\n'; \
	  printf '```yaml\n  TEXLIVE_IMAGE: %s\n```\n' "$$digest"; \
	} >> "$$GITHUB_STEP_SUMMARY"; \
	printf 'TEXLIVE_IMAGE: %s\n' "$$digest"

# The one controlled producer includes mandatory independent rebuilds. Keep
# its ref digest across the artifact upload and the separate privileged step.
.PHONY: ci-acta-guard ci-acta-build ci-acta-verify ci-acta-publish ci-acta-fetchback

ci-acta-guard:
	@test "$$TARGET_REPO" = spincyc/acta-missalis || { echo 'Refusing unexpected Acta publication target' >&2; exit 1; }
	@test "$$DO_PUBLISH" = false || { test "$$DO_PUBLISH" = true && test "$$GITHUB_REF" = refs/heads/main; } || \
		{ echo 'Acta publication requires an explicit dispatch from main' >&2; exit 1; }

ci-acta-build: ci-acta-guard
	@set -eu; mkdir -p build; \
	tmp=$$(mktemp "$$SUMMARY_JSON.XXXXXX"); trap 'rm -f "$$tmp"' EXIT; \
	$(PYTHON) tools/act-history publish-repo --out "$$OUT_REPO" --verify-determinism --verify-gc --json > "$$tmp"; \
	mv "$$tmp" "$$SUMMARY_JSON"; cat "$$SUMMARY_JSON"

ci-acta-verify: ci-acta-build
	@$(PYTHON) .github/scripts/acta-transfer.py verify

ci-acta-publish: ci-acta-guard
	@set -eu; test "$$DO_PUBLISH" = true; test -n "$${ACTA_MISSALIS_PUSH_TOKEN:?}"; \
	askpass=$$(mktemp "$$RUNNER_TEMP/acta-missalis-askpass.XXXXXX"); trap 'rm -f "$$askpass"' EXIT; \
	printf '%s\n' '#!/bin/sh' 'case "$$1" in' \
		'*Username*) echo x-access-token ;;' '*Password*) echo "$$ACTA_MISSALIS_PUSH_TOKEN" ;;' 'esac' > "$$askpass"; \
	chmod 700 "$$askpass"; \
	GIT_ASKPASS="$$askpass" GIT_TERMINAL_PROMPT=0 $(PYTHON) .github/scripts/acta-transfer.py publish --confirm-replace-derived-repo

ci-acta-fetchback: ci-acta-guard
	@test "$$DO_PUBLISH" = true
	@$(PYTHON) .github/scripts/acta-transfer.py fetchback
