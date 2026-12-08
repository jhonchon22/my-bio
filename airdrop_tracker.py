#!/usr/bin/env python3
"""Track Web3 testnet / airdrop tasks in a local JSON file.

Usage:
    python airdrop_tracker.py add Rialo --chain "Rialo Testnet" --task "Claim welcome bonus"
    python airdrop_tracker.py list
    python airdrop_tracker.py done 1
    python airdrop_tracker.py stats
"""
import argparse, json, os, sys

FILE = os.environ.get("AIRDROP_TASKS_FILE", "tasks.json")
STATUSES = ("todo", "in-progress", "done", "skipped")

def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)

def save(path, tasks):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(tasks, fh, indent=2, ensure_ascii=False)

def add_task(tasks, project, chain, task, reward=""):
    entry = {"id": max((t["id"] for t in tasks), default=0) + 1,
             "project": project, "chain": chain, "task": task,
             "reward": reward, "status": "todo"}
    tasks.append(entry)
    return entry

def set_status(tasks, task_id, status):
    if status not in STATUSES:
        raise ValueError(f"status must be one of {STATUSES}")
    for entry in tasks:
        if entry["id"] == task_id:
            entry["status"] = status
            return entry
    raise KeyError(f"no task with id {task_id}")

def stats(tasks):
    counts = {s: 0 for s in STATUSES}
    for entry in tasks:
        counts[entry.get("status", "todo")] += 1
    counts["total"] = len(tasks)
    return counts

def main(argv=None):
    p = argparse.ArgumentParser(description="Track airdrop / testnet tasks")
    p.add_argument("--file", default=FILE)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("project"); a.add_argument("--chain", default=""); a.add_argument("--task", required=True); a.add_argument("--reward", default="")
    sub.add_parser("list")
    d = sub.add_parser("done"); d.add_argument("id", type=int)
    sub.add_parser("stats")
    args = p.parse_args(argv)
    tasks = load(args.file)
    if args.cmd == "add":
        e = add_task(tasks, args.project, args.chain, args.task, args.reward); save(args.file, tasks); print(f"added #{e['id']}: {e['project']} - {e['task']}")
    elif args.cmd == "list":
        for e in tasks: print(f"#{e['id']} [{e['status']}] {e['project']} ({e['chain']}): {e['task']}")
    elif args.cmd == "done":
        e = set_status(tasks, args.id, "done"); save(args.file, tasks); print(f"done #{e['id']}: {e['project']}")
    elif args.cmd == "stats":
        print(json.dumps(stats(tasks), indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
