---
name: vault-validate
description: Use after any change to this vault, before reporting it as done. Runs the validator, writes the log when required, and reports.
---

# Vault validate

Read `_system/operating-contracts/validation-and-logging.md`; it defines the checks, the log rule and the report.

1. **Run the validator.** `python _system/scripts/validate.py --changed` (or `python3`, or `py` on Windows). Without Python, walk the manual checklist in the contract for every file you touched.
2. **Fix and re-run** until it reports no errors for your files. An error in a file you did not touch is reported, not fixed in passing.
3. **Log** when the contract's log rule applies: `logs/YYYY-MM-DD-<slug>.md` from `_templates/log.md`, listing every file created, updated and moved. Re-run the validator on the log.
4. **Report** in the contract's format: `passed`, `partial` or `failed`, with the files and the log path.
5. **Commit** if the human asked for one: stage only the paths you changed, Conventional Commit message, then add the hash to the report. Pushing is the human's call.

Done when the validator (or the manual checklist) reports no errors for the touched files, the log exists when required, and the report is delivered.
