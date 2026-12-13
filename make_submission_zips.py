"""Builds the three Week 2 zip files (one per submission form).
Run AFTER you have run notebooks 04, 05 and 06:   python make_submission_zips.py
Zips are created in the folder 'submission_zips'.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / 'submission_zips'
OUT.mkdir(exist_ok=True)

COMMON = ['README.md', 'requirements.txt']
PACKS = {
    'week2_data_cleaning': COMMON + ['notebooks/04_data_cleaning.ipynb', 'data/titanic_cleaned.csv', 'outputs/cleaning_log.csv'],
    'week2_eda': COMMON + ['notebooks/05_eda.ipynb', 'data/titanic_cleaned.csv'] + [f'figures/eda_{i}*.png' for i in range(1, 7)],
    'week2_feature_engineering': COMMON + ['notebooks/06_feature_engineering.ipynb', 'data/titanic_cleaned.csv', 'data/titanic_features.csv',
                                           'outputs/feature_impact.csv', 'figures/feature_impact.png', 'figures/feature_importance.png'],
}

for name, patterns in PACKS.items():
    files, missing = [], []
    for pat in patterns:
        found = sorted(ROOT.glob(pat))
        (files if found else missing).extend(found if found else [pat])
    if missing:
        print(f'WARNING {name}: missing {missing}. Did you run all the notebooks?')
    zpath = OUT / f'{name}.zip'
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.relative_to(ROOT))
    size_mb = zpath.stat().st_size / 1_000_000
    print(f'{zpath.name}: {len(files)} files, {size_mb:.2f} MB', '(OK, under 10 MB)' if size_mb < 10 else '(TOO BIG!)')
