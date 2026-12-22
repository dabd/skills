"""Save or read one opted-in, private Socratic Lab journal with the GitHub CLI."""
import argparse
import base64
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote

MARKER = ".socratic-lab.json"
CHECKPOINT = "05 - Session Checkpoint.md"
ROOT = "Socratic-Lab/"
FIXED = {
    "00 - Dashboard.md", "01 - Skill Map.md", "01 - Curriculum.md",
    "02 - Principles.md", "03 - Mistakes and Misconceptions.md",
    "04 - Progress.md", CHECKPOINT, "Curriculum.md",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def api(path, method="GET", data=None):
    cmd = ["gh", "api", "--hostname", "github.com", "--method", method, path]
    if data is not None:
        cmd += ["--input", "-"]
    p = subprocess.run(cmd, input=json.dumps(data) if data is not None else "",
                       text=True, capture_output=True, timeout=40)
    require(p.returncode == 0, f"GitHub {method} failed. Check access and re-read the branch before retrying.")
    return json.loads(p.stdout)


def check_destination(user, repo, write=False):
    owner = repo.get("owner", {})
    login = user.get("login")
    require(login and user.get("id") and str(user["id"]) == str(owner.get("id"))
            and owner.get("login") == login and repo.get("full_name") == login + "/learning",
            "Wrong GitHub account or destination")
    require(repo.get("private") is True and repo.get("visibility") == "private"
            and repo.get("id") and not repo.get("archived") and not repo.get("fork"),
            "A private, active, personal learning repository is required")
    require(not write or repo.get("permissions", {}).get("push") is True, "No write access")


def check_marker(user, repo, marker):
    require(marker.get("schema") == 1 and marker.get("enabled") is True
            and marker.get("owner_id") == str(user["id"])
            and marker.get("repository_id") == str(repo["id"]),
            "Missing, disabled or mismatched journal registration")


def valid_subject(name):
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 80,
            "Use a stable, lowercase, hyphenated journal key")
    return ROOT + name + "/"


def valid_note(name):
    if name in FIXED:
        return
    require(re.fullmatch(r"(?:Concepts|Exercises|Sessions)/[\w][\w .()-]*\.md", name)
            and ".." not in name, "Unrecognised note path")


def read_file(api_root, path, ref):
    file = api(api_root + "/contents/" + quote(path) + "?ref=" + ref)
    require(file.get("type") == "file" and file.get("encoding") == "base64", "Expected a small file")
    return base64.b64decode(file["content"]).decode("utf-8")


def snapshot(write=False):
    user = api("user")
    root = f"repos/{user['login']}/learning"
    repo = api(root)
    check_destination(user, repo, write)
    branch = repo["default_branch"]
    commit = api(root + "/branches/" + quote(branch, safe=""))["commit"]
    head = commit["sha"]
    check_marker(user, repo, json.loads(read_file(root, MARKER, head)))
    return root, branch, head, commit["commit"]["tree"]["sha"]


def paths(root, tree):
    result = api(root + "/git/trees/" + tree + "?recursive=1")
    require(result.get("truncated") is False, "Incomplete tree")
    return {row["path"]: row for row in result["tree"]}


def plan(folder, subject, filenames, entries):
    """Allow only explicitly named, ordinary Markdown notes inside this journal."""
    prefix = valid_subject(subject)
    require(folder.is_dir() and not folder.is_symlink(), "Expected a journal directory")
    require(len(filenames) == len(set(filenames)) and CHECKPOINT in filenames,
            "Name the checkpoint once, together with the changed notes")
    rows = []
    for name in filenames:
        valid_note(name)
        path = folder / name
        require(not path.is_symlink() and not path.parent.is_symlink()
                and path.is_file() and folder.resolve() in path.resolve().parents,
                "Refusing a link or path outside the journal")
        content = path.read_bytes().decode("utf-8")
        require(content.strip() and "\0" not in content, "Empty or invalid note")
        remote = prefix + name
        for parent in Path(remote).parents:
            if str(parent) in entries:
                require(entries[str(parent)]["type"] == "tree", "Remote path collision")
        if remote in entries:
            old = entries[remote]
            require(old["mode"] == "100644" and old["type"] == "blob", "Unexpected file type")
            if name.startswith(("Sessions/", "Exercises/")):
                raise ValueError("History is immutable. Only submit new attempts and session notes.")
        rows.append({"path": remote, "mode": "100644", "type": "blob", "content": content})
    return rows


def save(args):
    root, branch, head, tree = snapshot(write=True)
    require(head == args.base, "Stale checkpoint. Reconcile changes before saving.")
    entries = paths(root, tree)
    rows = plan(args.folder, args.subject, args.files, entries)
    require(snapshot(write=True) == (root, branch, head, tree), "Destination changed")
    new_tree = api(root + "/git/trees", "POST", {"base_tree": tree, "tree": rows})["sha"]
    if new_tree == tree:
        print(json.dumps({"unchanged": head}))
        return
    commit = api(root + "/git/commits", "POST",
                 {"message": "Save Socratic Lab session", "tree": new_tree, "parents": [head]})["sha"]
    require(snapshot(write=True) == (root, branch, head, tree), "Branch changed before save")
    api(root + "/git/refs/heads/" + quote(branch, safe="/"), "PATCH", {"sha": commit, "force": False})
    require(snapshot() == (root, branch, commit, new_tree), "Recheck branch after update")
    for row in rows:
        require(read_file(root, row["path"], commit) == row["content"], "Readback mismatch")
    print(json.dumps({"verified": commit, "notes": len(rows)}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("status")
    resume = sub.add_parser("resume")
    resume.add_argument("subject")
    save_cmd = sub.add_parser("save")
    save_cmd.add_argument("subject")
    save_cmd.add_argument("--base", required=True, help="Head used when reading the notes")
    save_cmd.add_argument("--folder", required=True, type=Path)
    save_cmd.add_argument("files", nargs="+", help="Explicit relative note paths including the checkpoint")
    args = parser.parse_args()
    if args.action == "save":
        save(args)
        return
    root, branch, head, tree = snapshot()
    if args.action == "resume":
        file = valid_subject(args.subject) + CHECKPOINT
        print(json.dumps({"base": head, "checkpoint": read_file(root, file, head)}, ensure_ascii=False))
    else:
        subjects = [p.split("/")[1] for p in paths(root, tree)
                    if re.fullmatch(ROOT + r"[a-z0-9-]+/" + re.escape(CHECKPOINT), p)]
        print(json.dumps({"base": head, "branch": branch, "subjects": sorted(subjects)}))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, AttributeError, subprocess.TimeoutExpired) as exc:
        sys.exit(f"Journal operation stopped. {exc}")
