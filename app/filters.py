"""Filter rules for accommodation search (EPMCDMETST-74029)."""

# "internet" is a separate tag until Q-5 is answered (D-4).
AMENITY_OPTIONS = {"wifi": "Free WiFi", "breakfast": "Breakfast included", "internet": "Internet included"}
TYPE_OPTIONS = {"hotel": "Hotel", "villa": "Villa", "building": "Building"}


def parse_filters(amenities_param: str | None, types_param: str | None) -> tuple[set[str], set[str]]:
    """Parse comma-separated query values; raise ValueError on unknown values."""
    amenities = _parse_group(amenities_param, AMENITY_OPTIONS, "amenities")
    types = _parse_group(types_param, TYPE_OPTIONS, "types")
    return amenities, types


def _parse_group(raw: str | None, allowed: dict[str, str], name: str) -> set[str]:
    if not raw:
        return set()
    values = {value.strip() for value in raw.split(",") if value.strip()}
    unknown = values - allowed.keys()
    if unknown:
        raise ValueError(f"Unknown {name} value(s): {', '.join(sorted(unknown))}")
    return values


def apply_filters(properties: list[dict], amenities: set[str], types: set[str]) -> list[dict]:
    """OR within a group, AND across groups; an empty group imposes no constraint."""
    results = []
    for prop in properties:
        if amenities and not (amenities & set(prop["amenities"])):
            continue
        if types and prop["type"] not in types:
            continue
        results.append(prop)
    return results
