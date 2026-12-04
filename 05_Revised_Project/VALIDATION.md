# Actual candidate validation

Execution succeeded offline (exit 0). See execution_log.txt and sensitivity_results.json for actual output and Python/pandas versions.

PASS: both input SHA-256 values equal the hashes in the existing baseline results.json.
PASS: pooled full/filtered counts are 6,497/6,493.
PASS: three filtered pooled correlations match the baseline within absolute tolerance 1e-12.
PASS: group counts sum to pooled counts for both samples.
PASS: white sample count and the three correlations are identical before and after filtering.

These checks validate data identity, baseline continuity and expected filtering behaviour. They do not constitute external peer review or full project validation. No fresh virtual-environment installation, online download, statistical significance test or browser test was performed.
