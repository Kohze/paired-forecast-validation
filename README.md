# Holding out two people together changes the validation score of identical forecasts

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University)

**[Read the paper (PDF)](Holding%20out%20two%20people%20together%20changes%20the%20validation%20score%20of%20identical%20forecasts.pdf)** · [Zenodo](https://doi.org/10.5281/zenodo.25732217) · [Editable manuscript](manuscript/article.tex) · [Build instructions](manuscript/README.md) · [Immutable release](https://github.com/Kohze/paired-forecast-validation/releases/tag/preprint-2026-12-29-disclosure)

## Abstract

When predictions for two people are evaluated together, the outcome of each person can inform the other's forecast even if neither contributes to their own. We isolated the effect of this dependence by rearranging identical forecasts of gene-pair reversals after RNA reannotation into three pairing schedules. Across four studies, reciprocal training increased joint F1 by 9.39 to 17.15 percentage points when the other trainers differed, although individual F1 was identical by construction. In groups of six, the increase persisted across all 25 contrasts at fixed trainer overlap. Allowing overlap to change could reverse the effect when adjustments were capped. Among 68 forecasting rules, reciprocal validation selected larger adjustments that performed worse on joint holdout in all four original studies, with mixed results in additional muscle and skin samples. In a separate task predicting RNA detection at greater depth, even a partner measured with a different assay raised pooled joint F1 by about four points. Estimates of performance for two previously unseen people can thus depend on which observations were withheld together.

## Files

This preprint includes the methods, references, figure files and associated figure tables. The full computational analysis and the original biological datasets are separate from this release.

The release includes SHA-256 checksums for the PDFs and editable archive. Download all release assets into one folder before checking them against SHA256SUMS.txt.

## AI disclosure

OpenAI Codex assisted with study design, literature review, programming, data analysis, figure preparation, interpretation and manuscript drafting and revision.

## Supporting materials

The ZIP includes a Python check of selected results from the figure tables. The full data-processing workflow is outside this package.

From the manuscript directory, run python check.py with Python 3 to verify selected results. The script reads only the supplied files.
