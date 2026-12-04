# Wine Quality Analysis Project

Tang Jing · CISC7204 · Exploratory analysis

## Research question
Which physicochemical variables are associated with sensory quality in pooled red and white wines, and how does volatile acidity differ by wine type?

## Dataset and permissions
[UCI Wine Quality](https://archive.ics.uci.edu/dataset/186/wine+quality): Cortez, P., Cerdeira, A., Almeida, F., Matos, T., & Reis, J. (2009). Wine Quality [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C56S3T.
The official dataset page states CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Credit the creators and indicate transformations when sharing adaptations. This dataset license is not a license declaration for all repository code.

Download the red and white CSV files using the Download button on the UCI page, extract the ZIP, and keep winequality-red.csv and winequality-white.csv in a local data folder. Both use semicolon separators. The script can also read the official direct URLs automatically. No dataset is bundled here. SHA-256 hashes of the verified input files are recorded in results.json.

## Methods and tools
Python, pandas, NumPy, Matplotlib, Seaborn and Jupyter. Label wine types, concatenate the tables, retain volatile acidity < 1.2, calculate Pearson correlations and group means, then export two PNGs and results.json. The original exercise excluded extreme values for plotting; the same filter is retained transparently, and also affects the correlations. No deduplication, imputation, predictive modelling or significance testing is performed.

## Actual findings
The original 6,497 observations become 6,493 after retaining volatile acidity < 1.2 (four red-wine rows excluded). There are no missing cells in the downloaded source tables. In the filtered pooled sample, Pearson r with quality is 0.444950 for alcohol, -0.262930 for volatile acidity and -0.305876 for density. Alcohol is the strongest positive correlate among measured predictors; density, not volatile acidity, is the strongest negative correlate. Free and total sulfur dioxide correlate at 0.720607. Mean volatile acidity is 0.525708 g/dm³ in red wine (n=1,595) versus 0.278241 in white wine (n=4,898). These descriptive comparisons do not establish causation.

## Visualizations
![Alcohol and volatile acidity, separated by wine type](wine_scatter.png)
Each panel uses the same axes and quality colour scale, avoiding the original mismatched wine-type legend. Higher quality scores tend to occur at higher alcohol levels, with substantial overlap.

![Pooled Pearson correlation matrix](wine_correlations.png)
The matrix shows associations, including the negative density–quality relationship. Pooled correlations can differ from within-type relationships.

## Limitations
Correlation is not causation. Quality scores are ordinal and imbalanced. Filtering may change estimates; pooled wine types may confound associations. Portuguese Vinho Verde samples cannot represent all wines. Consumer preferences, grape varieties and production methods are unavailable. No universal high-quality threshold is inferred from the scatter plot.

## Reproduce on Windows
Install Python 3.11 or 3.12 from python.org if needed. Open this folder in File Explorer, type `cmd` in the address bar, and press Enter. Run each line separately:

```bat
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python analysis.py
```

For offline data already downloaded, use `python analysis.py --data-dir "C:\path\to\data"` instead. Output files overwrite the generated PNGs and results.json in this repository folder. Internet access is required for dependency installation and automatic data retrieval.

For the notebook, run `python -m jupyterlab`, open WineQualityVisualization.ipynb, and select Run > Run All Cells. Keep analysis.py beside the notebook. The notebook downloads data automatically; for offline use change `main()` to `main(data_dir=r"C:\path\to\data")`. The script is the simplest reproduction route.

## Status and provenance
Core analysis completed and rerun locally on 4 December 2026 using the UCI CSVs. Submission package prepared with Codex assistance for reproducibility, documentation and figure corrections. Public updates, classmate review and the Moodle verification exercise remain separate tasks. No peer review is claimed.
