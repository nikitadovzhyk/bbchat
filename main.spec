# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['gui_app/main.py'],
    pathex=[],
    binaries=[],
    datas=[('gui_app/view.py', 'gui_app'), ('gui_app/controller.py', 'gui_app'), ('gui_app/server_proxy.py', 'gui_app'), ('gui_app/server_proxy_factory.py', 'gui_app'), ('shared/models.py', 'shared')],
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
    icon=['gui_app/bb.ico'],
)
