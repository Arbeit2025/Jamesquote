import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import app as m


def client():
    return m.app.test_client()


def test_quote_count_and_sources():
    assert len(m.QUOTES) >= 25
    for q in m.QUOTES:
        assert q["en"] and q["ja"] and q["source"] and isinstance(q["year"], int)


def test_daily_deterministic():
    from datetime import date
    assert m.daily_quote(date(2026, 12, 17)) == m.daily_quote(date(2026, 12, 17))


def test_routes_200():
    c = client()
    for path in ["/", "/random", "/list", "/search?q=habit", "/search?q=Habit", "/concepts", "/works", "/healthz", "/api/quotes", "/api/daily", "/api/random"]:
        r = c.get(path)
        assert r.status_code == 200, path


def test_no_escaped_quotes_in_html():
    c = client()
    html = c.get("/").get_data(as_text=True)
    # CSS/JS must be embedded unescaped ({{ css|safe }} / {{ script|safe }})
    assert "navigator.clipboard" in html
    style = html.split("<style>")[1].split("</style>")[0]
    script = html.split("<script>")[1].split("</script>")[0]
    assert "&#39;" not in style + script and "&#34;" not in style + script
    assert '"Hiragino Mincho ProN"' in style


def test_search_finds_habit():
    c = client()
    html = c.get("/search?q=Habit").get_data(as_text=True)
    assert "fly-wheel" in html
