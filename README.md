# GrievanceAI — HackFusion 4.0 Final Package

## Included
- Streamlit application with separate Citizen, Officer and Administrator login portals.
- Citizen registration/login, complaint submission, grievance history and saved drafts.
- Officer dashboard, case workspace, repair verification, hotspot analysis, privacy review and escalation.
- HackFusion extensions 01–07: live policy activation V2/V3/V4, prompt-injection safeguards, linked departmental tasks and transfer-loop detection, evidence comparison/anti-reuse signals, persistent drafts, recurring hotspot analysis, dispute/SLA escalation.
- Gemini integration and privacy-preserving Langfuse generation spans. Complaint text, contact details and image bytes are not sent as Langfuse trace payloads.
- SQLite persistence and private evidence storage.
- Original HackFusion policy-update ZIP retained for audit/demo reference. Policy snapshots used by the app are embedded in `app.py`; `policy_cases.csv` files are test fixtures and are not imported as citizen cases.

## Install and run (Windows PowerShell)
1. Copy your existing `.env` from District Core into this folder. If you do not have one here, copy `.env.example` to `.env` and insert your existing Gemini and Langfuse keys.
2. Run:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Demo logins
- Officer username: `officer`
- Officer password: `HackFusion@2026`
- Administrator username: `admin`
- Administrator password: `Admin@HackFusion2026`

Values in `.env` override these defaults. Change demo passwords before exposing the app beyond a trusted local demo. Citizens create their own accounts from the Citizen portal.

## Existing project preservation
This package runs in its own folder and creates `grievanceai.db` and `private_uploads/` beside `app.py`. It does not overwrite the existing District Core `grievances.db`, source files, history vectors or backups. To preserve existing credentials, copy the existing `.env` file into this package; do not paste keys into chat or commit `.env`.

## Notes
- The portal is a hackathon prototype and uses synthetic Nanded policy data. It is not an official government service.
- Evidence AI is decision support only. It cannot prove fraud or automatically close a case. Human review remains required.
- Notification/calling integrations are simulated unless the corresponding credentials are configured.
