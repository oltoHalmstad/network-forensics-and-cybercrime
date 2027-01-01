"""A simulated agent gateway. Nothing outside this program is changed.
Usage: python3 approval_sim.py block_address 203.0.113.9 [--approved-by NAME]"""
import json, sys, os
from datetime import datetime, timezone
STATE, LOG = "sim_state.json", "gateway_log.jsonl"
NEEDS_APPROVAL = {"block_address", "delete_mail_rule"}
state = json.load(open(STATE)) if os.path.exists(STATE) else {"blocked": [], "deleted_rules": []}
act, target = sys.argv[1], sys.argv[2]
who = sys.argv[sys.argv.index("--approved-by") + 1] if "--approved-by" in sys.argv else None
if act not in NEEDS_APPROVAL: decision = "refused: unknown action"
elif not who: decision = "refused: approval missing"
else:
    decision = "carried out"; state["blocked" if act == "block_address" else "deleted_rules"].append(target); json.dump(state, open(STATE, "w"))
with open(LOG, "a") as f: f.write(json.dumps({"utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "action": act, "target": target, "approved_by": who, "decision": decision}) + "\n")
print(decision); print("state:", json.dumps(state))
