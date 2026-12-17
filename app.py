# -*- coding: utf-8 -*-
"""Jamesquote - William James quotes, works and key concepts.

Quotes are from public-domain works by William James (1842-1910),
cross-checked against Wikiquote (en.wikiquote.org/wiki/William_James)
on 2026-12-17. Japanese translations are original translations for
this project. Sources (work title and year) are shown for every quote.
"""
import random
from datetime import date

from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

# Each quote: en, ja, source, year, detail
QUOTES = [
    {"en": "All our scientific and philosophic ideals are altars to unknown gods.", "ja": "私たちの科学的・哲学的な理想はすべて、未知なる神々に捧げられた祭壇である。", "source": "The Dilemma of Determinism", "year": 1884, "detail": "Harvard Divinity School lecture, 13 March 1884"},
    {"en": "Freedom is only necessity understood.", "ja": "自由とは、理解された必然にほかならない。", "source": "The Dilemma of Determinism", "year": 1884, "detail": ""},
    {"en": "The most any one can do is to confess as candidly as he can the grounds for the faith that is in him, and leave his example to work on others as it may.", "ja": "人ができる最大のことは、自分の中にある信仰の根拠をできる限り率直に告白し、あとは自分の生き方が他者に働きかけるに任せることである。", "source": "The Dilemma of Determinism", "year": 1884, "detail": ""},
    {"en": "Every way of classifying a thing is but a way of handling it for some particular purpose.", "ja": "物事を分類するあらゆる方法は、ある特定の目的のためにそれを取り扱う方法にすぎない。", "source": "The Sentiment of Rationality", "year": 1882, "detail": ""},
    {"en": "Pretend what we may, the whole man within us is at work when we form our philosophical opinions.", "ja": "何と取り繕おうと、哲学的意見を形成するとき、私たちの中では人間全体が働いている。", "source": "The Sentiment of Rationality", "year": 1882, "detail": ""},
    {"en": "Habit is thus the enormous fly-wheel of society, its most precious conservative agent.", "ja": "習慣とは、社会の巨大なはずみ車であり、その最も貴重な保守の担い手である。", "source": "The Principles of Psychology", "year": 1890, "detail": "Ch. 4, Habit"},
    {"en": "The great thing, then, in all education, is to make our nervous system our ally instead of our enemy.", "ja": "したがって教育における大切なことは、私たちの神経系を敵ではなく味方にすることである。", "source": "The Principles of Psychology", "year": 1890, "detail": "Ch. 4, Habit"},
    {"en": "There is no more miserable human being than one in whom nothing is habitual but indecision.", "ja": "優柔不断だけが習慣になっている人間ほど、惨めな人間はいない。", "source": "The Principles of Psychology", "year": 1890, "detail": "Ch. 4, Habit"},
    {"en": "Consciousness, then, does not appear to itself chopped up in bits. A 'river' or a 'stream' are the metaphors by which it is most naturally described.", "ja": "意識は、自分自身に対して、細切れになった断片としては現れない。「川」や「流れ」こそ、それを最も自然に表す比喩である。", "source": "The Principles of Psychology", "year": 1890, "detail": "Ch. 9, The Stream of Thought"},
    {"en": "Properly speaking, a man has as many social selves as there are individuals who recognise him.", "ja": "厳密に言えば、人は、自分を認めてくれる人の数だけ社会的自己を持っている。", "source": "The Principles of Psychology", "year": 1890, "detail": "Ch. 10, The Consciousness of Self"},
    {"en": "Genius, in truth, means little more than the faculty of perceiving in an unhabitual way.", "ja": "天才とは、実のところ、習慣にとらわれない仕方で物事を知覚する能力にほかならない。", "source": "The Principles of Psychology", "year": 1890, "detail": "Ch. 19, Perception"},
    {"en": "The art of being wise is the art of knowing what to overlook.", "ja": "賢くある技術とは、何を見過ごすべきかを知る技術である。", "source": "The Principles of Psychology", "year": 1890, "detail": "Ch. 22, Reasoning"},
    {"en": "My thinking is first and last and always for the sake of my doing.", "ja": "私の思考は、最初から最後まで、そして常に、私の行為のためにある。", "source": "The Principles of Psychology", "year": 1890, "detail": "Ch. 22, Reasoning"},
    {"en": "A purely disembodied human emotion is a nonentity.", "ja": "身体を離れた純粋な人間の感情などというものは、存在しない。", "source": "The Principles of Psychology", "year": 1890, "detail": "Ch. 25, The Emotions"},
    {"en": "We are all ready to be savage in some cause. The difference between a good man and a bad one is the choice of the cause.", "ja": "私たちは皆、何らかの大義のためには野蛮にもなれる。用意はできている。善人と悪人の違いは、その大義の選び方にある。", "source": "Letter to E. L. Godkin", "year": 1895, "detail": "24 December 1895"},
    {"en": "There is but one indefectibly certain truth, and that is the truth that pyrrhonistic scepticism itself leaves standing, - the truth that the present phenomenon of consciousness exists.", "ja": "揺るぎなく確実な真理はただ一つしかない。それは、ピュロン的懐疑主義自身が残しておく真理、すなわち現在の意識という現象が存在するという真理である。", "source": "The Will to Believe and Other Essays in Popular Philosophy", "year": 1897, "detail": ""},
    {"en": "Be not afraid of life. Believe that life is worth living, and your belief will help create the fact.", "ja": "人生を恐れるな。人生は生きるに値すると信じよ。そうすれば、その信念が事実を生み出す助けになる。", "source": "The Will to Believe and Other Essays in Popular Philosophy", "year": 1897, "detail": "Is Life Worth Living?"},
    {"en": "It is only by risking our persons from one hour to another that we live at all. And often enough our faith beforehand in an uncertified result is the only thing that makes the result come true.", "ja": "私たちは、一時間ごとに身を危険にさらすことによってのみ、そもそも生きている。そしてしばしば、保証のない結果への事前の信仰こそが、その結果を実現させる唯一のものである。", "source": "The Will to Believe and Other Essays in Popular Philosophy", "year": 1897, "detail": "Is Life Worth Living?"},
    {"en": "As a rule we disbelieve all the facts and theories for which we have no use.", "ja": "概して私たちは、自分にとって用がない事実や理論は、すべて信じないものである。", "source": "The Will to Believe and Other Essays in Popular Philosophy", "year": 1897, "detail": "The Will to Believe"},
    {"en": "Objective evidence and certitude are doubtless very fine ideals to play with, but where on this moonlit and dream-visited planet are they found?", "ja": "客観的証拠と確実性は、もてあそぶには確かに立派な理想だが、月の光と夢に訪れられるこの惑星のどこで、それらが見つかるというのか。", "source": "The Will to Believe and Other Essays in Popular Philosophy", "year": 1897, "detail": "The Will to Believe"},
    {"en": "Religion, therefore, as I now ask you arbitrarily to take it, shall mean for us the feelings, acts, and experiences of individual men in their solitude, so far as they apprehend themselves to stand in relation to whatever they may consider the divine.", "ja": "したがって宗教とは、ここで便宜的にそう定義させてもらえば、個人が孤独の中で、神的なものとみなす何かとの関係に自分が立っていると捉える限りでの、その人の感情・行為・経験を意味する。", "source": "The Varieties of Religious Experience", "year": 1902, "detail": "Lecture II, Circumscription of the Topic"},
    {"en": "Religion is a man's total reaction upon life.", "ja": "宗教とは、人生に対する人間の全体的な反応である。", "source": "The Varieties of Religious Experience", "year": 1902, "detail": "Lecture II, Circumscription of the Topic"},
    {"en": "The world is all the richer for having a devil in it, so long as we keep our foot upon his neck.", "ja": "悪魔の首に足をかけている限り、世界は悪魔がいることでかえって豊かになる。", "source": "The Varieties of Religious Experience", "year": 1902, "detail": "Lecture II, Circumscription of the Topic"},
    {"en": "Take the happiest man, the one most envied by the world, and in nine cases out of ten his inmost consciousness is one of failure.", "ja": "最も幸福で、世間から最も羨まれる人を取ってみよ。十中八九、その人の最も内奥の意識は失敗の意識である。", "source": "The Varieties of Religious Experience", "year": 1902, "detail": "Lectures VI and VII, The Sick Soul"},
    {"en": "A paradise of inward tranquility seems to be faith's usual result.", "ja": "内面の静けさの楽園こそ、信仰がもたらす通常の結果であるように思われる。", "source": "The Varieties of Religious Experience", "year": 1902, "detail": "Lectures XI, XII, and XIII, Saintliness"},
    {"en": "The gods we stand by are the gods we need and can use, the gods whose demands on us are reinforcements of our demands on ourselves and on one another.", "ja": "私たちが拠り所とする神々は、私たちが必要とし、使うことのできる神々であり、私たちへのその要求が、自分自身や互いへの私たちの要求を強めてくれる神々である。", "source": "The Varieties of Religious Experience", "year": 1902, "detail": "Lectures XIV and XV, The Value of Saintliness"},
    {"en": "I am no lover of disorder and doubt as such. Rather do I fear to lose truth by this pretension to possess it already wholly.", "ja": "私は無秩序や疑いそのものを愛する者ではない。むしろ私は、真理をすでに完全に所有しているという思い上がりによって、真理を失うことを恐れる。", "source": "The Varieties of Religious Experience", "year": 1902, "detail": "Lectures XIV and XV, The Value of Saintliness"},
    {"en": "The most violent revolutions in an individual's beliefs leave most of his old order standing. New truth is always a go-between, a smoother-over of transitions.", "ja": "個人の信念における最も激しい革命でさえ、古い秩序の大部分はそのまま残す。新しい真理は常に仲介者であり、移行を滑らかにするものである。", "source": "Pragmatism", "year": 1907, "detail": "What Pragmatism Means"},
    {"en": "Pluralism lets things really exist in the each-form or distributively. Monism thinks that the all-form or collective-unit form is the only form that is rational.", "ja": "多元論は、物事が「それぞれ」の形で、すなわち分配的に実在することを認める。一元論は、「すべて」の形、集合的統一体の形だけが合理的な形だと考える。", "source": "A Pluralistic Universe", "year": 1909, "detail": "Lecture VII"},
    {"en": "Act as if what you do makes a difference. It does.", "ja": "自分のする事が違いを生むかのように行動せよ。実際に違いを生むのだから。", "source": "Correspondence with Helen Keller", "year": 1908, "detail": "The Correspondence of William James, Vol. 12, p. 135"},
]

CONCEPTS = [
    {"name": "プラグマティズム", "en": "Pragmatism", "text": "観念の意味は、それがもたらす実践的な帰結によって明らかになる、とする考え方。真理も固定的な写しではなく、経験の中で検証され、役立つことによって確かめられていく。『プラグマティズム』（1907）で体系的に示された。"},
    {"name": "根本的経験論", "en": "Radical Empiricism", "text": "経験そのものを出発点とし、意識や物質といった形而上学的な実体を先に置かない立場。物事の「関係」自体も経験されると考え、経験の多様さをそのまま受け止めようとする。"},
    {"name": "意識の流れ", "en": "Stream of Consciousness", "text": "意識は静止した要素の集まりではなく、絶えず流れる川のようなものだという見方。『心理学原理』（1890）第9章で述べられ、後の心理学や文学にも大きな影響を与えた。"},
    {"name": "宗教的経験", "en": "Religious Experience", "text": "教義や制度ではなく、個人が孤独の中で体験する感情・行為・経験として宗教を捉える視点。『宗教的経験の諸相』（1902）では、その多様な実例を集め、起源ではなく「人生への実り」で価値を判断すべきだとした。"},
    {"name": "真理観", "en": "Theory of Truth", "text": "真理は観念が対象を写すことではなく、経験の流れの中で導き、検証され、うまく働くことにある、とする考え。新しい真理は古い意見と新しい事実を結びつけ、移行の衝撃を最小にする仲介者でもある。"},
    {"name": "信じる意志", "en": "The Will to Believe", "text": "証拠だけでは決着がつかず、しかも選択を避けられない場合、情熱的な決断で信じることにも正当性がありうる、とする議論。1896年の講演に由来し、『信じる意志』（1897）に収められた。"},
    {"name": "多元的宇宙", "en": "Pluralistic Universe", "text": "世界は一つの全体に回収されるのではなく、「それぞれ」の形で実在する多くのものからなる、とする見方。『多元的宇宙』（1909）で、一元論への対案として展開された。"},
    {"name": "習慣", "en": "Habit", "text": "習慣は社会の巨大なはずみ車であり、教育とは神経系を敵ではなく味方にすることだ、とジェームズは述べた。『心理学原理』第4章は、実践的な助言としても広く読まれてきた。"},
]

WORKS = [
    {"title": "The Principles of Psychology", "title_ja": "心理学原理", "year": 1890},
    {"title": "Psychology: Briefer Course", "title_ja": "心理学（簡約版）", "year": 1892},
    {"title": "The Will to Believe and Other Essays in Popular Philosophy", "title_ja": "信じる意志 他", "year": 1897},
    {"title": "Talks to Teachers on Psychology", "title_ja": "教師への講話", "year": 1899},
    {"title": "The Varieties of Religious Experience", "title_ja": "宗教的経験の諸相", "year": 1902},
    {"title": "Pragmatism: A New Name for Some Old Ways of Thinking", "title_ja": "プラグマティズム", "year": 1907},
    {"title": "A Pluralistic Universe", "title_ja": "多元的宇宙", "year": 1909},
    {"title": "The Meaning of Truth", "title_ja": "真理の意味", "year": 1909},
    {"title": "Some Problems of Philosophy", "title_ja": "哲学の諸問題", "year": 1911},
    {"title": "Essays in Radical Empiricism", "title_ja": "根本的経験論に関する試論", "year": 1912},
]

CSS = """
:root { --bg:#f4efe4; --card:#fffdf6; --text:#2b2418; --accent:#5b4636; --border:#c9b99a; color-scheme:light; }
* { box-sizing:border-box; }
body { font-family:"Hiragino Mincho ProN","Yu Mincho",serif; margin:0; padding:16px; line-height:1.9; background:var(--bg); color:var(--text); overflow-x:hidden; }
main { max-width:760px; margin:0 auto; }
h1 { font-size:1.6rem; text-align:center; color:var(--accent); letter-spacing:.05em; }
h2 { font-size:1.15rem; border-bottom:1px solid var(--border); padding-bottom:4px; color:var(--accent); }
.subtitle { text-align:center; opacity:.8; font-size:.95rem; }
.card { background:var(--card); border:1px solid var(--border); border-radius:10px; padding:16px 20px; margin:16px 0; box-shadow:0 1px 4px rgba(60,45,20,.08); }
.en { font-size:1.12rem; font-style:italic; }
.ja { margin-top:8px; }
.src { opacity:.75; font-size:.9rem; margin-top:8px; }
button,.btn { font-size:1rem; padding:8px 16px; border-radius:8px; border:1px solid var(--border); background:var(--card); color:var(--text); cursor:pointer; text-decoration:none; display:inline-block; margin:4px 4px 4px 0; font-family:inherit; }
input[type=text] { font-size:1rem; padding:8px; width:65%; max-width:420px; background:var(--card); color:var(--text); border:1px solid var(--border); border-radius:6px; font-family:inherit; }
nav { text-align:center; margin:12px 0; }
footer { margin-top:32px; font-size:.85rem; opacity:.8; text-align:center; }
.note { opacity:.7; font-size:.9rem; }
"""

SCRIPT = """
function copyQuote(id) {
  var el = document.getElementById(id);
  if (!el) { return; }
  if (navigator.clipboard) { navigator.clipboard.writeText(el.value); }
  alert("Quote copied");
}
"""

BASE = """<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ title }}</title><style>{{ css|safe }}</style></head>
<body><main>
<h1>Jamesquote</h1>
<p class="subtitle">William James (1842-1910) - Quotes, Works and Concepts</p>
<nav><a class="btn" href="/">Today</a><a class="btn" href="/random">Random</a><a class="btn" href="/list">All Quotes</a><a class="btn" href="/concepts">Concepts</a><a class="btn" href="/works">Works</a></nav>
<form action="/search" method="get"><input type="text" name="q" value="{{ q or '' }}" placeholder="Search quotes / sources"><button type="submit">Search</button></form>
{{ body|safe }}
<footer>Jamesquote - Quotes from public-domain works by William James. Japanese translations are original to this project.</footer>
</main><script>{{ script|safe }}</script></body></html>"""


def daily_quote(d=None):
    d = d or date.today()
    return QUOTES[d.toordinal() % len(QUOTES)]


def quote_card(q, idx=0):
    text = q["en"] + "\n" + q["ja"] + "\n- " + q["source"] + " (" + str(q["year"]) + ")"
    detail = (" - " + q["detail"]) if q["detail"] else ""
    return (
        '<div class="card"><div class="en">&ldquo;' + q["en"] + '&rdquo;</div>'
        '<div class="ja">' + q["ja"] + '</div>'
        '<div class="src">- ' + q["source"] + " (" + str(q["year"]) + ")" + detail + "</div>"
        '<textarea id="q' + str(idx) + '" style="display:none">' + text + "</textarea>"
        '<button onclick="copyQuote(\'q' + str(idx) + '\')">Copy</button></div>'
    )


def render(title, body, q=None):
    return render_template_string(BASE, title=title, css=CSS, script=SCRIPT, body=body, q=q)


@app.route("/")
def index():
    q = daily_quote()
    body = "<h2>Todays Quote</h2>" + quote_card(q, 0)
    return render("Jamesquote - Todays Quote", body)


@app.route("/random")
def random_page():
    q = random.choice(QUOTES)
    body = "<h2>Random Quote</h2>" + quote_card(q, 0) + '<p><a class="btn" href="/random">Another</a></p>'
    return render("Jamesquote - Random", body)


@app.route("/list")
def list_page():
    body = "<h2>All Quotes (" + str(len(QUOTES)) + ")</h2>" + "".join(quote_card(q, i) for i, q in enumerate(QUOTES))
    return render("Jamesquote - All Quotes", body)


@app.route("/search")
def search():
    query = (request.args.get("q") or "").strip()
    results = []
    if query:
        low = query.lower()
        results = [q for q in QUOTES if low in q["en"].lower() or low in q["ja"] or low in q["source"].lower()]
    body = "<h2>Search: " + query + " (" + str(len(results)) + ")</h2>"
    body += "".join(quote_card(q, i) for i, q in enumerate(results)) if results else '<p class="note">No results.</p>'
    return render("Jamesquote - Search", body, q=query)


@app.route("/concepts")
def concepts():
    body = "<h2>Key Concepts</h2>" + "".join(
        '<div class="card"><div class="label"><strong>' + c["name"] + "</strong> <span class='note'>" + c["en"] + "</span></div><p>" + c["text"] + "</p></div>" for c in CONCEPTS
    )
    return render("Jamesquote - Concepts", body)


@app.route("/works")
def works():
    items = "".join("<li>" + w["title"] + " - " + w["title_ja"] + " (" + str(w["year"]) + ")</li>" for w in WORKS)
    return render("Jamesquote - Works", "<h2>Major Works</h2><div class='card'><ul>" + items + "</ul></div>")


@app.route("/api/quotes")
def api_quotes():
    return jsonify(QUOTES)


@app.route("/api/daily")
def api_daily():
    return jsonify(daily_quote())


@app.route("/api/random")
def api_random():
    return jsonify(random.choice(QUOTES))


@app.route("/healthz")
def healthz():
    return jsonify({"status": "ok", "quotes": len(QUOTES)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
