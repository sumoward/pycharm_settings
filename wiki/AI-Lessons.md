# AI Lessons Learned — PyCharm Settings

This page captures what I learned while building, modernizing, and testing **pycharm_settings** with AI coding tools.

## Key Takeaways

- Using AI to scan and sanitize IDE XML snapshots caught machine-specific paths and local history metadata before making the repo public.
- Adding a lightweight validation script verifies that the XML configuration files remain well-formed after edits.
- Documenting which PyCharm versions and plugin format the snapshot targets avoids confusion when revisiting old configs.

## Workflow Notes

- I keep verification automated (unit tests, linters, or offline checks) so AI-assisted changes are validated objectively rather than by eye.
- I review security-sensitive paths—credentials, proxy headers, serialization, and file I/O—explicitly before publishing a repository.
