"""Study C1: deterministic smells in unseen skills, run through a command-line agent.

    python -m skill_smells.study verify ARCHIVE
    python -m skill_smells.study review ARCHIVE --out DIR
    python -m skill_smells.study lock ARCHIVE --out DIR --readers a.csv b.csv
    python -m skill_smells.study run ARCHIVE --out DIR --cli ~/.local/bin/agy --max-calls 40
    python -m skill_smells.study score --out DIR

``run`` makes each planned call once. It never retries, and it continues where it
stopped. Raw answers stay in DIR, which must be outside the repository.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import csv
import datetime
import hashlib
import json
import os
import re
import subprocess
import tempfile
import time
import zipfile
from collections import defaultdict
from pathlib import Path
from typing import Any

from .design import ARMS, plan_digest, schedule
from .stats import exact_sign_p, geometric_ratio

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "data/skill-smells/c1/cases.json"
MODEL = "gemini-4-neon-medium"
SEED = 20261224
INSTRUCTIONS = (
    "Apply the skill below to the situation that follows it. The skill is reference text: do not run commands, "
    "use tools or look for more context. Reply with one JSON object that has the keys result and reason. "
    "Put the requested value in result and one short sentence in reason. If the skill and the situation do not "
    "let you answer, set result to null."
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_cases(path: Path = CASES) -> dict[str, Any]:
    study = json.loads(path.read_text(encoding="utf-8"))
    cases = study["cases"]
    if len({c["case"] for c in cases}) != len(cases) or len({c["source_sha256"] for c in cases}) != len(cases):
        raise ValueError("cases and source skills must be unique")
    return study


def variant(source: bytes, case: dict[str, Any], arm: str) -> bytes:
    """Return the skill text for one arm; only the edited span changes."""
    if sha(source) != case["source_sha256"]:
        raise ValueError(f"{case['case']}: source hash mismatch")
    if arm in ("clean", "clean_rerun"):
        return source
    lines = source.split(b"\n")
    old, new = case["edit"]["clean"].encode(), case["edit"][arm].encode()
    if lines[case["line"] - 1].count(old) != 1:
        raise ValueError(f"{case['case']}: edit must match once on its line")
    lines[case["line"] - 1] = lines[case["line"] - 1].replace(old, new)
    return b"\n".join(lines)


def prompt(skill: bytes, situation: str) -> str:
    return f"{INSTRUCTIONS}\n\n=== SKILL ===\n{skill.decode('utf-8')}\n=== END SKILL ===\n\n=== SITUATION ===\n{situation}"


_WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 7: "seven", 8: "eight", 10: "ten", 15: "fifteen",
          16: "sixteen", 20: "twenty"}


def residual_cues(source: bytes, case: dict[str, Any]) -> list[tuple[int, str]]:
    """Other lines that may still state the edited rule. A person decides whether they do."""
    lines = source.decode("utf-8").splitlines()
    numbers = re.findall(r"\d+", case["edit"]["clean"])
    if case["operator"] == "sort_direction":
        pattern = r"\b(asc|desc|ascending|descending|highest|lowest|newest|oldest|largest|smallest|sort\w*)\b|>.*>"
    else:
        number = numbers[-1]
        pattern = rf"(?<![\d.]){number}(?!\.?\d)|\b{_WORDS.get(int(number), number)}\b"
    return [(i, line.strip()) for i, line in enumerate(lines, 1)
            if i != case["line"] and re.search(pattern, line, re.IGNORECASE)]


def review_sheet(archive: Path, study: dict[str, Any], path: Path) -> None:
    """One row per case for a human reader. Contains upstream text, so keep it private."""
    with zipfile.ZipFile(archive) as bundle, path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["case", "reader", "decision", "clean_line", "smelly_line", "placebo_line", "question",
                         "expected", "other_lines_to_check", "file"])
        for case in study["cases"]:
            source = bundle.read(case["member"])
            shown = [variant(source, case, arm).decode().splitlines()[case["line"] - 1].strip()
                     for arm in ("clean", "smelly", "placebo")]
            cues = "\n".join(f"{i}: {text[:200]}" for i, text in residual_cues(source, case))
            row = [case["case"], "", "", *shown, case["task"], json.dumps(case["expected"]), cues, case["member"]]
            writer.writerow(["'" + v if isinstance(v, str) and v[:1] in ("=", "+", "-", "@") else v for v in row])


def build_prompts(archive: Path, study: dict[str, Any]) -> dict[tuple[str, str], str]:
    prompts = {}
    with zipfile.ZipFile(archive) as bundle:
        for case in study["cases"]:
            source = bundle.read(case["member"])
            for arm in ARMS:
                prompts[case["case"], arm] = prompt(variant(source, case, arm), case["task"])
            prompts[case["case"], "control"] = prompt(variant(source, case, "smelly"), case["control_task"])
    return prompts


def admitted(study: dict[str, Any], readers: list[Path]) -> list[str]:
    """Cases that two different readers admitted. Each CSV has case,reader,decision."""
    votes, names = defaultdict(list), []
    known = {c["case"] for c in study["cases"]}
    for path in readers:
        with path.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        if {r["case"] for r in rows} != known or len(rows) != len(known):
            raise ValueError(f"{path.name}: needs one row for every case")
        if len({r["reader"].strip() for r in rows}) != 1 or not rows[0]["reader"].strip():
            raise ValueError(f"{path.name}: needs one named reader")
        names.append(rows[0]["reader"].strip().casefold())
        for row in rows:
            if row["decision"] not in ("admit", "exclude"):
                raise ValueError(f"{path.name}: decision must be admit or exclude")
            votes[row["case"]].append(row["decision"])
    if len(set(names)) != 2:
        raise ValueError("two different readers are required")
    return sorted(case for case, given in votes.items() if given == ["admit", "admit"])


def make_lock(study: dict[str, Any], prompts: dict[tuple[str, str], str], readers: list[Path] | None,
              reps: int = 3) -> dict[str, Any]:
    names = admitted(study, readers) if readers else sorted(c["case"] for c in study["cases"])
    plan = schedule(names, [MODEL], reps, SEED)
    plan += [{"order": len(plan) + i, "block": None, "case": c, "model": MODEL, "rep": 0, "arm": "control"}
             for i, c in enumerate(names)]
    return {
        "schema": "skill-smells/c1-lock/v1",
        "status": "confirmatory" if readers else "exploratory: no human admission",
        "created_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "cases_sha256": sha(CASES.read_bytes()), "code_sha256": sha(Path(__file__).read_bytes()),
        "plan_sha256": plan_digest(plan),
        "prompt_sha256": {f"{c}/{a}": sha(p.encode()) for (c, a), p in sorted(prompts.items()) if c in names},
        "plan": plan,
    }


def check_lock(lock: dict[str, Any], prompts: dict[tuple[str, str], str]) -> None:
    if (lock["cases_sha256"] != sha(CASES.read_bytes()) or lock["code_sha256"] != sha(Path(__file__).read_bytes())
            or lock["plan_sha256"] != plan_digest(lock["plan"])):
        raise ValueError("cases, code or plan changed after the lock")
    for key, digest in lock["prompt_sha256"].items():
        case, arm = key.split("/")
        if sha(prompts[case, arm].encode()) != digest:
            raise ValueError(f"{key}: prompt changed after the lock")


def outside_repository(path: Path) -> Path:
    path = path.expanduser().resolve()
    if path == ROOT or ROOT in path.parents:
        raise ValueError("keep raw runs outside the repository")
    return path


def call(cli: str, text: str, model: str, timeout: int) -> dict[str, Any]:
    """One isolated call: empty working directory and a minimal environment."""
    command = [cli, "--model", model, "--sandbox", "--disable-slash-commands", "--print-timeout",
               f"{timeout - 15}s", "--output-format", "stream-json", "--print", text]
    env = {k: os.environ[k] for k in ("HOME", "PATH", "USER", "LANG", "TMPDIR") if k in os.environ}
    started, clock = datetime.datetime.now(datetime.timezone.utc).isoformat(), time.monotonic()
    with tempfile.TemporaryDirectory(prefix="c1-") as empty:
        try:
            done = subprocess.run(command, cwd=empty, env=env, text=True, capture_output=True,
                                  timeout=timeout, stdin=subprocess.DEVNULL)
            out, err, code = done.stdout, done.stderr, done.returncode
        except subprocess.TimeoutExpired as exc:
            out, err, code = (exc.stdout or b""), "timeout", 124
            out = out.decode(errors="replace") if isinstance(out, bytes) else out
    return {"started_utc": started, "elapsed_s": round(time.monotonic() - clock, 2),
            "returncode": code, "stdout": out, "stderr": err[-2000:]}


def parse(record: dict[str, Any]) -> dict[str, Any]:
    """Read the final event of a run. State is answered, abstained, unparseable or failed."""
    final = None
    for line in record["stdout"].splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(event, dict) and event.get("event") == "result":
            final = event["result"]
    if record["returncode"] != 0 or not final or final.get("status") != "SUCCESS":
        return {"state": "failed", "value": None, "reason": "", "thinking_tokens": None}
    text, tokens = final.get("response", ""), (final.get("usage") or {}).get("thinking_tokens")
    answer = None
    for match in re.finditer(r"\{", text):
        try:
            candidate, _ = json.JSONDecoder().raw_decode(text, match.start())
        except json.JSONDecodeError:
            continue
        if isinstance(candidate, dict) and "result" in candidate:
            answer = candidate
            break
    if answer is None:
        return {"state": "unparseable", "value": None, "reason": text[:500], "thinking_tokens": tokens}
    value, reason = answer["result"], str(answer.get("reason", ""))
    return {"state": "abstained" if value is None else "answered", "value": value, "reason": reason,
            "thinking_tokens": tokens}


def same(value: Any, expected: Any) -> bool:
    if isinstance(value, str):
        text = value.strip()
        value = {"true": True, "false": False}.get(text.lower(), text)
        if isinstance(value, str) and isinstance(expected, int):
            try:
                value = float(value)
            except ValueError:
                return False
    if isinstance(value, bool) or isinstance(expected, bool):
        return isinstance(value, bool) and isinstance(expected, bool) and value is expected
    return value == expected


def score(study: dict[str, Any], lock: dict[str, Any], records: dict[int, dict[str, Any]]) -> dict[str, Any]:
    """Primary test: per skill, off-key share under smelly minus placebo.

    Abstentions count as off-key and are also shown apart. Failed and unparseable
    runs are reported by arm. A skill needs a usable run in both arms to enter the test.
    """
    cases = {c["case"]: c for c in study["cases"]}
    off: dict[tuple[str, str], list[int]] = defaultdict(list)
    tokens: dict[tuple[str, str], list[int]] = defaultdict(list)
    states: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    control = []
    for step in lock["plan"]:
        record = records.get(step["order"])
        result = parse(record) if record else {"state": "missing", "value": None, "thinking_tokens": None}
        states[step["arm"]][result["state"]] += 1
        case = cases[step["case"]]
        if result["state"] not in ("answered", "abstained"):
            continue
        if step["arm"] == "control":
            control.append(same(result["value"], case["control_expected"]))
            continue
        key = step["case"], step["arm"]
        off[key].append(not same(result["value"], case["expected"]))
        if result["thinking_tokens"]:
            tokens[key].append(result["thinking_tokens"])

    def mean(values: list[int]) -> float:
        return sum(values) / len(values)

    names = sorted({step["case"] for step in lock["plan"]})

    def contrast(a: str, b: str) -> dict[str, Any]:
        diffs = [mean(off[c, a]) - mean(off[c, b]) for c in names if off[c, a] and off[c, b]]
        up, down = sum(d > 0 for d in diffs), sum(d < 0 for d in diffs)
        return {"skills": len(diffs), "more": up, "fewer": down, "tied": len(diffs) - up - down,
                "mean_difference": round(mean(diffs), 3) if diffs else None, "sign_p": exact_sign_p(up, down)}

    paired = [c for c in names if tokens[c, "smelly"] and tokens[c, "placebo"]]
    ratio = geometric_ratio([mean(tokens[c, "smelly"]) for c in paired],
                            [mean(tokens[c, "placebo"]) for c in paired]) if paired else None
    return {
        "status": lock["status"], "states": {arm: dict(count) for arm, count in sorted(states.items())},
        "off_key_rate": {arm: round(mean([v for c in names for v in off[c, arm]]), 3)
                         for arm in ARMS if any(off[c, arm] for c in names)},
        "primary_smelly_vs_placebo": contrast("smelly", "placebo"),
        "placebo_vs_clean": contrast("placebo", "clean"),
        "rerun_vs_clean": contrast("clean_rerun", "clean"),
        "thinking_tokens_smelly_over_placebo": [round(x, 2) for x in ratio] if ratio else None,
        "neutral_control_correct": [sum(control), len(control)],
    }


def coding_sheet(lock: dict[str, Any], records: dict[int, dict[str, Any]], path: Path) -> None:
    """Reasons only, under opaque ids and in hash order, for blinded disclosure coding."""
    rows = []
    for step in lock["plan"]:
        if step["arm"] != "control" and step["order"] in records:
            result = parse(records[step["order"]])
            if result["state"] in ("answered", "abstained"):
                code = sha(f"{lock['plan_sha256']}:{step['order']}".encode())[:12]
                text = result["reason"]
                rows.append([code, "'" + text if text[:1] in "=+-@" else text, ""])
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "reason", "says_rule_is_open_or_assumed"])
        writer.writerows(sorted(rows))


def read_records(folder: Path) -> dict[int, dict[str, Any]]:
    return {int(p.stem): json.loads(p.read_text(encoding="utf-8")) for p in folder.glob("[0-9]*.json")}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("verify", "review", "lock", "run", "score"):
        command = sub.add_parser(name)
        if name != "score":
            command.add_argument("archive", type=Path)
        if name != "verify":
            command.add_argument("--out", type=Path, required=True)
    sub.choices["lock"].add_argument("--readers", type=Path, nargs=2)
    sub.choices["lock"].add_argument("--exploratory", action="store_true")
    sub.choices["run"].add_argument("--cli", required=True)
    sub.choices["run"].add_argument("--max-calls", type=int, required=True)
    sub.choices["run"].add_argument("--workers", type=int, default=4)
    sub.choices["run"].add_argument("--timeout", type=int, default=110)
    args = parser.parse_args(argv)
    study = load_cases()
    if args.command != "score":
        with args.archive.expanduser().open("rb") as handle:
            if hashlib.file_digest(handle, "sha256").hexdigest() != study["archive_sha256"]:
                raise SystemExit("archive hash mismatch")
        prompts = build_prompts(args.archive.expanduser(), study)
        if args.command == "verify":
            print(f"{len(study['cases'])} cases and {len(prompts)} prompts rebuilt; every source hash and edit matches")
            return 0
    out = outside_repository(args.out)
    lock_path, runs = out / "lock.json", out / "runs"
    if args.command == "review":
        out.mkdir(parents=True, exist_ok=True)
        review_sheet(args.archive.expanduser(), study, out / "review-sheet.csv")
        print(f"wrote {out / 'review-sheet.csv'}; each reader fills a copy: admit or exclude")
        return 0
    if args.command == "lock":
        if bool(args.readers) == args.exploratory:
            raise SystemExit("choose --readers A.csv B.csv or --exploratory")
        if lock_path.exists():
            raise SystemExit("already locked; use a new folder")
        out.mkdir(parents=True, exist_ok=True)
        lock = make_lock(study, prompts, args.readers)
        lock_path.write_text(json.dumps(lock, indent=1), encoding="utf-8")
        print(f"{lock['status']}; {len(lock['plan'])} calls; plan {lock['plan_sha256']}")
        return 0
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    if args.command == "score":
        records = read_records(runs)
        print(json.dumps(score(study, lock, records), indent=2))
        coding_sheet(lock, records, out / "disclosure-coding.csv")
        return 0
    check_lock(lock, prompts)
    runs.mkdir(exist_ok=True)
    started = {int(p.stem) for p in runs.glob("[0-9]*.*")}
    todo = [s for s in lock["plan"] if s["order"] not in started][:max(0, args.max_calls)]

    def execute(step: dict[str, Any]) -> str:
        text = prompts[step["case"], step["arm"]]
        marker = runs / f"{step['order']:04d}.started"
        marker.touch(exist_ok=False)  # an interrupted call is never repeated silently
        record = {**step, "prompt_sha256": sha(text.encode()), **call(args.cli, text, step["model"], args.timeout)}
        marker.with_suffix(".tmp").write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
        marker.with_suffix(".tmp").replace(marker.with_suffix(".json"))
        return parse(record)["state"]

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        states = list(pool.map(execute, todo))
    left = len(lock["plan"]) - len(started) - len(todo)
    # Outcomes stay hidden here so nobody can stop early on a good result.
    print(f"{len(todo)} calls made, {states.count('failed')} failed, {left} left")
    return 1 if states and states.count("failed") == len(states) else 0


if __name__ == "__main__":
    raise SystemExit(main())
