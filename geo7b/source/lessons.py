# -*- coding: utf-8 -*-
'''七年级下册单课课件数据：15 个课件，按顺序拆为三个数据模块，便于维护。'''

from lessons_p1 import LESSONS as _P1
from lessons_p2 import LESSONS as _P2
from lessons_p3 import LESSONS as _P3

LESSONS = _P1 + _P2 + _P3
