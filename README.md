# Energy poverty in Central Europe: partial replication and model diagnostics

An AI-assisted Python re-examination of **Lisicki, Franczak, Sinha & Yang (2024)**, *Impact of the macroeconomic factors on the level of energy poverty—case of the Czech Republic, Poland and Slovakia*, *Economics and Environment*, 90(3). [Paper](https://doi.org/10.34659/eis.2024.90.3.836) · [Publisher PDF and appendix](https://ekonomiaisrodowisko.pl/journal/en/article/view/836/727)

This repository is a portfolio-oriented reproducibility exercise, not a new peer-reviewed publication. It highlights applied energy economics, Python, econometric modelling, data analysis, and model validation while making the boundary between replication and new analysis explicit.

## What is replicated—and what is not

### Partial replication

- Re-estimation of the paper's final **Poland** OLS specification: electricity price, energy use per person, inflation, net electricity imports, and fossil-fuel electricity share.
- The 18 annual observations for 2005–2022 were manually transcribed from the published appendix.
- The estimated Poland coefficient pattern and in-sample fit are compared with the published table.

### New diagnostics and exploratory analysis

- HC3 heteroskedasticity-robust p-values.
- Variance inflation factors, Breusch–Pagan tests, and Durbin–Watson statistics.
- A chronological 2019–2022 holdout exercise compared with a last-observation baseline.
- Application of the Poland variable set to Czechia, Slovakia, and the pooled data as **exploratory benchmarks only**.

The original Czech, Slovak, and pooled model specifications are **not replicated** because the printed appendix does not provide every required series in a sufficiently unambiguous form. The original correlation screening and backward-selection path are also not reproduced. Accordingly, this repository should not be described as a full replication of the paper.

## Main findings

The re-estimated Poland specification has an in-sample R² of 0.980. Its electricity-price coefficient is approximately **−93.72**, consistent with the negative t-statistic and confidence interval in the published table but inconsistent with the positive coefficient printed in that table and parts of its narrative. This is documented as a discrepancy, not treated as proof of which published value was intended.

| Model | Status | R² | 2019–2022 holdout RMSE | Last-observation baseline RMSE |
|---|---|---:|---:|---:|
| Poland | Partial replication | 0.980 | 2.53 | 1.42 |
| Czechia | Exploratory | 0.826 | 2.51 | 0.37 |
| Slovakia | Exploratory | 0.858 | 1.39 | 2.01 |
| Pooled | Exploratory | 0.719 | 6.50 | 1.44 |

![Energy poverty trends](results/energy_poverty.svg)

A high in-sample fit does not imply reliable prediction: the Poland model underperforms the simple baseline on this small holdout. HC3 inference is also less favorable for several terms than conventional OLS inference. These results are associations, not causal estimates.

## Method

For each specification, the script estimates OLS with an intercept. The Poland partial replication uses all 18 observations. Diagnostics are computed on the full estimation sample. For the chronological check, models are fitted on 2005–2018 and evaluated on 2019–2022 using observed contemporaneous predictors. The baseline predicts each country's holdout years with its 2018 outcome.

The holdout is a diagnostic rather than independent prospective validation: the specification was selected in the original full sample, and the test-period predictors are observed rather than forecast. Pooled OLS is deliberately retained only as a transparent benchmark; it does not model country effects or within-country dependence.

## Reproduce the analysis

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python analysis.py
```

The script validates panel keys and writes all generated outputs to `results/`:

- `model_summary.csv`: fit, specification tests, and holdout errors
- `coefficients.csv`: coefficients plus conventional and HC3 p-values
- `vif.csv`: variance inflation factors
- `holdout_predictions.csv`: actual and predicted test-period values
- `missingness.csv`: missing-value counts
- `energy_poverty.svg`: descriptive trend chart

## Data provenance and licensing

`data/appendix_subset.csv` is a manually transcribed and relabelled subset of Tables A–C in the article appendix, not an original source workbook. The article states that its appendix was compiled from Eurostat/European Commission, World Bank, and European Environment Agency data.

The publisher labels the article **CC BY-SA 4.0**. Eurostat permits reuse of its statistical data with attribution and disclosure of modifications; World Bank datasets are generally CC BY 4.0 unless individually labelled otherwise; and EEA material is generally CC BY unless a specific item says otherwise. The transcribed CSV is therefore redistributed under **CC BY-SA 4.0**, with attribution and modification notes in [DATA_LICENSE.md](DATA_LICENSE.md). Users seeking authoritative or updated observations should retrieve them from the [article appendix](https://ekonomiaisrodowisko.pl/journal/en/article/view/836/727), [Eurostat](https://ec.europa.eu/eurostat/data/database), [World Bank Open Data](https://data.worldbank.org/), and the [EEA](https://www.eea.europa.eu/en/analysis/indicators), and verify the terms attached to each selected series.

Missing values are preserved. No observations were imputed. Some appendix headings appear shifted, and source rounding or transcription may affect estimates. Energy-use values are kept on the printed scale because the appendix's unit labelling is ambiguous.

## Limitations

- Only 18 annual observations are available per country, making estimates and diagnostics fragile.
- Variable selection on the same small sample can inflate fit and understate uncertainty.
- Time-series dependence, structural breaks, measurement error, and multicollinearity may affect inference.
- The exploratory pooled model ignores country fixed effects and clustered/serial dependence.
- The holdout has only four years and is not a forecast of the predictors.
- Appendix transcription, rounding, missing values, and ambiguous headings prevent a full replication.
- No coefficient should be interpreted causally.

## AI assistance

Generative AI assisted with code review, documentation, repository preparation, and wording. The analysis is deterministic and inspectable; the repository author remains responsible for checking the data, methods, results, citations, and licensing claims. AI assistance did not create or alter observations.

## Citation

Please cite the original article:

> Lisicki, B., Franczak, I., Sinha, P., & Yang, L. (2024). Impact of the macroeconomic factors on the level of energy poverty—case of the Czech Republic, Poland and Slovakia. *Economics and Environment, 90*(3), 836. https://doi.org/10.34659/eis.2024.90.3.836

Machine-readable citation metadata is provided in `CITATION.cff`.

## License

Code is released under the MIT License. The transcribed appendix data is released under CC BY-SA 4.0; see [DATA_LICENSE.md](DATA_LICENSE.md). The article, source datasets, names, and trademarks remain subject to their respective rights and terms.
