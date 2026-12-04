# Wine Quality sensitivity candidate

Independent methodological addition, prepared before any classmate feedback in the checked Issue. Not published or committed. Original official analysis, notebook, figures and results remain unchanged.

## Run
Install the dependency with `python -m pip install -r requirements.txt` if required. From this candidate folder, run:

```bat
python analysis_sensitivity.py --data-dir "C:\path\to\UCI-data"
```

The data directory must contain winequality-red.csv and winequality-white.csv from https://archive.ics.uci.edu/dataset/186/wine+quality (Cortez et al., 2009, DOI 10.24432/C56S3T; dataset documented as CC BY 4.0). Both are semicolon-separated. No raw records are included in this candidate folder. For this workspace, those files are two directories above this candidate folder: `python analysis_sensitivity.py --data-dir "..\.."`. Keep their filenames unchanged.

Outputs are sensitivity_results.csv and sensitivity_results.json beside the script, regardless of the launch directory. They are overwritten on a rerun; no baseline or external submission files are written. JSON records input SHA-256 values and Python/pandas versions. The supplied outputs are from the actual local run; a fresh dependency installation was not tested.

## Exact methodological change
The baseline filter is retained as one comparison, not applied by default to all results. The candidate calculates three already-discussed feature–quality Pearson correlations and mean volatile acidity for full/filtered × pooled/red/white samples. Required input fields are checked for presence, numeric type and missingness. This is a companion source file, not a rewritten baseline notebook.

## Observed results
| Sample | Group | n | Alcohol–quality r | Volatile acidity–quality r | Density–quality r |
| --- | --- | ---: | ---: | ---: | ---: |
| full | pooled | 6497 | 0.444319 | -0.265699 | -0.305858 |
| full | red | 1599 | 0.476166 | -0.390558 | -0.174919 |
| full | white | 4898 | 0.435575 | -0.194723 | -0.307123 |
| filtered | pooled | 6493 | 0.444950 | -0.262930 | -0.305876 |
| filtered | red | 1595 | 0.479181 | -0.384683 | -0.177713 |
| filtered | white | 4898 | 0.435575 | -0.194723 | -0.307123 |

Across these three pooled correlations, the largest absolute filter-related change is 0.002770. Full-sample volatile-acidity correlations are -0.390558 (red) and -0.194723 (white), while the pooled value is -0.265699. This supports describing wine-type heterogeneity explicitly. It does not prove confounding has been removed, or that the correlations differ significantly. Full data remain useful because the four excluded observations have not been established as measurement errors.

## Limits
Quality is ordinal; correlations are descriptive. There is no causal adjustment, sampling-independence check, uncertainty estimate, alternate-threshold search or prediction claim. No raw-data licence is inferred for the code. Adopt only after author review; only actual future feedback can establish a feedback-driven revision.
