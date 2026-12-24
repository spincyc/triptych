# SPDX-License-Identifier: MIT
# One producer for the parsed source library, shared by every check that reads it.
#
# Each of those checks is a fresh process, and after an edit under `src/` the
# first to start has to rebuild build/source-library. Without an owner in the
# graph, `make -jN` starts them together. `prepare` builds the entry once and
# always succeeds on a graph with errors, so each check still runs and still
# reports its own refusal. Tools run outside Make share the same entry and wait
# on the same lock (tools/source-library, `_sole_builder`).

.PHONY: source-library
source-library:
	@$(PYTHON) $(SOURCE_LIBRARY_TOOL) prepare

# Gates reserve one CPU each, but nothing else can use the library until this
# finishes, so it keeps the caller's own allowance.
source-library: private export PYTHON_CPU_COUNT := $(or $(PYTHON_CPU_COUNT),default)

SOURCE_LIBRARY_CONSUMERS := check-source-graph check-source-family-migration \
	deployment-calendar-masses deployment-propers
$(SOURCE_LIBRARY_CONSUMERS): | source-library

# Prepared browser data is only checked for presence and reads no source.
SOURCE_LIBRARY_FAMILIES := act-history propers
ifeq ($(strip $(TRIPTYCH_BROWSER_DATA_PREPARED)),)
$(foreach family,$(SOURCE_LIBRARY_FAMILIES),$(BROWSER_DATA_STAMPS)/$(family).stamp): | source-library
endif
