# Planning generation (baseline v4)

Generates everything in [`planning_baseline_v4/`](../../planning_baseline_v4/README.md). Independent of the v3 generators.

```bash
bash build_all.sh            # under a minute; the plan is recomputed only if the data changed
bash build_all.sh --force    # always recompute
python3 validate.py -v       # list every check
```

Needs `python3` (openpyxl, numpy, Pillow, python-docx), `google-chrome` and LibreOffice (`soffice`).

| File | Role |
|---|---|
| `scope.py` | **Source data:** requirements, KPIs, acceptance tests |
| `wbs.py` | **Source data:** work packages, tasks, effort, skills, dependencies, gates, external waits, milestones |
| `context.py` | **Source data:** constraints, resources, assumptions, decisions, risks, PM scope list |
| `engine.py` | Critical path, levelling by member and skill, float, simulation |
| `plan.py` | Runs the engine and the scenarios; writes `planning_summary.json` |
| `sheets.py`, `docs.py`, `maps.py`, `charts.py` | Write workbooks, documents, dependency maps, Gantt chart and roadmap |
| `recalc.sh` | Stores calculated values in the backlog workbooks |
| `common.py`, `draw.py` | Shared helpers |
| `validate.py` | Reads the finished files back and checks them; writes the validation report |

## Changing the plan

1. Edit `scope.py`, `wbs.py` or `context.py`. No dates are entered by hand.
2. Run `build_all.sh`. Every check must pass.
3. Read `PLANNING_SUMMARY_v4.md` again. Numbers update themselves; explanations are written text in `docs.py` and may need a change.

The schedule search uses a fixed seed, so the same data gives the same plan.
