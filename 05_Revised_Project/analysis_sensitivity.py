"""Independent candidate: descriptive filter/pooling sensitivity, not peer feedback."""
from pathlib import Path
import argparse
import hashlib
import json
import platform
import pandas as pd


def run(data_dir):
    frames, hashes = [], {}
    required = {'alcohol', 'volatile acidity', 'density', 'quality'}
    for kind in ('red', 'white'):
        file = Path(data_dir) / f'winequality-{kind}.csv'
        frame = pd.read_csv(file, sep=';')
        if not required.issubset(frame.columns):
            raise ValueError(f'{file.name}: missing required columns')
        if frame[list(required)].isna().any().any():
            raise ValueError(f'{file.name}: missing values require an explicit policy')
        if not all(pd.api.types.is_numeric_dtype(frame[c]) for c in required):
            raise ValueError(f'{file.name}: analysis columns must be numeric')
        hashes[file.name] = hashlib.sha256(file.read_bytes()).hexdigest()
        frame['wine_type'] = kind
        frames.append(frame)
    all_wines = pd.concat(frames, ignore_index=True)
    rows = []
    for sample, frame in [('full', all_wines), ('filtered', all_wines[all_wines['volatile acidity'] < 1.2])]:
        for group in ('pooled', 'red', 'white'):
            data = frame if group == 'pooled' else frame[frame['wine_type'] == group]
            row = {'sample': sample, 'group': group, 'n': len(data)}
            for feature in ('alcohol', 'volatile acidity', 'density'):
                row[feature + '_quality_r'] = float(data[feature].corr(data['quality']))
            row['mean_volatile_acidity'] = float(data['volatile acidity'].mean())
            rows.append(row)
    result = pd.DataFrame(rows)
    destination = Path(__file__).resolve().parent
    result.to_csv(destination / 'sensitivity_results.csv', index=False)
    details = {'method': 'Descriptive Pearson correlation; no causal or significance claim',
               'filter': 'volatile acidity < 1.2', 'input_sha256': hashes,
               'environment': {'python': platform.python_version(), 'pandas': pd.__version__},
               'rows': rows}
    (destination / 'sensitivity_results.json').write_text(json.dumps(details, indent=2), encoding='utf-8')
    print(result.to_string(index=False))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-dir', required=True, help='Folder containing the two original UCI winequality CSV files')
    run(parser.parse_args().data_dir)
