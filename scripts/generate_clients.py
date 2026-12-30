"""Adapt temporary copies of the HTB bundles for openapi-python-client."""

import json
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from ruamel.yaml import YAML


ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ("v4", "v5", "experience/v1")


def prepare_v4(components: dict) -> None:
    schemas = components["schemas"]
    # Distinct schemas share display titles. Keep the existing public names for
    # the first model in each pair and give the other models unique names.
    for key in (
        "ServerConnection",
        "MachineCard2",
        "SeasonUserRankRanks",
        "UserBasicInfoThumb",
        "VMExtend",
    ):
        schemas[key].pop("title")
    schemas["Messagesuccess"]["title"] = "MessageSuccess"
    schemas["PlayInfo"]["title"] = "SeasonPlayInfo"

    # A binary schema needs response.content even when served as text/html
    # or */*. Only change the parser for binary responses.
    for response in components["responses"].values():
        content = response.get("content", {})
        for media in ("text/html", "*/*"):
            if media not in content:
                continue
            schema = content[media]["schema"]
            if "$ref" in schema:
                schema = schemas[schema["$ref"].split("/")[-1]]
            if schema.get("format") == "binary":
                content["application/octet-stream"] = content.pop(media)

    # The generator supports parameter.schema but ignores parameter.content.
    tags = components["parameters"]["SearchTags"]
    tags["schema"] = tags.pop("content")["application/json"]["schema"]


def prepare_v5(components: dict) -> None:
    schemas = components["schemas"]
    # Machine activity narrows the base's optional nullable blood to a
    # required boolean. Avoid asking the generator to merge bool | None and bool.
    base = schemas["UserProfileActivityBase"]
    machine = schemas["UserProfileActivityMachineBase"]["allOf"]
    machine[0] = {
        **base,
        "properties": {k: v for k, v in base["properties"].items() if k != "blood"},
    }


def encode_search_tags(package: Path) -> None:
    """Serialize the enum list as one JSON value, not repeated query keys."""
    module = package / "api/platform/get_search_fetch.py"
    text = module.read_text()
    assignment = '    params["tags"] = json_tags'
    if text.count(assignment) != 1:
        raise RuntimeError(
            "Check search tag encoding against the generated query builder"
        )
    text = text.replace(
        assignment,
        '    if not isinstance(json_tags, Unset):\n        params["tags"] = json.dumps(json_tags)',
    )
    module.write_text("import json\n" + text)


def generate(package: str, work: Path) -> None:
    name = "openapi." + package.replace("/", ".")
    spec = YAML(typ="safe").load(ROOT / "api" / package / f"{name}.yaml")
    if package == "v4":
        prepare_v4(spec["components"])
    elif package == "v5":
        prepare_v5(spec["components"])

    # The generator dispatches on the model type. When both encodings
    # reference the same model it sets both json= and data= on one request.
    for body in spec["components"].get("requestBodies", {}).values():
        content = body.get("content", {})
        json_schema = content.get("application/json", {}).get("schema", {})
        form_schema = content.get("application/x-www-form-urlencoded", {}).get("schema")
        if "$ref" in json_schema and json_schema == form_schema:
            del content["application/x-www-form-urlencoded"]

    source = work / f"{name}.json"
    source.write_text(json.dumps(spec))
    output = work / package
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            sys.executable,
            "-m",
            "openapi_python_client",
            "generate",
            "--meta",
            "none",
            "--fail-on-warning",
            "--path",
            str(source),
            "--output-path",
            str(output),
        ],
        check=True,
    )
    if package == "v4":
        encode_search_tags(output)

    expected = sum(
        "operationId" in op
        for path in spec["paths"].values()
        for op in path.values()
        if isinstance(op, dict)
    )
    actual = len(
        {p.stem for p in (output / "api").rglob("*.py") if p.name != "__init__.py"}
    )
    if actual != expected:
        raise RuntimeError(
            f"{package} generated {actual} unique methods for {expected} operations"
        )


def main() -> None:
    # A schema or generator failure must leave the checked-in clients intact.
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        for package in PACKAGES:
            generate(package, work)
        for package in PACKAGES:
            dest = ROOT / "pyhtb" / package
            if dest.exists():
                shutil.rmtree(dest)
            shutil.move(work / package, dest)


if __name__ == "__main__":
    main()
