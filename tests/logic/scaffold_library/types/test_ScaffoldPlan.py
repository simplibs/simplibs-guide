from simplibs.guide.logic.scaffold_library import ScaffoldPlan


def test_the_plan_has_exactly_two_keys_with_their_types() -> None:
    assert ScaffoldPlan.__annotations__ == {"folders": list[str], "files": dict[str, bytes]}


def test_every_key_is_required() -> None:
    assert ScaffoldPlan.__required_keys__ == frozenset({"folders", "files"})
    assert ScaffoldPlan.__optional_keys__ == frozenset()


def test_at_run_time_a_plan_is_a_plain_dict() -> None:
    plan = ScaffoldPlan(folders=["docs"], files={"a.txt": b"a"})

    assert type(plan) is dict
    assert plan == {"folders": ["docs"], "files": {"a.txt": b"a"}}
