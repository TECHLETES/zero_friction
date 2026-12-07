"""Regression coverage for Billing localized error keys."""

from billing_client.models.localised_error_dto import LocalisedErrorDTO


def test_localised_error_dto_round_trips_integer_and_string_keys() -> None:
    """Accept current string codes and legacy integer codes."""
    for key in (42, "UBL_VATNUMBER_REQUIRED_CUSTOMER"):
        dto = LocalisedErrorDTO.from_dict({"key": key})

        assert dto is not None
        assert dto.to_dict() == {"key": key}
