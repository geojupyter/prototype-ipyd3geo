"""Tests for the map widget and its layer and style helpers."""

import pytest

from ipyd3geo import GeoJSON, Graticule, Map, VectorStyle


@pytest.mark.parametrize(
    ("dynamic", "expected"),
    [(True, "pan"), (False, "none"), ("pan", "pan"), ("rotate", "rotate")],
)
def test_map_dynamic(dynamic: bool | str, expected: str) -> None:
    """Map translates each valid dynamic value to its mode."""
    assert Map(dynamic=dynamic).dynamic == expected


def test_map_rejects_bad_dynamic() -> None:
    """Map raises ValueError for an unknown dynamic value."""
    with pytest.raises(ValueError, match="dynamic"):
        Map(dynamic="spin")


def test_vector_style_resolve() -> None:
    """Resolve applies callables and constants and fills in defaults."""
    style = VectorStyle(fill_color=lambda p: p["c"], weight=1)
    assert style.resolve({"c": "red"}) == {
        **VectorStyle.DEFAULTS,
        "fill_color": "red",
        "weight": 1,
    }


def test_geojson_from_string_adds_style() -> None:
    """GeoJSON parses a JSON string and adds a style to each feature."""
    layer = GeoJSON('{"type": "FeatureCollection", "features": [{"properties": null}]}')
    style = layer.data["features"][0]["properties"]["__ipyd3geo_style__"]
    assert style == VectorStyle.DEFAULTS


def test_graticule_rejects_callable_style() -> None:
    """Graticule raises TypeError when a style attribute is callable."""
    with pytest.raises(TypeError, match="callables"):
        Graticule(style=VectorStyle(weight=lambda _: 1))
