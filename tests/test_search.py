from jobfeed.feed import load, search


def test_default_is_fresher_only_newest_first():
    r = search(load())
    assert r and all(j["posted_on"] >= n["posted_on"] for j, n in zip(r, r[1:]))
    assert all(j["experience"] != "5+ years" for j in r)


def test_city_alias_and_case_insensitive_role():
    r = search(load(), city="bangalore", role_contains="ANALYST")
    assert all(j["city"] == "Bengaluru" and "analyst" in j["title"].lower() for j in r)


def test_fresher_only_false_returns_more():
    assert len(search(load(), fresher_only=False)) > len(search(load()))


def test_worker_handler_matches_search():
    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
    from entry import handle
    status, body = handle("https://x.dev/jobs?city=Pune&q=analyst")
    assert status == 200 and body == search(load(), "Pune", "analyst")
    assert handle("https://x.dev/nope")[0] == 404
