# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['C:\\Users\\gusta\\Desktop\\Mir4-script-project-main\\main.py'],
    pathex=[],
    binaries=[],
    datas=[('C:\\Users\\gusta\\Desktop\\Mir4-script-project-main\\assets\\background.gif', '.'), ('C:\\Users\\gusta\\Desktop\\Mir4-script-project-main\\assets\\IconGroup1.ico', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='main',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    uac_admin=True,
)
