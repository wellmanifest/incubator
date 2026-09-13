"""Experimental, non-executing plan conformance; never an authority verifier."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent
SCHEMA = json.loads((ROOT / "plan.schema.json").read_text(encoding="utf-8"))
FORMATS = FormatChecker()


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=True, allow_nan=False).encode()).hexdigest()


def timestamp(value):
    if not isinstance(value, str) or not re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]+)?(?:Z|[+-][0-9]{2}:[0-9]{2})", value):
        raise ValueError("RFC3339 timestamp required")
    if value.endswith("-00:00"):
        raise ValueError("unknown local offset is not an authenticated clock")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timezone required")
    return parsed.astimezone(timezone.utc)


@FORMATS.checks("date-time", raises=(ValueError, OverflowError))
def valid_datetime(value):
    # jsonschema's date-time checker otherwise depends on optional extras.
    if not isinstance(value, str):
        return True
    timestamp(value)
    return True


@FORMATS.checks("uri", raises=ValueError)
def valid_uri(value):
    if not isinstance(value, str):
        return True
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9+.-]*:[\x21-\x7e]+", value):
        return False
    parsed = urlsplit(value)
    return parsed.scheme not in {"http", "https"} or bool(parsed.hostname)


def validate(plan, registry, now):
    """Registry is caller-supplied input, NOT verified deployment evidence."""
    findings = []
    for kind, document in (("plan", plan), ("registry", registry)):
        schema = {**SCHEMA, "$ref": "#/$defs/" + kind}
        errors = sorted(Draft202012Validator(schema, format_checker=FORMATS).iter_errors(document),
                        key=lambda e: str(list(e.absolute_path)))
        findings.extend({"code": "DEP-SCHEMA", "path": kind + ":" + "/".join(map(str, e.absolute_path))}
                        for e in errors)
    try:
        clock = timestamp(now)
    except (ValueError, OverflowError):
        findings.append({"code": "DEP-CLOCK"})
    if not findings:
        adapters = registry["adapters"]
        ids = [a["id"] for a in adapters]
        if len(ids) != len(set(ids)):
            findings.append({"code": "DEP-ADAPTER-DUPLICATE"})
        matches = [a for a in adapters if a["id"] == plan["adapter"]["id"]
                   and a["revision"] == plan["adapter"]["revision"]
                   and plan["dependency"]["ecosystem"] in a["ecosystems"]]
        if len(matches) != 1:
            findings.append({"code": "DEP-ADAPTER-UNSUPPORTED"})
        policy, assessment = plan["policy"], plan["assessment"]
        observed = timestamp(plan["observation"]["observedAt"])
        expires = timestamp(plan["observation"]["expiresAt"])
        if observed > clock or expires <= clock or expires <= observed or (
                clock - observed).total_seconds() > policy["maxObservationAgeSeconds"]:
            findings.append({"code": "DEP-OBSERVATION-STALE"})
        if plan["current"]["pin"] == plan["candidate"]["pin"]:
            findings.append({"code": "DEP-NO-CHANGE"})
        if assessment["direction"] != "upgrade":
            findings.append({"code": "DEP-DIRECTION-UNSAFE"})
        if assessment["compatibility"] not in policy["allowedCompatibility"]:
            findings.append({"code": "DEP-COMPATIBILITY"})
        if policy["selection"] == "latest-compatible" and assessment["compatibility"] != "compatible":
            findings.append({"code": "DEP-SELECTION"})
        if assessment["prerelease"] and (not policy["allowPrerelease"] or policy["selection"] == "latest-stable"):
            findings.append({"code": "DEP-PRERELEASE"})
        if policy["mode"] == "verified-auto-merge" and (
                policy["allowedCompatibility"] != ["compatible"] or policy["allowPrerelease"]):
            findings.append({"code": "DEP-AUTO-MERGE-POLICY"})
    return {"schema": "wellmanifest.incubator/dependency-update-result/v0",
            "conformant": not findings, "executionAuthorized": False,
            "evidenceVerified": False, "adapterDeploymentVerified": False,
            "planDigest": digest(plan), "registryDigest": digest(registry),
            "evaluatedAt": now, "findings": findings}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON field")
        result[key] = value
    return result


def load(path):
    with Path(path).open("rb") as stream:
        data = stream.read(1024 * 1024 + 1)
    if len(data) > 1024 * 1024:
        raise ValueError("input too large")
    def invalid_constant(value):
        raise ValueError("non-finite JSON number")
    return json.loads(data, object_pairs_hook=unique_object, parse_constant=invalid_constant)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan")
    parser.add_argument("--adapters", required=True)
    parser.add_argument("--now", required=True, help="Explicit RFC3339 clock; use current UTC for observations")
    args = parser.parse_args()
    try:
        timestamp(args.now)
        result = validate(load(args.plan), load(args.adapters), args.now)
    except (OSError, ValueError, TypeError, RecursionError, OverflowError):
        result = {"conformant": False, "executionAuthorized": False,
                  "findings": [{"code": "DEP-INPUT"}]}
    print(json.dumps(result, sort_keys=True))
    return 0 if result["conformant"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
