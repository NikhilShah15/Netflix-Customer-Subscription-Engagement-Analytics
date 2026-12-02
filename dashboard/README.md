# Restoring the Power BI dashboard

The original `Netflix-Dashboard.pbix` is stored as three Base64 parts because the GitHub transfer connection could not accept the full binary in one upload.

From the repository root, run:

```bash
python dashboard/restore_dashboard.py
```

This recreates `dashboard/Netflix-Dashboard.pbix` in this folder. Open the restored file with Power BI Desktop.
