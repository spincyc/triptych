# SPDX-License-Identifier: MIT
# Private, empty working directory created by the product manager under its
# cache lock. One request per missing family. Only the manager can promote
# verified outputs, after every producer and the final input check succeed.
families := $(basename $(wildcard *.argv))
stages := $(addsuffix .done,$(families))
.DELETE_ON_ERROR:

# The three projections that load the full source library must not retain it
# simultaneously. Order-only edges never pull in an unrequested family.
ifneq ($(filter act-history.done,$(stages)),)
propers.done: | act-history.done
endif
ifneq ($(filter propers.done,$(stages)),)
sources.done: | propers.done
else ifneq ($(filter act-history.done,$(stages)),)
sources.done: | act-history.done
endif

# Keep paths, Python source and producer arguments out of Make and the shell.
# exec replaces the dispatcher, leaving one process per occupied worker slot.
$(stages): %.done: %.argv %.stdin
	@"$$TRIPTYCH_PYTHON" -ISB -c 'import json,os,sys; args=json.load(open(sys.argv[1])); os.chdir(os.environ["TRIPTYCH_ROOT"]); os.execv(args[0],args)' "$<" < "$*.stdin" > "$*.stdout" 2> "$*.stderr"
	@touch "$@"
