#!/usr/bin/env python3
"""Gibt einen oder mehrere Node-RED-Tabs (inkl. aller Nodes) aus der live flows.json als JSON aus.
Aufruf: tab_export.py <tab_id> [<tab_id> ...]   (z.B. tab_matrix1)
Wird vom Config-Backup (Gitea, Host matrix-anzeigen) genutzt, um je Matrix einen Flow-Export abzulegen."""
import json, sys
FLOWS = "/var/lib/homeassistant/app_configs/a0d7b954_nodered/flows.json"
ids = set(sys.argv[1:])
flows = json.load(open(FLOWS))
out = [n for n in flows if n.get("id") in ids or n.get("z") in ids]
if not any(n.get("type") == "tab" for n in out):
    sys.exit("Tab nicht gefunden: %s" % ", ".join(sorted(ids)))
json.dump(out, sys.stdout, indent=2, ensure_ascii=False)
