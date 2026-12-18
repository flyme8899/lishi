# -*- coding: utf-8 -*-
"""构建七下单课时课件：python3 build_q7.py [q1 q2 ...]（缺省全部）。"""
import os, sys, importlib
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import core, gen
mods = sys.argv[1:] or ['q1', 'q2', 'q3', 'q4', 'q5', 'q6']
for m in mods:
    M = importlib.import_module(m)
    for d in M.D:
        out = core.build(gen.build_spec(d))
        print('%s  %d KB' % (os.path.basename(out), os.path.getsize(out) // 1024))
