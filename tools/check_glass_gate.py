#!/usr/bin/env python3
"""Verify the GlassGallery offline files and lint the optional Editor record.

No file is modified. A valid record checks completeness, not what happened
in Cities: Skylines II. The gate never approves a release automatically.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
import tempfile

PARTS = {
    "NA_GlassGallery_24m": 288,
    "NA_GlassGallery_24m_Gls": 24,
    "NA_GlassGallery_24m_LOD1": 192,
    "NA_GlassGallery_24m_LOD1_Gls": 24,
    "NA_GlassGallery_24m_LOD2": 144,
}
VIEWS = tuple(f"{light}_{lod}" for light in ("day", "night")
              for lod in ("near", "mid", "far"))
VISUAL = ("vanilla_control", "import_log", "place_and_select", "no_glass_control",
          "glazing_both_sides", "road_clearance", "collision",
          "cold_reopen") + VIEWS
WALK = ("a_to_b", "b_to_a", "disconnected_control",
        "cold_a_to_b", "cold_b_to_a")
META = ("game_build", "playset", "test_map", "road_type", "prefab",
        "portal_a", "portal_b", "camera_setup", "tester")
HEX = re.compile(r"[0-9a-f]{64}")
MAGIC = b"Kaydara FBX Binary  \x00\x1a\x00"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def obj(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(value, dict), f"{path.name}: expected JSON object")
    return value


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def offline(root):
    receipt = obj(root / "receipt.json")
    require(isinstance(receipt.get("parts"), list), "receipt: missing parts")
    seen, versions = set(), {}
    for part in receipt["parts"]:
        require(isinstance(part, dict), "receipt: invalid part")
        name = part.get("name")
        require(isinstance(name, str) and name in PARTS and name not in seen,
                f"receipt: unexpected/duplicated part {name!r}")
        seen.add(name)
        require(part.get("triangles") == PARTS[name], f"{name}: triangle receipt differs")
        path = root / f"{name}.fbx"
        require(path.is_file() and not path.is_symlink(), f"{name}: missing/non-local FBX")
        require(sha(path) == part.get("sha256"), f"{name}: SHA-256 mismatch")
        with path.open("rb") as f:
            head = f.read(27)
        require(len(head) == 27 and head[:23] == MAGIC, f"{name}: not binary FBX")
        versions[name] = struct.unpack("<I", head[23:])[0]
    require(seen == PARTS.keys(), "receipt: incomplete five-part candidate")
    actual = {p.name for p in root.iterdir() if p.suffix.lower() == ".fbx"}
    require(actual == {f"{n}.fbx" for n in PARTS}, "extra or misnamed FBX in candidate folder")
    require(receipt["parts"] and
            isinstance(receipt.get("inputs_sha256"), list) and len(receipt["inputs_sha256"]) == 3,
            "receipt: original input chain not recorded")
    require(sha(root / "NA_GlassGallery_24m_LOD2.fbx") == receipt["inputs_sha256"][2],
            "far control is no longer byte-identical; update the protocol before testing")
    return versions


def is_text(x):
    return isinstance(x, str) and bool(x.strip())


def blank():
    return dict(schema=1, claim="decorative", candidate_receipt_sha256="",
                metadata={k: "" for k in META},
                checks={k: {"status": "not_run", "evidence": ""} for k in VISUAL + WALK})


def lint(data, digest):
    require(data.get("schema") == 1 and data.get("claim") in ("decorative", "walkable"),
            "unsupported schema/claim")
    checks, meta = data.get("checks"), data.get("metadata")
    require(isinstance(checks, dict) and set(checks) == set(VISUAL + WALK),
            "missing or unexpected check IDs")
    require(isinstance(meta, dict) and set(meta) == set(META), "metadata keys do not match template")
    observed = False
    for name, row in checks.items():
        require(isinstance(row, dict) and row.get("status") in ("pass", "fail", "not_run"),
                f"{name}: invalid status")
        if row["status"] != "not_run":
            observed = True
            require(is_text(row.get("evidence")), f"{name}: evidence reference is required")
    if observed or data["claim"] == "walkable":
        require(isinstance(digest, str) and HEX.fullmatch(digest) and
                data.get("candidate_receipt_sha256") == digest,
                "record does not pin this offline candidate receipt")
        require(all(is_text(meta[k]) for k in META), "observations require run metadata")
    required = VISUAL + (WALK if data["claim"] == "walkable" else ())
    pending = [name for name in required if checks[name]["status"] != "pass"]
    require(data["claim"] != "walkable" or not pending, "walkable claim lacks passing required checks")
    return pending


def self_test():
    good = "a" * 64
    base = blank()
    assert lint(base, good) == list(VISUAL)
    try:
        lint(dict(base, claim="walkable"), good)
        raise AssertionError("empty walkable passed")
    except ValueError:
        pass
    base.update(candidate_receipt_sha256=good, metadata={k: "synthetic" for k in META})
    for k in VISUAL + WALK:
        base["checks"][k] = dict(status="pass", evidence=f"synthetic/{k}")
    base["claim"] = "walkable"
    assert lint(base, good) == []
    for mutate in (
        lambda v: v["checks"]["b_to_a"].update(status="not_run"),
        lambda v: v["checks"]["disconnected_control"].update(status="fail"),
        lambda v: v["checks"]["cold_a_to_b"].update(evidence=""),
        lambda v: v["metadata"].update(game_build=""),
        lambda v: v.update(candidate_receipt_sha256="b" * 64),
    ):
        copy = json.loads(json.dumps(base))
        mutate(copy)
        try:
            lint(copy, good)
            raise AssertionError("invalid record passed")
        except ValueError:
            pass
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        parts = []
        for name, tri in PARTS.items():
            p = root / f"{name}.fbx"
            p.write_bytes(MAGIC + struct.pack("<I", 7400) + name.encode())
            parts.append(dict(name=name, triangles=tri, sha256=sha(p)))
        (root / "receipt.json").write_text(json.dumps(dict(
            parts=parts, inputs_sha256=[good, good, parts[-1]["sha256"]])), encoding="utf-8")
        assert set(offline(root).values()) == {7400}
        (root / "extra.fbx").touch()
        try:
            offline(root)
            raise AssertionError("extra FBX passed")
        except ValueError:
            pass
        (root / "extra.fbx").unlink()
        (root / f"{next(iter(PARTS))}.fbx").write_bytes(b"changed")
        try:
            offline(root)
            raise AssertionError("modified file passed")
        except ValueError:
            pass
    print("Self-tests: 11 passed (synthetic; no Editor run).")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--candidate", type=Path, default=Path("prototypes/glass-isolation"))
    ap.add_argument("--editor-record", type=Path)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--template", action="store_true", help="Print a blank JSON record")
    mode.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    try:
        if a.template:
            print(json.dumps(blank(), indent=2, ensure_ascii=False))
        elif a.self_test:
            self_test()
        else:
            versions = offline(a.candidate)
            digest = sha(a.candidate / "receipt.json")
            print("Offline SHA-256 and binary header check: 5/5")
            print("Candidate receipt SHA-256:", digest)
            for name, version in versions.items():
                print(f"  {name}: FBX binary version {version}")
            if a.editor_record:
                pending = lint(obj(a.editor_record), digest)
                print("Editor record structure valid; not independently verified.")
                print("Unresolved required checks:", ", ".join(pending) or "none in record")
                if pending:
                    return 2
            else:
                print("Editor evidence not provided; no import or game acceptance claimed.")
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
