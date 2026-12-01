from simplibs.guide.logic.load_manifest import Manifest


def test_the_manifest_has_exactly_three_keys_with_their_types() -> None:
    assert Manifest.__annotations__ == {
        "tokens": list[str],
        "templates": list[dict[str, str]],
        "folders": list[str],
    }


def test_every_key_is_required() -> None:
    assert Manifest.__required_keys__ == frozenset({"tokens", "templates", "folders"})
    assert Manifest.__optional_keys__ == frozenset()


def test_at_run_time_a_manifest_is_a_plain_dict() -> None:
    manifest = Manifest(tokens=["NAME"], templates=[], folders=["docs"])

    assert type(manifest) is dict
    assert manifest == {"tokens": ["NAME"], "templates": [], "folders": ["docs"]}
