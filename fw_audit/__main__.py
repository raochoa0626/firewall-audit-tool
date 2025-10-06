
import argparse
import pandas as pd
from pathlib import Path

def is_broad(value):
    return value.lower() in {"any", "0.0.0.0/0", "all"}

def analyze(df):
    issues = []
    # Broad rules
    for _, r in df.iterrows():
        if is_broad(str(r["src"])) or is_broad(str(r["dst"])) or is_broad(str(r["service"])):
            issues.append(("broad", r["name"]))
    # Duplicates
    dupes = df[df.duplicated(subset=["src","dst","service","action"], keep=False)]
    for _, r in dupes.iterrows():
        issues.append(("duplicate", r["name"]))
    return issues

def write_report(issues, out_path):
    lines = ["# Firewall Audit Report", ""]
    if not issues:
        lines.append("No issues detected in provided rules.")
    else:
        lines.append("## Findings")
        for t, name in issues:
            lines.append(f"- **{t}**: {name}")
        lines.append("")
        lines.append("## Recommendations")
        lines.append("- Replace 'any' with specific networks/services where possible.")
        lines.append("- Remove or consolidate duplicate rules.")
        lines.append("- Enforce least privilege and document exceptions.")
    Path(out_path).write_text("\n".join(lines))

def main(argv=None):
    p = argparse.ArgumentParser(description="Firewall audit tool (simplified)")
    p.add_argument("--rules", required=True, help="CSV export of rules")
    p.add_argument("--out", required=True, help="Markdown report path")
    args = p.parse_args(argv)

    df = pd.read_csv(args.rules)
    issues = analyze(df)
    write_report(issues, args.out)

if __name__ == "__main__":
    main()
