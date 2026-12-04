from pathlib import Path
import argparse, json, hashlib
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

def main(data_dir=None):
    root = Path(__file__).resolve().parent
    frames = []
    hashes = {}
    for kind in ['red', 'white']:
        name = 'winequality-' + kind + '.csv'
        source = Path(data_dir)/name if data_dir else 'https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/' + name
        df = pd.read_csv(source, sep=';')
        if data_dir: hashes[name] = hashlib.sha256(Path(source).read_bytes()).hexdigest()
        df['wine_type'] = kind
        frames.append(df)
    wines = pd.concat(frames, ignore_index=True)
    clean = wines[wines['volatile acidity'] < 1.2].copy()
    corr = clean.select_dtypes(include=np.number).corr()
    result = {'original_rows':len(wines), 'filtered_rows':len(clean),
        'filter':'volatile acidity < 1.2', 'missing_cells':int(wines.isna().sum().sum()),
        'quality_correlations':corr['quality'].to_dict(),
        'sulfur_correlation':float(corr.loc['free sulfur dioxide','total sulfur dioxide']),
        'by_type':clean.groupby('wine_type').agg(n=('quality','size'),mean_quality=('quality','mean'),mean_volatile_acidity=('volatile acidity','mean')).to_dict(),
        'input_sha256':hashes}
    (root/'results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    sns.set_theme(style='whitegrid',font_scale=1.1)
    fig, axes = plt.subplots(1,2,figsize=(13,5),sharex=True,sharey=True)
    for ax,kind in zip(axes,['red','white']):
        d=clean[clean.wine_type==kind]
        dots=ax.scatter(d['alcohol'],d['volatile acidity'],c=d['quality'],cmap='viridis',vmin=3,vmax=9,s=14,alpha=.55)
        ax.set(title=kind.title()+' wine',xlabel='Alcohol (% by volume)',ylabel='Volatile acidity (g/dm³)')
    fig.colorbar(dots,ax=axes,label='Sensory quality score (0–10)')
    fig.suptitle('Wine quality, alcohol and volatile acidity | filtered sample, n='+str(len(clean)))
    fig.savefig(root/'wine_scatter.png',dpi=180,bbox_inches='tight');plt.close(fig)
    fig,ax=plt.subplots(figsize=(12,10))
    sns.heatmap(corr,mask=np.triu(np.ones_like(corr,dtype=bool)),annot=True,fmt='.2f',cmap='RdBu_r',vmin=-1,vmax=1,center=0,square=True,ax=ax)
    ax.set_title('Pearson correlations | pooled red and white wines, n='+str(len(clean)))
    fig.tight_layout();fig.savefig(root/'wine_correlations.png',dpi=180,bbox_inches='tight');plt.close(fig)
    print(json.dumps(result,indent=2))
    return result

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--data-dir',help='Directory containing the two UCI semicolon-separated CSV files; otherwise download directly')
    args=parser.parse_args()
    main(args.data_dir)
