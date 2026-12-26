# Forma · local student accounts

On Windows x64 with Python 3.14, double-click **Start Forma.cmd**. The first start requires internet for packages and the checksum-pinned PostgreSQL distribution. Keep the terminal open. Use [Forma](http://127.0.0.1:18785/) on this computer. The launcher uses the original [PA2 design](../../../apps/pa2-ux/index.html) as a template. Opening the prototype file directly runs the old simulation.

## Demonstration

Open `%LOCALAPPDATA%\FormaPA2\demo-accounts.txt` privately. The two passwords are random, written once for the demo and kept outside Git. New registrations start with empty records. Use fictional data only.

1. Sign in as **amina**. The starting GPA is 70 / 30 = 2.33.
2. Open **Academic record**. Edit the third grade (Y, 5 credits) from 0 to 2. Save the draft and refresh. The confirmed GPA stays at 2.33.
3. Confirm the revision. The GPA becomes 80 / 30 = 2.67. Sign out.
4. Sign in as **daniyar**. The GPA is still 100 / 30 = 3.33. Sign out and return to Amina to verify persistence. Restore Y to 0 and confirm for the next rehearsal.

## Verification

While the app is running, open PowerShell in this directory and run

```powershell
& "$env:LOCALAPPDATA\FormaPA2\venv\Scripts\python.exe" test_accounts.py -v
```

Tests create and remove disposable users. FastAPI uses Argon2id password hashes and expiring, revocable HttpOnly sessions. PostgreSQL listens on loopback port 55438. Its data and credentials stay under the local Windows profile. Stop the API with Ctrl+C. PostgreSQL stays available for relaunch. To stop just the Forma database after the API exits, run

```powershell
& "$env:LOCALAPPDATA\FormaPA2\package\native\bin\pg_ctl.exe" -D "$env:LOCALAPPDATA\FormaPA2\data" -m fast stop
```

This local demonstration uses HTTP, one browser session per browser profile and no university identity verification. The GPA arithmetic runs in the browser. The server checks ownership, draft confirmation and version conflicts. Planner and audit rules are examples. The advisor uses local rules. No LMS or external AI service is connected.
