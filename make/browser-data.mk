# SPDX-License-Identifier: MIT
# Deterministic browser-data stages driven directly by GNU Make.
# Each family builds once into $(BROWSER_DATA_DIR) through its owning producer
# and refreshes only when its inputs change; no tracked descriptor or double
# cold build is used.

BROWSER_DATA_DIR ?= $(or $(TRIPTYCH_BROWSER_DATA_ROOT),build/browser-data)
BROWSER_DATA_STAMPS := $(BROWSER_DATA_DIR)/.stamps
BROWSER_DATA_STAGE := $(PYTHON) scripts/_browser_data.py
BROWSER_DATA_FAMILIES := bibles encyclicals act-history calendar catena documents \
	ordinary paragraphs propers readings rubrics sources web-editions

.PHONY: browser-data prepare-browser-data clean-browser-data \
	$(addprefix browser-data-,$(BROWSER_DATA_FAMILIES)) _browser-data-force

_browser-data-force:

ifeq ($(strip $(TRIPTYCH_BROWSER_DATA_PREPARED)),)
$(BROWSER_DATA_STAMPS)/%.stamp: _browser-data-force
	@$(BROWSER_DATA_STAGE) build --family $* --out "$(BROWSER_DATA_DIR)" \
		$(if $(filter web-editions,$*),--jobs "$(PDF_JOBS)")
else
$(BROWSER_DATA_STAMPS)/%.stamp:
	@test -f "$@" || { printf 'Missing prepared browser data stamp: %s\n' "$@" >&2; exit 1; }
endif

$(foreach family,$(BROWSER_DATA_FAMILIES),\
	$(eval browser-data-$(family): $(BROWSER_DATA_STAMPS)/$(family).stamp))

# Keep the two largest source-library consumers from peaking memory together
# when both are requested in the same Make invocation.
ifneq ($(filter browser-data-propers browser-data prepare-browser-data public-site public-site-artifact public-preview pages-site pages-site-members pages-protected-writer pages-source-checks pages-source-products pages-generated-checks check-deployment-sources deployment-source-gates check-research-sources verify-pages release-check all deployment-propers,$(or $(MAKECMDGOALS),all)),)
$(BROWSER_DATA_STAMPS)/sources.stamp: | $(BROWSER_DATA_STAMPS)/propers.stamp
endif

browser-data: $(addprefix $(BROWSER_DATA_STAMPS)/,$(addsuffix .stamp,$(BROWSER_DATA_FAMILIES)))
prepare-browser-data: browser-data

clean-browser-data:
	rm -rf -- "$(BROWSER_DATA_DIR)"
