"""Progress tracker CLI.

Usage:
  python scripts/progress.py next                 -> next pending topic (all subjects)
  python scripts/progress.py list [subject]       -> list topics/status
  python scripts/progress.py done <subject> <num> -> mark done
"""
import sys, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def load():
    return json.loads((ROOT / "progress.json").read_text(encoding="utf-8"))

def save(p):
    (ROOT / "progress.json").write_text(json.dumps(p, indent=2), encoding="utf-8")

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "next"
    prog = load()
    if cmd == "next":
        for sname, data in prog["subjects"].items():
            for t in data["topics"]:
                if t["status"] == "pending":
                    print(f"{sname} {t['num']:02d} {t['slug']} | {t['title']}")
                    return
        print("ALL DONE")
    elif cmd == "done":
        sname, num = sys.argv[2], int(sys.argv[3])
        for t in prog["subjects"][sname]["topics"]:
            if t["num"] == num:
                t["status"] = "done"
                save(prog)
                print(f"marked done: {sname} {num:02d} {t['slug']}")
                return
        print("topic not found"); sys.exit(1)
    elif cmd == "list":
        filt = sys.argv[2] if len(sys.argv) > 2 else None
        for sname, data in prog["subjects"].items():
            if filt and filt != sname:
                continue
            done = sum(1 for t in data["topics"] if t["status"] == "done")
            print(f"== {sname}: {done}/{len(data['topics'])} done")
            for t in data["topics"]:
                print(f"  {t['num']:02d} [{t['status']:7s}] {t['slug']}")
    else:
        print("unknown command"); sys.exit(1)

if __name__ == "__main__":
    main()