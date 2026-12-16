"""Read and verify RISK_REGISTER.md. It is the only source of risk values for the presentation."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def severity(score):
    return "Low" if score <= 4 else "Medium" if score <= 9 else "High" if score <= 16 else "Critical"


def _matrix(text):
    cells = {}
    for line in text.splitlines():
        row = re.match(r"\| \*\*(\d) ", line)
        if row:
            for impact, cell in enumerate(line.strip("|").split("|")[1:], 1):
                for rid in re.findall(r"R-\d\d", cell):
                    assert rid not in cells, f"{rid} appears twice in a matrix"
                    cells[rid] = (int(row[1]), impact)
    return cells


def load():
    text = (ROOT / "RISK_REGISTER.md").read_text(encoding="utf-8")
    risks = {}
    for line in text.split("## 3. Risk register")[1].split("## 4. ")[0].splitlines():
        m = re.match(r"\| \[(R-\d\d)\]", line)
        if m:
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            risks[m[1]] = dict(id=m[1], title=c[1], category=c[2], p=int(c[3]), i=int(c[4]),
                               score=int(c[5].strip("*")), severity=c[6].split()[-1], owner=c[7],
                               strategy=c[8], solution=c[9], rscore=int(c[10].split()[0]))
    residual = text.split("## 7. Residual risk")[1].split("### Matrix after mitigation")[0]
    for line in residual.splitlines():
        if re.match(r"\| R-\d\d \|", line):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            r = risks[c[0]]
            assert c[1] == r["title"] and int(c[2]) == r["score"], c[0]
            r.update(rp=int(c[3]), ri=int(c[4]), rseverity=c[6].split()[-1])
            assert int(c[5].strip("*")) == r["rscore"], c[0]
    before = _matrix(text.split("## 4. Probability-impact matrix")[1].split("## 5. ")[0])
    after = _matrix(text.split("### Matrix after mitigation")[1].split("## 8. ")[0])
    assert len(risks) == len(before) == len(after) == 15
    for r in risks.values():
        assert r["p"] * r["i"] == r["score"] and severity(r["score"]) == r["severity"], r["id"]
        assert r["rp"] * r["ri"] == r["rscore"] and severity(r["rscore"]) == r["rseverity"], r["id"]
        assert before[r["id"]] == (r["p"], r["i"]) and after[r["id"]] == (r["rp"], r["ri"]), r["id"]
    heads = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in re.findall(r"^#+ (.+)$", text, re.M)}
    for link in re.findall(r"\]\(#([^)]+)\)", text):
        assert link in heads, f"broken link {link}"
    return [risks[k] for k in sorted(risks)]


if __name__ == "__main__":
    data = load()
    for r in data:
        print(r["id"], f'{r["p"]}x{r["i"]}={r["score"]} {r["severity"]:8}', f'-> {r["rp"]}x{r["ri"]}={r["rscore"]} {r["rseverity"]:8}', r["title"])
    print("15 risks, scores, severities, both matrices and links verified")
