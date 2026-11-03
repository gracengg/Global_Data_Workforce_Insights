"""Read the existing PBIX and export aggregate metric definitions and checks."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

import pandas as pd
from pbixray import PBIXRay

ROOT = Path(__file__).resolve().parents[1]
TABLE = "Data Professional Survey"
AGE = "Q10 - Current Age"
SALARY_BAND = "Q3 - Current Yearly Salary (in USD)"
SALARY_HAPPINESS = "Q6 - How Happy are you in your Current Position with the following? (Salary)"
BALANCE = "Q6 - How Happy are you in your Current Position with the following? (Work/Life Balance)"


def metric(values, low, high):
    numbers = pd.to_numeric(values, errors="raise").dropna()
    if not numbers.between(low, high).all():
        raise ValueError("Metric values outside the declared scale")
    return {"valid_responses": int(len(numbers)), "mean": float(numbers.mean()) if len(numbers) else None,
            "median": float(numbers.median()) if len(numbers) else None}


def summarize(frame):
    required = {"Unique ID", AGE, SALARY_BAND, "Average Salery", SALARY_HAPPINESS, BALANCE}
    if not required.issubset(frame):
        raise ValueError("Unexpected survey schema")
    if frame["Unique ID"].isna().any() or frame["Unique ID"].duplicated().any():
        raise ValueError("Respondent identifiers require review before counting")
    proxy = pd.to_numeric(frame["Average Salery"], errors="raise")
    closed = frame[SALARY_BAND].notna() & ~frame[SALARY_BAND].str.endswith("+", na=False)
    return {
        "respondents": int(len(frame)),
        "age": metric(frame[AGE], 1, 120),
        "salary_satisfaction_0_to_10": metric(frame[SALARY_HAPPINESS], 0, 10),
        "work_life_satisfaction_0_to_10": metric(frame[BALANCE], 0, 10),
        "original_salary_proxy_thousand_usd": {
            "valid_responses": int(proxy.notna().sum()), "mean": float(proxy.mean()),
            "definition": "Closed-band midpoints; open-ended 225k+ band coded as 225. Not an observed mean salary."},
        "closed_band_midpoint_thousand_usd": {
            "valid_responses": int(proxy[closed].notna().sum()), "mean": float(proxy[closed].mean()),
            "excluded_open_ended_responses": int((~closed).sum()),
            "definition": "Mean of salary-band midpoint proxies after excluding open-ended bands. Still not exact salary."},
        "privacy": "Aggregate outputs only; respondent identifiers, emails and individual attributes are not exported."
    }


def audit(path):
    model = PBIXRay(str(path))
    result = summarize(model.get_table(TABLE))
    with zipfile.ZipFile(path) as archive:
        layout = json.loads(archive.read("Report/Layout").decode("utf-16-le"))
    result.update({"source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                   "report_pages": len(layout["sections"]),
                   "visual_objects": sum(len(s["visualContainers"]) for s in layout["sections"]),
                   "explicit_dax_measures": len(model.dax_measures),
                   "verification": "Embedded model and report metadata inspected; native Desktop rendering and refresh not verified."})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pbix", type=Path, default=ROOT/"Global Data Workforce Insights.pbix")
    parser.add_argument("--output", type=Path, default=ROOT/"reports/metric_review.json")
    args = parser.parse_args()
    result = audit(args.pbix)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__": main()
