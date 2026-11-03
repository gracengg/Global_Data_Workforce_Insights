# Power BI report revisions

The following edits are specified against the existing report. They have not been applied to or rendered in the reference binary.

| Existing display or behavior | Required revision |
| --- | --- |
| Data Professional Survey Breakdown | Data Professional Survey: Roles and Work Experience |
| Page 1 | Survey overview |
| Job Tittle | Job role |
| Average Salery | Salary-band midpoint (USD thousands); do not label as exact salary |
| Favorite Programming Language with spelling/spacing inconsistencies | Preferred programming language |
| Gauge bounds derived from observed minimum/maximum | Fixed 0 and 10 bounds, with valid-response count beside each mean |
| Implicit aggregation aliases such as Sum/Min retained in query names | Explicit, named measures for respondent count and metric-specific averages/counts |
| Local absolute Excel path | A documented SourcePath parameter pointing to the authorized upstream workbook |

## Native revision sequence

1. Open a copy of the reference PBIX in Power BI Desktop and reconnect it to the upstream workbook. Preserve the reference file.
2. Parameterize the source path. Remove unneeded respondent and collection metadata from the reporting model. Keep any required key only for distinct counting.
3. Apply explicit measures from `model/Measures.dax`, verifying that the existing column names match. Friendly measure names avoid exposing the source's spelling errors.
4. Use 0-10 satisfaction scales with their own response counts. Label salary values as band-midpoint proxies, preferably retaining the bands rather than implying precise salaries. Do not invent a midpoint for the open-ended band.
5. Add the source, June 2022 collection period, self-selection limitation and metric definitions to the report.
6. Verify totals, filters, selection interactions, missing responses, small groups, units and labels. Export the final report image or PDF from Desktop and review it at normal size before replacing the reference or featuring it in the portfolio.

## Analytical extension before featuring

A useful extension would examine how satisfaction varies within sufficiently supported role groups while reporting denominators and the effect of salary-band assumptions. It would not frame this convenience sample as a global pay benchmark or interpret unadjusted group differences as causal effects.
