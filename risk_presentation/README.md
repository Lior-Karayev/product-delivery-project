# Study Planner: risk management presentation

A five-slide interactive presentation for about 3:30 minutes, with the full 15-risk register as an appendix.

## Open it

Double-click **`index.html`** (Chrome, Edge or Firefox). It is one file with the fonts and the illustration inside, so it needs no internet and no installation. To present from another computer, copy only that file.

If the browser fails, use `Study_Planner_Risk_Management.pdf`. Each step of each slide is a page.

| Key | Action |
|---|---|
| `→`, `Space`, `Page Down` | Next step or slide |
| `←`, `Page Up` | Back |
| `F` | Fullscreen |
| `1`–`5`, `Home`, `End` | Jump to a slide, the start, or the final screen |
| `A` | Full risk register, and back to where you were |
| `↑`, `↓` on slide 4 | Optional: move the usage marker by hand |

Nothing advances on its own. Animations switch off when the computer is set to reduce motion.

## Files

| File | Purpose |
|---|---|
| `index.html` | The presentation |
| `SPEAKER_NOTES.md` | Script with timings and click cues |
| `Study_Planner_Risk_Management.pdf` | Static backup |
| `screenshots/` | Preview of every slide and step |
| `src/` | Sources: page, styles, script, illustration, fonts (SIL Open Font License) |

## Change it

Risk names, scores, owners and mitigations come from [`../RISK_REGISTER.md`](../RISK_REGISTER.md). Do not edit them in `index.html`. The headlines and stories are in `src/template.html`.

```bash
python3 build.py        # checks the register, then writes index.html
node src/export.cjs     # updates the PDF and screenshots (needs Chrome, pdfunite, and npm install in ../study-planner-app)
```

The build stops if a score, severity or matrix position in the register does not add up.

## What is illustrative

The hash table answer, the class of 30 students, the weekly demand bars and the cost chart are invented examples, not measurements. All risk scores are provisional team estimates. PD-09 (whether students can refuse to share identified difficulties) is shown as an open question.
