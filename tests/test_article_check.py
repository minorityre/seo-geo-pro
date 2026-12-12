import json
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.seo_article_check import inspect_article

URL = "https://shop.example/es/post"
CLI = Path(__file__).parents[1] / "scripts" / "seo_article_check.py"


def inspect(tmp_path, content, suffix=".html", **kwargs):
    path = tmp_path / ("post" + suffix)
    path.write_text(content, encoding="utf-8")
    return inspect_article(path, URL, **kwargs)


def test_navigation_hidden_links_and_headings_do_not_count(tmp_path):
    result = inspect(tmp_path, """<nav><a href="/blog">Blog</a></nav>
    <article><h1><strong>Title</strong></h1>
    <p>Plain copy</p><p hidden><a href="/a">A</a></p>
    <footer><strong>Footer</strong></footer><a href="#">Aquí</a></article>""")
    assert set(result["review"]) >= {"no_body_link", "no_body_emphasis", "invalid_href"}
    assert not result["links"]


def test_markdown_preserves_context_and_checks_expected_links(tmp_path):
    result = inspect(tmp_path, """# Guía
**Redondea hacia arriba**. [Ver patrón][p] y [fuente](https://shop.example.org/prueba).

[p]: ./patron

```
[code](/fake)
```
""", ".md", links=["/es/patron"], emphasis=["redondea hacia arriba"], phrases=["Redondea hacia"])
    assert result["review"] == {}
    assert [link["kind"] for link in result["links"]] == ["internal", "external"]
    assert result["links"][0]["anchor"] == "Ver patrón"


def test_placeholder_fragment_and_missing_alt(tmp_path):
    result = inspect(tmp_path, """<main><p>Texto <strong>útil</strong></p>
    <a href="#missing">Salt</a><a href="javascript:void(0)">Go</a>
    <img src="/a.png"><img alt="" src="/b.png"></main>""")
    assert set(result["review"]) == {"invalid_href", "broken_fragment", "missing_alt", "no_body_link"}


def test_mismatches_survive_other_good_links_and_bold(tmp_path):
    result = inspect(tmp_path, """<p><strong>Disponible</strong> <a href="/ca/info">Consulta les condicions</a></p>""",
                     links=["/es/info"], emphasis=["Conserva el recibo"], phrases=["ID-37"])
    assert set(result["review"]) == {"missing_link", "missing_emphasis", "missing_text"}


def test_selector_and_base(tmp_path):
    result = inspect(tmp_path, """<base href="https://shop.example/ca/"><article>Old</article>
    <article id="new"><p><b>Text</b> <a href="info"><img src="a" alt="Notes"></a></p></article>""",
                     selector="#new", links=["/ca/info"])
    assert result["review"] == {}
    assert result["links"][0]["anchor"] == "Notes"


@pytest.mark.parametrize("body", ["", "<article></article>", "<article>a</article><article>b</article>", "<script>text</script>"])
def test_missing_or_ambiguous_evidence(tmp_path, body):
    with pytest.raises(ValueError):
        inspect(tmp_path, body)


def test_cli_exit_codes(tmp_path):
    path = tmp_path / "post.md"
    for content, code in [("", 2), ("Solo texto", 1), ("**Texto** [Lee el manual](/manual)", 0)]:
        path.write_text(content, encoding="utf-8")
        run = subprocess.run([sys.executable, str(CLI), str(path), "--url", URL],
                             capture_output=True, text=True)
        assert run.returncode == code
        assert ("error" in json.loads(run.stdout)) == (code == 2)


def test_external_source_does_not_replace_an_internal_link(tmp_path):
    result = inspect(tmp_path, "**Decision** [Source](https://reference.example/page)", ".md")
    assert set(result["review"]) == {"no_internal_body_link"}


def test_generic_anchor_is_flagged_for_editorial_review(tmp_path):
    result = inspect(tmp_path, "**Comparativa** [haz clic aquí](/ver)", ".md")
    assert set(result["review"]) == {"generic_anchor"}
