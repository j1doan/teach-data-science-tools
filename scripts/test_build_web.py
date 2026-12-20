import re

import build_web as b


def test_twenty_pages_and_one_stylesheet(tmp_path):
    b.build(tmp_path)
    assert sorted(p.name for p in tmp_path.iterdir()) == sorted([b.fname(i) for i in range(20)] + ["style.css"])


def test_every_page_has_the_four_parts_and_a_title(tmp_path):
    b.build(tmp_path)
    for p in tmp_path.glob("*.html"):
        h = p.read_text(encoding="utf8")
        for part in ("Explanation", "Demonstration", "Templates", "Your Turn"):
            assert f"<h2>{part}</h2>" in h, (p.name, part)
        assert 'href="style.css"' in h and "<h1>" in h


def test_no_leftover_markers_and_no_external_files(tmp_path):
    b.build(tmp_path)
    for p in tmp_path.glob("*.html"):
        h = re.sub(r"<script.*?</script>", "", p.read_text(encoding="utf8"), flags=re.S)
        assert "@@" not in h and "{{" not in h, p.name
        assert not re.search(r'(?:src|href)="(?!https://|#|style\.css|w\d\d-)', h), p.name


def test_checker_keys_exist_on_most_pages(tmp_path):
    b.build(tmp_path)
    keyed = [p for p in tmp_path.glob("*.html") if 'data-key="' in p.read_text(encoding="utf8")]
    assert len(keyed) >= 16


def test_code_answers_get_a_language(tmp_path):
    b.build(tmp_path)
    h = (tmp_path / "w07-tue.html").read_text(encoding="utf8")
    assert 'class="ans code" data-lang="sql"' in h
    assert 'class="ans code"' not in (tmp_path / "w09-thu.html").read_text(encoding="utf8")
