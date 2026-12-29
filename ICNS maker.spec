# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['src/main.py'],
    pathex=[],
    binaries=[],
    datas=[('src/assets/img/empty_icon.png', 'assets/img')],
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
    [],
    exclude_binaries=True,
    name='ICNS maker',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['src/assets/icons/design_missing_icon.icns'],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='ICNS maker',
)

app = BUNDLE(
    coll,
    name='ICNS Maker.app',
    icon='src/assets/icons/design_missing_icon.icns',
    bundle_identifier='com.dolphinboy.icnsmaker',
    info_plist={
        'CFBundleName': 'ICNS Maker',
        'CFBundleDisplayName': 'ICNS Maker',
        'CFBundleIdentifier': 'com.dolphinboy.icnsmaker',
        'CFBundleVersion': '10',
        'CFBundleShortVersionString': '1.0',
        'CFBundleDevelopmentRegion': 'en_US',
        'CFBundlePackageType': 'APPL',
        'CFBundleIconFile': 'design_missing_icon.icns',
        'NSHumanReadableCopyright': '© 2024 Pablo Gil Fernández',
        'LSApplicationCategoryType': 'public.app-category.utilities',
        'CFBundleInfoDictionaryVersion': '6.0',
        'CFBundleGetInfoString': 'ICNS Maker',
    },
)
