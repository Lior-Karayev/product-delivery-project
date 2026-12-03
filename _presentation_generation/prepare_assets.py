#!/usr/bin/env python3
"""Slide assets for the Dependency Map (baseline v3).

The map and its slide versions are now drawn from the generated schedule by
../_planning_generation/make_dependency_map.py, which writes
  assets/depmap_full.png      compact slide view of the network
  assets/depmap_zoom_mvp.png  MVP-gate example (feature QA -> integration -> acceptance -> approval -> M4 -> buffer)
This wrapper is kept so build_all.sh and older instructions still work.
The Gantt Chart is intentionally NOT used in the 6-minute presentation.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(os.path.dirname(HERE), "_planning_generation", "make_dependency_map.py")],
               check=True)
