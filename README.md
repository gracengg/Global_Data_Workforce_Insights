# Data Professional Survey: Power BI Report and Metric Review

**Grace Ngo | Power BI, Power Query and survey reporting**

This repository contains a one-page Power BI report built from a 630-response data-professional survey, together with a reproducible review of its metric definitions. The report explores job roles, salary bands, programming-language preferences, geography and reported satisfaction.

The survey responses were collected in **June 2022**. They are not a representative estimate of the global data workforce or a current salary benchmark. The repository name is retained for link continuity; this README uses the narrower scope supported by the data.

## Verified metrics

The embedded model was inspected directly rather than inferring values from chart titles.

| Measure | Result | Valid responses |
| --- | ---: | ---: |
| Survey respondents | 630 | 630 |
| Mean reported age | 29.87 years | 630 |
| Mean salary satisfaction | 4.27 / 10 | 623 |
| Mean work/life satisfaction | 5.74 / 10 | 620 |

The satisfaction measures have different denominators. Seven salary-satisfaction responses and ten work/life responses are missing. A dashboard should display each metric's valid-response count rather than implying that every measure uses all 630 respondents.

The model's `Average Salery` column is a **salary-band proxy in thousands of USD**. Closed intervals are represented by their midpoint, and `225k+` is coded as 225. Its mean of 53.90 is therefore not an observed average salary. The upper band's true midpoint and the sample's exact mean salary cannot be recovered from the banded responses.

## Source and contribution

The survey source is [Alex The Analyst's Power BI dataset](https://github.com/AlexTheAnalyst/Power-BI/blob/main/Power%20BI%20-%20Final%20Project.xlsx). All 630 respondent identifiers in the embedded model match that source's identifier set. The dataset is third-party material; this project does not claim original survey collection or a proprietary workforce study.

The report demonstrates Power Query preparation and visual reporting. The added publication review makes denominators, salary-proxy assumptions, refresh portability and source lineage explicit. [Source verification](docs/source_lineage.json) records the upstream workbook fingerprint without exporting individual identifiers.

## Report status

[The PBIX file](Global%20Data%20Workforce%20Insights.pbix) is the original reference report. Its embedded model and nine report objects were inspected successfully. The file uses implicit aggregations and contains no explicit DAX measures. It also retains a machine-specific Excel source path and several display-label spelling errors.

The binary is preserved as a reference. **Native Power BI Desktop rendering, refreshed-source behavior and the proposed revised layout have not been verified.** The repository therefore does not present it as a finalized production dashboard. [The precise report revisions](docs/report_revision.md) and [proposed explicit measures](model/Measures.dax) identify what must be applied and checked in Desktop.

## Reproduce the metric review

Python 3.12 was used for verification. No Power BI login or service publication is required.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/audit_report.py
python -m unittest discover -s tests -v
```

The read-only audit uses PBIXRay to inspect the existing embedded model. It exports [aggregate metrics](reports/metric_review.json) and a source hash. It does not export respondent IDs, emails or respondent-level attributes and does not modify the PBIX.

## Interpretation

Country and role groups are uneven, and responses are self-selected. Recorded preferences are not estimates of employer demand. Salary bands are coarse and cannot establish precise compensation levels or pay differences attributable to a job role. The report is useful as an example of descriptive survey reporting and metric governance; current compensation decisions require a more suitable source and analysis.

For the portfolio, this reference report is held behind the more developed institutional reporting and NSDUH examples. A distinct question, corrected native measures and a verified Desktop export would be needed before adding it as a featured case.
