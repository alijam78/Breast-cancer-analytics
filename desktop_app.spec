
from PyInstaller.utils.hooks import collect_all, collect_submodules

datas = [
    ('cancer_prediction/templates', 'cancer_prediction/templates'),
    ('cancer_prediction/static', 'cancer_prediction/static'),
    ('staticfiles', 'staticfiles'),
    ('machine_learning/breast_cancer_model.pkl', 'machine_learning'),
    ('db.sqlite3', '.'),
]

binaries = []
hiddenimports = []

# Include required packages
for package in [
    'django',
    'webview',
    'waitress',
    'whitenoise',
    'sklearn',
    'scipy',
    'joblib',
]:
    package_datas, package_binaries, package_hiddenimports = collect_all(package)

    datas += package_datas
    binaries += package_binaries
    hiddenimports += package_hiddenimports

# Include Django project and application modules
hiddenimports += collect_submodules('breast_cancer')
hiddenimports += collect_submodules('cancer_prediction')

# Analyse application
a = Analysis(
    ['desktop.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

# Build Python archive
pyz = PYZ(a.pure)

# Create one-file executable
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    icon='BreastCancerAnalytics.ico',
    name='BreastCancerAnalytics',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
)
