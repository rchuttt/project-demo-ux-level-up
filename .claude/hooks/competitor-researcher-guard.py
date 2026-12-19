#!/usr/bin/env python3
"""Guard cho agent competitor-researcher (PreToolUse).
- Write/Edit: chỉ cho ghi trong 02-research/competitors/.
- Bash: chỉ cho 2 script của skill (build_appendix.py có thể >> vào 02-research/competitors/) và lệnh đọc đơn giản.
Chặn: exit 2 + lý do ở stderr."""
import json, os, re, shlex, sys

data = json.load(sys.stdin)
tool = data.get("tool_name", "")
inp = data.get("tool_input", {})
root = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd())
allowed_dir = os.path.join(root, "02-research", "competitors")

def block(msg):
    print(f"Bị chặn bởi competitor-researcher-guard: {msg}", file=sys.stderr)
    sys.exit(2)

def inside(path):
    p = os.path.realpath(path if os.path.isabs(path) else os.path.join(root, path))
    return p == allowed_dir or p.startswith(allowed_dir + os.sep)

if tool in ("Write", "Edit"):
    fp = inp.get("file_path", "")
    if not fp or not inside(fp):
        block(f"chỉ được ghi trong 02-research/competitors/ (đang ghi: {fp or 'trống'}).")
    sys.exit(0)

if tool == "Bash":
    cmd = inp.get("command", "").strip()
    try:
        toks = shlex.split(cmd)
    except ValueError:
        toks = []
    scripts = (".claude/skills/evaluating-competitors-products/scripts/count_themes.py",
               ".claude/skills/competitor-research-report/scripts/build_appendix.py")
    if len(toks) >= 2 and toks[0] == "python3" and toks[1] in scripts:
        rest = toks[2:]
        redirect = None
        if ">>" in rest:
            k = rest.index(">>")
            if k != len(rest) - 2:
                block("sau >> chỉ được có đúng một file đích.")
            redirect, rest = rest[k + 1], rest[:k]
        for arg in rest + ([redirect] if redirect else []):
            if arg.startswith("-") or re.search(r"[;&`<>|$]", arg) or ".." in arg or not inside(arg):
                block(f"đối số không hợp lệ hoặc ngoài 02-research/competitors/: {arg}")
        sys.exit(0)
    if re.search(r"[;&`><]|\$\(", cmd):
        block("lệnh Bash chứa ký tự điều hướng/nối lệnh; chỉ cho 2 script của skill hoặc lệnh đọc đơn giản.")
    first = cmd.split("|")[0].split()[:1]
    segs = [s.strip().split()[:1] for s in cmd.split("|")]
    ok = {"ls", "cat", "head", "tail", "wc", "grep", "rg", "sort", "uniq", "pwd"}
    if all(s and s[0] in ok for s in segs):
        sys.exit(0)
    block("lệnh Bash không nằm trong danh sách cho phép (ls, cat, head, tail, wc, grep, rg, sort, uniq, pwd, hai script của skill).")
sys.exit(0)
