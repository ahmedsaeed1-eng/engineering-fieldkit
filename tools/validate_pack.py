"""Validate local Fieldkit documents without executing them or reading linked contents."""
from pathlib import Path
import argparse
import json
import re

LIMIT = 32 * 1024
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"!?\[[^\]\n]*\]\(([^)\s]+)\)")

def validate(root: Path) -> list[str]:
    root = root.resolve()
    findings = []
    skills = root / "skills"
    if not skills.is_dir() or skills.is_symlink():
        return ["Missing regular skills directory"]
    entries = sorted(p for p in skills.iterdir())
    if not entries:
        findings.append("No skill folders found")
    docs = []
    for folder in entries:
        if folder.is_symlink() or not folder.is_dir():
            findings.append(f"{folder.name}: expected regular folder")
            continue
        path = folder / "SKILL.md"
        if path.is_symlink() or not path.is_file():
            findings.append(f"{folder.name}: missing regular SKILL.md")
            continue
        docs.append((path, True))
    readme = root / "README.md"
    if readme.is_symlink() or not readme.is_file():
        findings.append("Missing regular README.md")
    else:
        docs.append((readme, False))
    for path, is_skill in docs:
        label = path.relative_to(root).as_posix()
        try:
            if path.stat().st_size > LIMIT:
                findings.append(f"{label}: document too large")
                continue
            source = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeError):
            findings.append(f"{label}: cannot read UTF-8 document")
            continue
        lines = source.splitlines()
        if is_skill:
            if not lines or lines[0] != "---" or "---" not in lines[1:]:
                findings.append(f"{label}: missing frontmatter")
                continue
            end = lines.index("---",1)
            fields = {}
            for line in lines[1:end]:
                parts = line.split(": ",1)
                if len(parts) != 2 or parts[0] not in {"name","description"} or parts[0] in fields:
                    findings.append(f"{label}: invalid metadata entry")
                    continue
                fields[parts[0]] = parts[1].strip()
            name = fields.get("name","")
            if not NAME.fullmatch(name) or len(name) > 64 or name != path.parent.name:
                findings.append(f"{label}: invalid skill name or folder mismatch")
            if not 1 <= len(fields.get("description","")) <= 1024:
                findings.append(f"{label}: missing or oversized description")
            body = lines[end+1:]
            for heading in ("## Workflow","## Example","## Acceptance gate"):
                if heading not in body:
                    findings.append(f"{label}: missing {heading}")
                elif not any(v.strip() and not v.startswith("#") for v in body[body.index(heading)+1:next((i for i in range(body.index(heading)+1,len(body)) if body[i].startswith("## ")),len(body))]):
                    findings.append(f"{label}: empty {heading}")
        prose=[]
        fence=None
        for line in lines:
            stripped=line.lstrip()
            marker = re.match(r"^(`{3,}|~{3,})", stripped)
            if marker and (fence is None or (marker.group()[0]==fence[0] and len(marker.group())>=len(fence))):
                fence=marker.group() if fence is None else None
                continue
            if fence is None:
                prose.append(line)
        for target in LINK.findall("\n".join(prose)):
            if target.startswith("#") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:",target):
                continue
            # Only check existence beneath the explicitly supplied root.
            local = (path.parent / target.split("#",1)[0]).resolve()
            if not local.is_relative_to(root):
                findings.append(f"{label}: relative link leaves pack")
            elif not local.is_file():
                findings.append(f"{label}: missing local link {target}")
    return findings

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root",nargs="?",type=Path,default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--json", action="store_true", help="Emit a versioned JSON report")
    args = parser.parse_args()
    findings = validate(args.root)
    if args.json:
        print(json.dumps({"schema_version": 1, "valid": not findings, "findings": findings}))
        return int(bool(findings))
    if findings:
        for finding in findings:
            print(finding)
        return 1
    print("Pack structure and local document links validated.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
