# -*- coding: utf-8 -*-
"""hotspot-bills 的构建配置（引擎见 _series/tools/bookkit/book.py）。"""

ROOT_NAME = 'hotspot-bills'

FRONT = [
    ('总纲\u3000现实中不存在无限', 'front_finitude.html', 'finitude'),
    ('前言\u3000为什么热搜需要一张账单', 'front_intro.html', 'intro'),
    ('怎么用这本书', 'front_howto.html', 'howto'),
]

BACK = [
    ('后记\u3000写在下一次热搜之前', 'back_afterword.html', 'apxa'),
    ('数据、许可与如何引用', 'back_data.html', 'apxd'),
    ('本系列（九本书）', 'back_series.html', 'apxs'),
    ('附录 A\u3000可证伪登记簿', 'appendix_a.html', 'apxA'),
    ('附录 B\u3000术语与常见误读', 'appendix_b.html', 'apxB'),
    ('附录 C\u3000卡片索引、口径与缺口', 'appendix_c.html', 'apxC'),
    ('附录 D\u3000三十道自测题', 'appendix_d.html', 'apxD'),
]

# 特性开关：默认全关；打开即改变版式，改前先量页数
MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = False
PART_ART = False
EXTRA_TERMS = False

# 引擎读取的键名（小写）
merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
