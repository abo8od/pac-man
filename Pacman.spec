# -*- mode: python ; coding: utf-8 -*-
# Build the packaged game with: make package
# The result is the folder dist/Pac-Man

import os
import shutil

a = Analysis(
    ['pac-man.py'],
    datas=[('assets', 'assets')],
    excludes=['numpy'],  # optional for pygame, not used here
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    exclude_binaries=True,
    name='Pac-Man',
    console=False,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    name='Pac-Man',
)

# Next to the executable, so the player can read and edit them
for name in ('config.json', 'HOW_TO_PLAY.txt'):
    shutil.copy(name, os.path.join(DISTPATH, 'Pac-Man', name))
