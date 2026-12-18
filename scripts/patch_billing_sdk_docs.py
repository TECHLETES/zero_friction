"""Make the generated Billing oneOf model example valid and executable."""

import argparse
from pathlib import Path

DOC_PATH = Path("sdk/billing_client/docs/LocalisedErrorDTOKey.md")
DEFAULT_JSON = 'json = "{}"'
DEFAULT_TODO = "# TODO update the JSON string below"
VALID_COMMENT = "# A string key is shown; integer keys are accepted too."
VALID_JSON = """json = '"UBL_VATNUMBER_REQUIRED_CUSTOMER"'"""
DEFAULT_TO_JSON = "print(LocalisedErrorDTOKey.to_json())"
INSTANCE_TO_JSON = "print(localised_error_dto_key_instance.to_json())"


def patch_documentation(root: Path, check: bool = False) -> None:
    """Patch or validate the generated LocalisedErrorDTOKey example.

    Args:
        root: Repository-like root containing the generated SDK.
        check: Validate the generated example without modifying it.

    Raises:
        FileNotFoundError: If the generated model documentation is missing.
        ValueError: If the generated example no longer matches the expected template.
    """
    path = root / DOC_PATH
    source = path.read_text(encoding="utf-8")

    replacements = (
        (DEFAULT_TODO, VALID_COMMENT),
        (DEFAULT_JSON, VALID_JSON),
        (DEFAULT_TO_JSON, INSTANCE_TO_JSON),
    )
    updated = source
    for generated, corrected in replacements:
        if corrected in updated:
            continue
        if updated.count(generated) != 1:
            raise ValueError(f"Expected exactly one {generated!r} in {path}")
        if check:
            raise ValueError(f"Generated documentation patch is missing in {path}")
        updated = updated.replace(generated, corrected, 1)

    if not check and updated != source:
        path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify the generated example without changing it",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="repository-like root containing sdk/ (defaults to this repository)",
    )
    args = parser.parse_args()
    patch_documentation(args.root, check=args.check)
