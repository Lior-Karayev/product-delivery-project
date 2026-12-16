"""Build the four presenter guides and the companion (index.html).

The English script must match ../SPEAKER_NOTES.md word for word, and the scores must match
../../RISK_REGISTER.md. The build stops if they do not. Needs Python 3 and Pillow.
"""
import base64
import html
import io
import json
import re
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
DECK = HERE.parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE / "src"), str(DECK / "src")]
import p1, p2, p3, p4  # noqa: E402
from register import load  # noqa: E402

PEOPLE = [m.P for m in (p1, p2, p3, p4)]
RISKS = {r["id"]: r for r in load()}
SHOT = {"1.0": "01-opening", "2.0": "02a-R-03-problem", "2.1": "02b-R-03-source-check", "2.2": "02c-R-03-response",
        "3.0": "03a-R-05-problem", "3.1": "03b-R-05-consequence", "3.2": "03c-R-05-response",
        "4.0": "04a-R-07-regular-week", "4.1": "04b-R-07-exam-weeks", "4.2": "04c-R-07-response",
        "5.0": "05a-risk-table", "5.1": "05b-matrix-initial", "5.2": "05c-matrix-residual"}
SCREEN_EN = {"2.1": "the source page opens", "2.2": "the answer is corrected", "3.1": "the student says “I’m fine, thanks”",
             "3.2": "the privacy line appears", "4.1": "the marker moves to the exam weeks", "4.2": "the response changes the chart",
             "5.1": "the matrix appears", "5.2": "the risks move"}
SEV = {"Low": "נמוך", "Medium": "בינוני", "High": "גבוה", "Critical": "קריטי"}
HEB = re.compile(r"[\u0590-\u05FF]")
words = lambda t: len(t.split())

# ---------- flow: which click follows each spoken segment ----------
FLOW = [(p, part, s) for p in PEOPLE for part in p["parts"] for s in p["segs"] if int(s["state"][0]) == part["slide"]]
FLOW.sort(key=lambda x: x[1]["slide"])
for k, (p, part, s) in enumerate(FLOW):
    after = FLOW[k + 1] if k + 1 < len(FLOW) else None
    title = {x["state"]: x["title"] for q in PEOPLE for x in q["screens"]}
    if after is None:
        s["kind"], s["cue"], s["cue_en"] = "stop", "עוצרים כאן. לא לוחצים. המסך נשאר בזמן השאלות.", "Stop here. Do not press anything."
    elif after[1]["slide"] != part["slide"]:
        n = after[1]["slide"]
        s["kind"], s["cue"], s["cue_en"] = "hand", f"לוחצים פעם אחת על החץ ימינה →. נפתחת שקופית {n}, ומציג {after[0]['n']} מתחיל לדבר.", f"Press → once. Slide {n} opens and Presenter {after[0]['n']} starts."
    elif after[2]["state"] != s["state"]:
        st = after[2]["state"]
        s["kind"], s["cue"], s["cue_en"] = "click", f"לוחצים פעם אחת על החץ ימינה →, ורק אז ממשיכים לדבר. על המסך: {title[st]}.", f"Press → once: {SCREEN_EN[st]}."
    else:
        s["kind"], s["cue"], s["cue_en"] = "stay", "לא לוחצים. ממשיכים לדבר על אותו מסך.", ""


def segs(p, part):
    return [s for q, r, s in FLOW if q is p and r is part]


def screens(p, part):
    return [x for x in p["screens"] if int(x["state"][0]) == part["slide"]]


def place(state):
    total = sum(1 for s in SHOT if s[0] == state[0])
    return f"שקופית {state[0]}" + (f", מצב {int(state[2]) + 1} מתוך {total}" if total > 1 else "")


# ---------- checks ----------
def check():
    notes = (DECK / "SPEAKER_NOTES.md").read_text(encoding="utf-8").split("## If you are asked")[0]
    for chunk in re.split(r"^## Slide ", notes, flags=re.M)[1:]:
        slide = int(chunk[0])
        # every ▶ in the notes starts a new screen state
        spoken = [" ".join(" ".join(re.findall(r"^> ?(.*)$", c, flags=re.M)).split()) for c in re.split(r"^\*\*▶.*$", chunk, flags=re.M)]
        spoken = [c for c in spoken if c]
        mine = {}
        for _, part, s in FLOW:
            if part["slide"] == slide:
                mine[s["state"]] = (mine.get(s["state"], "") + " " + s["en"]).strip()
        assert list(mine.values()) == spoken, (slide, list(mine.values()), spoken)
        assert list(mine) == [s for s in SHOT if s[0] == str(slide)], mine
    for p in PEOPLE[1:]:
        r, text = RISKS[p["risk"]], json.dumps(p["understand"], ensure_ascii=False)
        assert f"{r['p']} × {r['i']} = {r['score']}" in text and f"{r['rp']} × {r['ri']} = {r['rscore']}" in text, p["risk"]
        assert r["owner"] in text
    assert sorted(p1.RISKS15) == sorted(RISKS)

    def walk(x):                                   # Hebrew text must start with a Hebrew letter, so it is laid out RTL everywhere
        if isinstance(x, str):
            if HEB.search(x):
                first = re.search(r"[A-Za-z\u0590-\u05FF]", re.sub(r"\{\{.*?\}\}", "", x))
                assert HEB.match(first[0]) or x.startswith("Study Planner הוא"), x[:60]
        elif isinstance(x, dict):
            [walk(v) for v in x.values()]
        elif isinstance(x, (list, tuple)):
            [walk(v) for v in x]
    walk(PEOPLE), walk(p1.RISKS15), walk(p1.APPENDIX)


# ---------- inline text: **bold**, {{left-to-right}}, and automatic isolation of Latin and maths ----------
RUN = re.compile(r"\{\{(.+?)\}\}|([A-Za-z0-9](?:[A-Za-z0-9 ()×=–\-/.:'’]*[A-Za-z0-9)])?)")


def inline(text, md):
    def sub(m):
        if m[1]:
            return f'<span dir="ltr">{m[1]}</span>'
        run, tail = m[2], ""
        while run.endswith(")") and run.count(")") > run.count("("):
            run, tail = run[:-1].rstrip(), ")" + tail
        if md and re.fullmatch(r"[A-Za-z]+|\d+|R-\d\d|PD-\d\d", run):
            return run + tail
        return f'<span dir="ltr">{run}</span>{tail}'
    if not HEB.search(text):
        return text if md else html.escape(text, quote=False)
    text = RUN.sub(sub, text if md else html.escape(text, quote=False))
    return text if md else re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)


# ---------- Markdown ----------
def guide(p):
    out, t = [], lambda x: inline(x, True)
    add = lambda *x: out.extend([*x, ""])
    ltr = lambda *x: add("</div>", "", *x, "", '<div dir="rtl">')
    multi = len(p["parts"]) > 1

    def blocks(bs):
        for b in bs:
            add(t(b)) if isinstance(b, str) else add(*[f"- {t(i)}" for i in b])
    add('<div dir="rtl">'), add(f"# {p['title']}")
    add(f"**הנושא:** {t(p['topic'])}")
    add(*[f"- **{'חלק: ' + x['label'] + ', ' if multi else ''}שקופית {x['slide']}:** כ-{x['secs']} שניות, {sum(words(s['en']) for s in segs(p, x))} מילים, בזמן {t(x['time'])} של ההצגה" for x in p["parts"]])
    add("> המדריך הזה מספיק כדי להתכונן לחלק שלכם. אפשר גם לתרגל בטלפון עם הקובץ `index.html` שבתיקייה הזאת.")
    add("## א. מה התפקיד שלי בהצגה?"), blocks(p["role"]), add(f"**המסר המרכזי:** {t(p['message'])}")
    add("**מי לוחץ?** המציג שמסיים הוא זה שלוחץ ומעביר לשקופית הבאה. בתוך השקופית שלכם, קודם לוחצים ורק אחר כך מדברים.")
    add("## ב. הסבר פשוט על הנושא")
    for part in p["parts"]:
        if multi:
            add(f"### חלק {'ראשון' if part is p['parts'][0] else 'שני'}: {part['label']} (שקופית {part['slide']})")
        for h, bs in p["understand"][part["key"]]:
            add(f"{'####' if multi else '###'} {t(h)}"), blocks(bs)
    if p["n"] == 1:
        a = p1.APPENDIX
        add("### הכנה לשאלות: כל 15 הסיכונים בקצרה"), add("זו קריאת רשות. לא אומרים את זה בהצגה, וזה לא נכנס לזמן שלכם.")
        add("| סיכון | מה עלול לקרות? | מה עושים? | לפני | אחרי |", "|---|---|---|---|---|",
            *[f"| **{k}** {t(n)} | {t(w)} | {t(d)} | {RISKS[k]['score']} {SEV[RISKS[k]['severity']]} | {RISKS[k]['rscore']} {SEV[RISKS[k]['rseverity']]} |" for k, (n, w, d) in p1.RISKS15.items()])
        add("### איך פותחים וסוגרים את הנספח?"), add(t(a["intro"])), add(*[f"{n}. {t(s)}" for n, s in enumerate(a["steps"], 1)])
    add("## ג. מה רואים על המסך?")
    for part in p["parts"]:
        if multi:
            add(f"### {part['label']}")
        for s in screens(p, part):
            add(f"{'####' if multi else '###'} {place(s['state'])}: {t(s['title'])}")
            add(f"![{s['title']}](../screenshots/{SHOT[s['state']]}.png)")
            add(*[f"- **{a}** {t(s[k])}" for a, k in (("מה רואים:", "sees"), ("מה זה מראה:", "shows"), ("לאן להפנות את הקהל:", "look"), ("מתי ממשיכים:", "next"))])
    add("## ד. הסקריפט באנגלית עם הסבר בעברית")
    for part in p["parts"]:
        if multi:
            add(f"### {part['label']} (שקופית {part['slide']})")
        ss = segs(p, part)
        for n, s in enumerate(ss, 1):
            add(f"{'####' if multi else '###'} קטע {n} מתוך {len(ss)} · {place(s['state'])}")
            add("**🎤 מה אומרים באנגלית**"), ltr(f"> {s['en']}")
            add("**🇮🇱 מה זה אומר בעברית**"), add(t(s["he"]))
            add("**💡 מה בעצם מסבירים כאן?**"), add(t(s["why"]) + (f" **טיפ:** {t(s['tip'])}" if s.get("tip") else ""))
            add("**▶ פעולה במצגת**"), add(t(s["cue"]))
    add("## ה. הסקריפט המלא באנגלית"), add("לקריאה רגע לפני שעולים. השורות המודגשות בסוגריים הן פעולות, ולא אומרים אותן בקול.")
    body = []
    for part in p["parts"]:
        if multi:
            body += [f"**{'OPENING' if part['key'] == 'open' else 'CLOSING'} · Slide {part['slide']}**", ""]
        for s in segs(p, part):
            body += [f"> {s['en']}", ""] + ([f"**[ {s['cue_en']} ]**", ""] if s["cue_en"] else [])
    ltr(*body[:-1])
    add("## ו. מילים וביטויים שכדאי להכיר")
    add("| באנגלית | בעברית | איך אומרים (בערך) | אפשר לחשוב על זה כמו |", "|---|---|---|---|", *[f'| <span dir="ltr">{e}</span> | {h} | {t(pr)} | <span dir="ltr">{x or "–"}</span> |' for e, h, pr, x in p["glossary"]])
    add("## ז. שאלות שהמרצה עשוי לשאול")
    for n, (q, qh, a, ah) in enumerate(p["qa"], 1):
        add(f"### שאלה {n}"), ltr(f"**{q}**"), add(f"**המשמעות:** {t(qh)}"), add("**תשובה קצרה באנגלית:**"), ltr(f"> {a}"), add(f"**הסבר:** {t(ah)}")
    add("**לא יודעים את התשובה?** זה בסדר. אפשר לומר:"), ltr("> Good question. We haven't tested that yet, and I don't want to guess.")
    add("## ח. דף חזרה מהירה")
    for h, items in p["cheat"]:
        add(f"**{h}**"), add(*[f"- {t(i)}" for i in items])
    for part in p["parts"]:
        s = segs(p, part)[-1]
        add(f"**{'משפט הסיום' if s['kind'] == 'stop' else 'משפט ההעברה'}{' של ה' + part['label'] if multi else ''}**"), ltr(f"> {re.split(r'(?<=[.?]) (?=[A-Z])', s['en'])[-1]}")
    out.append("</div>")
    return re.sub(r'<div dir="rtl">\s*</div>\s*', "", re.sub(r"\n{3,}", "\n\n", "\n".join(out))).strip() + "\n"


# ---------- companion ----------
def page():
    e, t = lambda x: html.escape(x, quote=True), lambda x: inline(x, False)
    blocks = lambda bs: "".join(f"<p>{t(b)}</p>" if isinstance(b, str) else "<ul>" + "".join(f"<li>{t(i)}</li>" for i in b) + "</ul>" for b in bs)
    en = lambda x, c="en": f'<p class="{c}" lang="en" dir="ltr">{e(x)}</p>'
    shot = lambda st, alt: f'<button class="shot s{st.replace(".", "")}" data-shot="s{st.replace(".", "")}" aria-label="הגדלת המסך: {e(alt)}"></button>'
    cue = lambda s: f'<p class="cue {s["kind"]}"><b>{"" if s["kind"] in ("stay", "stop") else "לחיצה"}</b><span>{t(s["cue"])}</span></p>'
    fold = lambda h, body, o=False: f'<details{" open" if o else ""}><summary>{t(h)}</summary><div>{body}</div></details>'

    def matrix(r):
        sev = lambda n: "l" if n <= 4 else "m" if n <= 9 else "h" if n <= 16 else "c"
        cells = "".join(f'<i class="{sev(a * b)}">{"<b class=was>" + str(r["score"]) + "</b>" if (a, b) == (r["p"], r["i"]) else "<b class=now>" + str(r["rscore"]) + "</b>" if (a, b) == (r["rp"], r["ri"]) else ""}</i>' for a in range(5, 0, -1) for b in range(1, 6))
        return (f'<figure class="mx"><div class="grid" dir="ltr" role="img" aria-label="הסיכון יורד מציון {r["score"]} לציון {r["rscore"]}">{cells}</div><figcaption><p><b class="was">{r["score"]}</b> לפני הפתרון<br>סבירות {r["p"]}, השפעה {r["i"]}</p>'
                f'<p><b class="now">{r["rscore"]}</b> אחרי הפתרון<br>סבירות {r["rp"]}, השפעה {r["ri"]}</p><small>למעלה: סביר יותר. ימינה: מזיק יותר.</small></figcaption></figure>')

    def part_div(part, body):
        return f'<div class="part" data-part="{part["key"]}">{body}</div>'

    def presenter(p):
        multi = len(p["parts"]) > 1
        head = lambda x: f'<h3 class="parthead">{x["label"]}</h3>' if multi else ""
        und = f'<div class="role">{blocks(p["role"])}<p class="msg">{t(p["message"])}</p></div>'
        for x in p["parts"]:
            b = head(x) + (matrix(RISKS[p["risk"]]) if p.get("risk") else "")
            b += "".join(fold(h, blocks(bs), k == 0) for k, (h, bs) in enumerate(p["understand"][x["key"]]))
            if x["key"] == "close":
                b += fold("רשות: כל 15 הסיכונים בקצרה", "<p>לא אומרים את זה בהצגה. זו הכנה לשאלות.</p>" + "".join(
                    f'<div class="r15"><h4><span dir="ltr">{k}</span> {t(n)}</h4><p>{t(w)} <strong>מה עושים:</strong> {t(d)}</p><p class="sc"><i class="{RISKS[k]["severity"]}"></i>לפני: {RISKS[k]["score"]} {SEV[RISKS[k]["severity"]]}<i class="{RISKS[k]["rseverity"]}"></i>אחרי: {RISKS[k]["rscore"]} {SEV[RISKS[k]["rseverity"]]}</p></div>' for k, (n, w, d) in p1.RISKS15.items()))
                b += fold("איך פותחים וסוגרים את הנספח?", f"<p>{t(p1.APPENDIX['intro'])}</p><ol>" + "".join(f"<li>{t(s)}</li>" for s in p1.APPENDIX["steps"]) + "</ol>")
            b += '<h3>מה רואים על המסך?</h3>' + "".join(
                f'<article class="screen">{shot(s["state"], s["title"])}<h4>{place(s["state"])}: {t(s["title"])}</h4><dl>' + "".join(f"<dt>{a}</dt><dd>{t(s[k])}</dd>" for a, k in (("מה רואים", "sees"), ("מה זה מראה", "shows"), ("לאן להפנות את הקהל", "look"), ("מתי ממשיכים", "next"))) + "</dl></article>" for s in screens(p, x))
            und += part_div(x, b)
        learn = '<div class="tools js"><button data-act="he" aria-pressed="false">הצגת כל התרגומים</button><button data-act="full" aria-pressed="false">סקריפט נקי</button></div>'
        prac = ""
        for x in p["parts"]:
            ss = segs(p, x)
            b = head(x) + "".join(
                f'<article class="seg"><header>{shot(s["state"], s["state"])}<p>קטע {n} מתוך {len(ss)}<br><span>{place(s["state"])}</span></p></header>{en(s["en"], "en script")}'
                f'<div class="folds">{fold("תרגום לעברית", f"<p>{t(s["he"])}</p>")}{fold("מה בעצם מסבירים כאן?", f"<p>{t(s["why"])}</p>" + (f"<p class=tip>{t(s["tip"])}</p>" if s.get("tip") else ""))}</div>{cue(s)}</article>' for n, s in enumerate(ss, 1))
            clean = "".join(en(s["en"], "en script") + (f'<p class="act" dir="ltr" lang="en">{e(s["cue_en"])}</p>' if s["cue_en"] else "") for s in ss)
            learn += part_div(x, f'<div class="cards">{b}</div><div class="clean">{head(x)}{clean}</div>')
            tot, acc, cards = sum(words(s["en"]) for s in ss), 0, ""
            for n, s in enumerate(ss, 1):
                a = acc / tot * x["secs"]; acc += words(s["en"]); z = acc / tot * x["secs"]
                cards += f'<article class="pseg" data-from="{a:.1f}" data-to="{z:.1f}"><p class="where">{place(s["state"])} · קטע {n} מתוך {len(ss)}</p>{en(s["en"], "en script")}<p class="he">{t(s["he"])}</p>{cue(s)}<div class="pshot">{shot(s["state"], s["state"])}</div></article>'
            prac += part_div(x, f'<div class="prac" data-secs="{x["secs"]}"><div class="clock"><output dir="ltr">0:00</output><p><b>יעד: <span dir="ltr">0:{x["secs"]}</span></b><span class="pace" aria-live="polite">לחצו על התחלה</span></p><button data-act="run" class="main">התחלה</button><button data-act="reset">איפוס</button><div class="bar"><i></i><u></u></div></div>'
                             f'{cards}<div class="done" role="status"></div><div class="ptools"><button data-act="peek" aria-pressed="false">תרגום</button><button data-act="pic" aria-pressed="false">מסך</button><button data-act="focus" aria-pressed="false">מסך מלא</button></div><div class="step"><button data-act="prev">הקודם</button><button data-act="next" class="main">הבא</button></div></div>')
        learn += "<h3>מילים וביטויים שכדאי להכיר</h3><ul class=gl>" + "".join(f'<li><b dir="ltr" lang="en">{e(a)}</b><span class="pr">{t(c)}</span><span>{t(b)}</span>' + (f'<em dir="ltr" lang="en">= {e(d)}</em>' if d else "") + "</li>" for a, b, c, d in p["glossary"]) + "</ul>"
        qa = f'<p class="lead">נסו לענות באנגלית בקול, ורק אז לפתוח את התשובה.</p><div class="deck">' + "".join(
            f'<article class="card"><p class="where">שאלה {n} מתוך {len(p["qa"])}</p>{en(q, "en qq")}<p class="qh">{t(qh)}</p><button class="main js" data-act="flip" aria-expanded="false">הצגת התשובה</button><div class="ans">{en(a, "en script")}<p>{t(ah)}</p></div></article>' for n, (q, qh, a, ah) in enumerate(p["qa"], 1))
        qa += f'</div><div class="step js"><button data-act="qprev">הקודמת</button><button data-act="qnext" class="main">השאלה הבאה</button></div><div class="dunno"><p>לא יודעים את התשובה? זה בסדר. אפשר לומר:</p>{en("Good question. We haven’t tested that yet, and I don’t want to guess.")}</div>'
        rev = f'<p class="msg">{t(p["message"])}</p>' + "".join(f"<h3>{t(h)}</h3>{blocks([items])}" for h, items in p["cheat"][1:])
        for x in p["parts"]:
            s = segs(p, x)[-1]
            rev += f'<h3>{"משפט הסיום" if s["kind"] == "stop" else "משפט ההעברה"}{" של ה" + x["label"] if multi else ""}</h3>{en(re.split(r"(?<=[.?]) (?=[A-Z])", s["en"])[-1], "en last")}'
        sw = '<div class="switch js" role="group" aria-label="חלק בהצגה">' + "".join(f'<button data-go="{x["key"]}">{x["label"]}<small>שקופית {x["slide"]}</small></button>' for x in p["parts"]) + "</div>" if multi else ""
        modes = [("understand", "הבנת הנושא", und), ("learn", "לימוד הסקריפט", learn), ("practice", "מצב תרגול", prac), ("qa", "שאלות ותשובות", qa), ("review", "חזרה מהירה", rev)]
        name, sub = p["title"].split(" — ")
        return (f'<section class="presenter" id="p{p["n"]}"><header class="top"><button class="js back" data-act="home" aria-label="חזרה לכל המציגים"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button><h1>{name}<small>{sub}</small></h1>'
                f'<button class="js" data-act="smaller" aria-label="הקטנת הטקסט באנגלית">א−</button><button class="js" data-act="bigger" aria-label="הגדלת הטקסט באנגלית">א+</button><button class="js" data-act="theme" aria-label="מצב בהיר או כהה"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/></svg></button></header>{sw}'
                + "".join(f'<div class="mode" data-mode="{k}"><h2>{h}</h2>{b}</div>' for k, h, b in modes)
                + '<nav class="js" aria-label="מצבי לימוד">' + "".join(f'<button data-mode="{k}">{h.replace(" ", "<br>", 1)}</button>' for k, h, _ in modes) + "</nav></section>")

    order = [(x["slide"], p["n"], x["secs"]) for p, x, _ in FLOW]
    line = "".join(f'<i class="t{n}" style="flex:{s}"><b>{n}</b></i>' for _, n, s in dict.fromkeys(order))
    home = "".join(
        f'<a class="pick" href="#{p["n"]}"><span class="thumb s{p["segs"][0]["state"].replace(".", "")}"></span><span class="txt"><b>{p["title"]}</b><span>{t(p["topic"])}</span>'
        f'<small>{"שקופיות 1 ו-5" if len(p["parts"]) > 1 else "שקופית " + str(p["parts"][0]["slide"])} · כ-{sum(x["secs"] for x in p["parts"])} שניות</small></span></a>' for p in PEOPLE)

    def data(raw, mime):
        return f"data:{mime};base64," + base64.b64encode(raw).decode()

    def webp(im, w, q=80):
        im = im.convert("RGB").resize((w, round(w * im.height / im.width)), Image.LANCZOS); b = io.BytesIO(); im.save(b, "webp", quality=q, method=6)
        return data(b.getvalue(), "image/webp")
    art = Image.open(DECK / "src/opening.webp")
    css = (HERE / "src/styles.css").read_text(encoding="utf-8")
    font = lambda path: data(path.read_bytes(), "font/woff2")
    for k, v in {"F_TEXT": font(DECK / "src/fonts/figtree.woff2"), "F_DISPLAY": font(DECK / "src/fonts/bricolage.woff2"), "F_HEB": font(HERE / "src/rubik-hebrew.woff2"),
                 "ART": webp(art.crop((660, 20, 1672, 941)), 900)}.items():
        assert css.count("{{" + k + "}}") == 1, k
        css = css.replace("{{" + k + "}}", v)
    css += "\n" + "\n".join(f'.s{k.replace(".", "")}{{background-image:url({webp(Image.open(DECK / "screenshots" / (v + ".png")), 1400)})}}' for k, v in SHOT.items())
    out = (HERE / "src/template.html").read_text(encoding="utf-8")
    for k, v in {"/*CSS*/": css, "<!--LINE-->": line, "<!--HOME-->": home, "<!--PRESENTERS-->": "\n".join(map(presenter, PEOPLE)), "/*JS*/": (HERE / "src/app.js").read_text(encoding="utf-8")}.items():
        assert out.count(k) == 1, k
        out = out.replace(k, v)
    return out


if __name__ == "__main__":
    check()
    for p in PEOPLE:
        (HERE / f"PRESENTER_{p['n']}.md").write_text(guide(p), encoding="utf-8")
        n = sum(words(s["en"]) for s in p["segs"])
        print(f"Presenter {p['n']}: {n} words, target {sum(x['secs'] for x in p['parts'])} s")
    (HERE / "index.html").write_text(page(), encoding="utf-8")
    print(f"index.html: {(HERE / 'index.html').stat().st_size // 1024} KB. Script matches SPEAKER_NOTES.md; scores match RISK_REGISTER.md.")
