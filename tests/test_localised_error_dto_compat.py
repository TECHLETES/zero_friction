"""Regression coverage for Billing localized error keys."""

import json

import pytest
from billing_client.models.localised_error_dto import LocalisedErrorDTO
from billing_client.models.localised_error_dto_key import LocalisedErrorDTOKey


@pytest.mark.parametrize("key", [42, "UBL_VATNUMBER_REQUIRED_CUSTOMER"])
def test_localised_error_key_round_trips_as_primitive(key: int | str) -> None:
    """The generated oneOf wrapper preserves both wire representations."""
    encoded_key = json.dumps(key)
    model = LocalisedErrorDTOKey.from_json(encoded_key)

    assert model.actual_instance == key
    assert model.to_dict() == key
    assert model.to_json() == encoded_key


def test_localised_error_key_rejects_non_primitive_json() -> None:
    """The generated oneOf wrapper rejects values outside its schema."""
    with pytest.raises(ValueError, match="No match found"):
        LocalisedErrorDTOKey.from_json("{}")


def test_localised_error_dto_round_trips_integer_and_string_keys() -> None:
    """The parent DTO exposes the same integer or string on the wire."""
    for key in (42, "UBL_VATNUMBER_REQUIRED_CUSTOMER"):
        dto = LocalisedErrorDTO.from_dict({"key": key})

        assert dto is not None
        assert dto.to_dict() == {"key": key}
