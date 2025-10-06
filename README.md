
# Firewall Audit Report

Analyze firewall rule exports for broad/duplicated/overlapping rules and produce recommendations.

## Quick Start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m fw_audit --rules rules.csv --out report.md
```
CSV columns expected (simplified): name,src,dst,service,action
