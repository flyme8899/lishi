# -*- coding: utf-8 -*-
"""单课时课件通用装配。"""
import base64
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from common import (ROOT, build, lesson_cover, page_activity, page_quiz, page_section,
                    page_viewer, photo_panel)

PROJ = os.path.dirname(ROOT)
OUTROOT = os.path.join(PROJ, '单课时课件 七年级下册')


def b64(name, base=None):
    with open(os.path.join(base or os.path.join(ROOT, 'assets', 'covers'), name), 'rb') as f:
        return base64.b64encode(f.read()).decode()


def sec(kick, title, lead, cards, fig, caption, kps, tip=None, task=None):
    return page_section(kick, title, lead, cards, fig, caption, kps, fig_title='结构与图解', tip=tip, task=task)


def photo(kick, title, lead, cards, img, caption, kps, tip=None, task=None):
    return page_section(kick, title, lead, cards, photo_panel(img, caption), caption, kps,
                        fig_title='真实情境', tip=tip, task=task)


def act(kick, title, lead, steps, cards, kps, tip=None, task=None):
    return page_activity(kick, title, lead, steps, cards, kps, tip=tip, task=task)


def viewer(kick, title, lead, cards, model, legend, caption, kps, tip=None, task=None):
    return page_viewer(kick, title, lead, cards, model, legend, caption, kps, tip=tip, task=task)


def quiz(title, lead, qs, summary, mind):
    return page_quiz(title, lead, qs, summary=summary, fig=mind)


def adopt(page, kick='核心新知'):
    """把章课件的补充页移植进课时：保留版式，只换左上角的小标签。"""
    return re.sub(r'(<div class="kick"><i></i>)(.*?)(</div>)',
                  lambda m: m.group(1) + kick + m.group(3), page, count=1)


def build_lesson(code, chapter, title, sub, objectives, photo_name, tag, pages, models=None, extra=None):
    cover = lesson_cover(code, chapter, title, sub, objectives, b64(photo_name), tag)
    if extra:
        pages = pages[:-1] + [adopt(p, '核心新知') for p in extra] + pages[-1:]
    d = os.path.join(OUTROOT, f'{code} {title}')
    build(f'{code} {title}', d, f'{code} {title}.html', [cover] + pages,
          models or {})
    return d
