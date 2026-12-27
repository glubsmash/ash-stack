"""Validate local records and build an allowlisted participant message."""
import argparse
import json
import shutil
import tempfile
from itertools import zip_longest
from pathlib import Path
import unicodedata

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def check(value, schema, path="record"):
    # Only the schema vocabulary used by this skill.
    kind = schema["type"]
    if kind == "object":
        if not isinstance(value, dict) or set(value) != set(schema["required"]):
            raise ValueError(path + ": missing or unexpected fields")
        for key, child in schema["properties"].items():
            check(value[key], child, path + "." + key)
    elif kind == "array":
        if not isinstance(value, list) or len(value) < schema["minItems"]:
            raise ValueError(path + ": expected nonempty list")
        for i, item in enumerate(value):
            check(item, schema["items"], f"{path}[{i}]")
    elif kind == "string":
        if not isinstance(value, str) or not value.strip() or (
            "enum" in schema and value not in schema["enum"]
        ):
            raise ValueError(path + ": invalid string")
    else:
        raise ValueError("unsupported schema")


def validate(record, kind):
    check(record, read(ROOT / (kind + ".schema.json")))
    if kind == "session":
        steps = record["steps"]
        expected = record["stop"] if record["stop"] in ("done", "quit") else "act"
        if any(s["status"] != "act" for s in steps[:-1]) or steps[-1]["status"] != expected:
            raise ValueError("inconsistent session ending")


def normal(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def brief(profile, start, private):
    validate(profile, "profile")
    validate(start, "start")
    check(private, {"type": "array", "minItems": 1, "items": {"type": "string"}})
    body = json.dumps({"person": profile, **start}, ensure_ascii=False, indent=2)
    content = normal(" ".join([body, *profile["traits"], *profile["models"],
                               profile["background"], profile["motivation"],
                               profile["circumstances"], *start.values()]))
    if any(normal(term) in content for term in private):
        raise ValueError("private phrase in participant material")
    return (ROOT / "participant.md").read_text(encoding="utf-8") + "\n" + body


def show(image):
    """Copy an image or page away from telling names and neighbouring files."""
    source = Path(image)
    page = source.suffix.lower() == ".html"
    if not page and source.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp", ".gif"):
        raise ValueError("unsupported file type")
    staged = Path(tempfile.mkdtemp()) / ("view" + source.suffix.lower())
    shutil.copyfile(source, staged)
    if page:
        return "Use this page. It is what is in front of you now: " + str(staged)
    return "Look at this image. It is what is in front of you now: " + str(staged)


def compare(left, right):
    for record in (left, right):
        validate(record, "session")
    for key in ("profile_version", "task", "conditions", "source", "evidence"):
        if left[key] != right[key]:
            raise ValueError("unmatched " + key)
    differences = []
    for turn, (a, b) in enumerate(zip_longest(left["steps"], right["steps"], fillvalue={}), 1):
        fields = {key: [a.get(key), b.get(key)] for key in sorted(a.keys() | b.keys())
                  if a.get(key) != b.get(key)}
        if fields:
            differences.append({"turn": turn, "fields": fields})
    return {"variants": [left["variant"], right["variant"]],
            "stops": [left["stop"], right["stop"]], "differences": differences}


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    for command, fields in (("validate", ["record"]), ("brief", ["profile", "start", "private"]),
                            ("compare", ["left", "right"])):
        sub = commands.add_parser(command)
        for field in fields:
            sub.add_argument(field, type=read)
        if command == "brief":
            sub.add_argument("--image")
    commands.add_parser("show").add_argument("image")
    args = parser.parse_args()
    try:
        if args.command == "brief":
            message = brief(args.profile, args.start, args.private)
            print(message + ("\n" + show(args.image) if args.image else ""))
        elif args.command == "show":
            print(show(args.image))
        elif args.command == "compare":
            print(json.dumps(compare(args.left, args.right), ensure_ascii=False, indent=2))
        else:
            validate(args.record, "session" if isinstance(args.record, dict)
                     and "steps" in args.record else "profile")
            print("valid")
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
