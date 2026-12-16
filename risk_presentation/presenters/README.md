# Presenter materials

Rehearsal materials in Hebrew for the [risk management presentation](../README.md), which is delivered in English.

| Presenter | Slides | Time | Spoken words | Guide |
|---|---|---|---|---|
| 1 | 1 and 5 | 25 + 35 s | 116 | [PRESENTER_1.md](PRESENTER_1.md) |
| 2 | 2 (R-03) | 50 s | 106 | [PRESENTER_2.md](PRESENTER_2.md) |
| 3 | 3 (R-05) | 50 s | 107 | [PRESENTER_3.md](PRESENTER_3.md) |
| 4 | 4 (R-07) | 50 s | 93 | [PRESENTER_4.md](PRESENTER_4.md) |

## Companion for the phone

`index.html` is one file that works offline. Send it to the phone and open it **in a browser** (Chrome on Android). On an iPhone, the file preview in Messages, Mail or Files may not run the buttons and the timer. The text still appears there, and the Markdown guides contain the same content.

## Change it

The Hebrew text is in `src/p1.py` to `src/p4.py`. Then run `python3 build.py` (needs Pillow). It rebuilds the guides and `index.html`, and it stops if the English script differs from `../SPEAKER_NOTES.md` or a presented risk score differs from the register. Do not edit the generated files.
