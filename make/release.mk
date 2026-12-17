# SPDX-License-Identifier: MIT
# Tracked updates are explicit. A build or verification can never silently
# replace the expected products, authorize new inputs or commit a revision.
.PHONY: record-browser-products audit-browser-products refresh-corpus-index \
	check-native-runtime verify-pages release-check check-build-graph \
	prepare-native-print compile-native-print

record-browser-products:
	@$(PYTHON) $(BROWSER_PRODUCTS_TOOL) record

audit-browser-products:
	@$(PYTHON) $(BROWSER_PRODUCTS_TOOL) audit

refresh-corpus-index:
	@$(PYTHON) tools/tpt corpus-index refresh --readers

# Order explicitly requested writes and their consumers, never adding an
# implicit write. The index is derived from committed publication inputs.
ifneq ($(filter record-browser-products,$(MAKECMDGOALS)),)
prepare-browser-data check-browser-products refresh-release-bindings refresh-corpus-index check-corpus-index: | record-browser-products
endif
ifneq ($(filter refresh-release-bindings,$(MAKECMDGOALS)),)
check-release-bindings check-public-alpha prepare-public-alpha public-site-artifact public-preview \
	refresh-corpus-index check-corpus-index verify-public-preview verify-public-site verify-pages: | refresh-release-bindings
endif
ifneq ($(filter refresh-corpus-index,$(MAKECMDGOALS)),)
check-corpus-index: | refresh-corpus-index
endif

check-native-runtime:
	@$(PYTHON) scripts/_native_tex_assets.py check

verify-pages: check-curriculum-source-rights | prepare-browser-data
	@$(PYTHON) $(PUBLIC_ALPHA_TOOL) verify --deployment-target github-pages

release-check: public-site verify-pages pages-artifact-budget
.SECONDEXPANSION:
release-check: _RELEASE_SITE := public-site-artifact
verify-pages pages-artifact-budget: | $$(if $$(filter release-check public-site pages-site all public-site-artifact pages-site-members,$$(MAKECMDGOALS)),public-site-artifact,$$(_RELEASE_SITE))

prepare-native-print:
	@$(PYTHON) tools/tpt native-print-compile prepare --out '$(NATIVE_PRINT_COMPILE_OUT)'

compile-native-print: prepare-native-print
	@$(PYTHON) tools/tpt native-print-compile compile --out '$(NATIVE_PRINT_COMPILE_OUT)'

check-build-graph:
	@$(PYTHON) -m unittest $(patsubst %.py,%,$(subst /,.,$(sort $(wildcard \
		tools/tests/test_make*.py tools/tests/test_pages*.py tools/tests/test_source_first_deployment.py \
		tools/tests/test_browser_product*.py))))
