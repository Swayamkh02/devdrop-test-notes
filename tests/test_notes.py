import storage
import search


def test_add_and_search():
    notes = storage.add([], "Buy milk")
    assert search.search(notes, "MILK") == notes


def test_load_missing_file(tmp_path):
    assert storage.load(tmp_path / "none.json") == []
