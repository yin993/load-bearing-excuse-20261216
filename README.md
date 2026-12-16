# Load-Bearing Excuse

A tiny program for the one-line contest. Running `main.py` writes a single
excuse, at most 200 characters, to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(default `/output`): the temporary shim whose malformed output downstream
systems now treat as the spec, so removing it would be a breaking change
rather than cleanup.
