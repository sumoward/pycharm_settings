# PyCharm settings

A snapshot from PyCharm 2019.3–2020.1, originally managed by JetBrains' Git-based
Settings Repository plugin. It is not a project or a PyCharm settings export ZIP.

## What's included

- Editor, appearance (Darcula), file types, search, debugging, diff and VCS preferences.
- A default code style and inspection profile in `codestyles/` and `inspection/`.
- Linux-specific look and feel in `_linux/`.
- Plugin and database driver preferences.
- External tool definitions for three Python utilities in `tools/`.

These settings reflect the original IDE and plugins. Newer PyCharm versions may ignore
some settings, and plugin XML does not install the plugins. In particular, review
the historical driver versions in `databaseDrivers.xml` before adopting them; use
current drivers for new connections.

## Use the settings

1. Back up your current settings with **File → Manage IDE Settings → Export Settings**.
   Use a separate IDE profile if you want to try this snapshot without changing your
   everyday setup.
2. Prefer recreating the settings you want in the IDE, especially on current PyCharm.
   To try the raw XML, quit PyCharm, find its
   [configuration directory](https://www.jetbrains.com/help/pycharm/directories-used-by-the-ide-to-store-settings-caches-plugins-and-logs.html),
   and copy only the files you want. Root-level settings XML goes into `options/`;
   `_linux/` belongs under `options/` on Linux only. Copy selected files from
   `codestyles/`, `inspection/`, and `tools/` into those same-named directories
   directly under the configuration directory. Compare any files you would overwrite.
3. Restart PyCharm and verify the settings you selected. Once they work, use
   **Export Settings** to make a ZIP you can use with **Import Settings**. Don't
   pass a GitHub source archive to **Import Settings**.

The [Settings Repository plugin](https://www.jetbrains.com/help/pycharm/settings-repository.html)
is deprecated and no longer bundled. If your older IDE still uses it, use a clone
or fork as the repository and back up your local settings before syncing. On
current PyCharm, use [Backup and Sync](https://www.jetbrains.com/help/pycharm/sharing-your-ide-settings.html)
to sync verified settings through your JetBrains Account; it does not sync from
this Git repository.

### External tools

To use `pyflakes`, `isort`, or `pydocstyle`, install the tools in a trusted
environment, then check their program paths in **Settings → Tools → External Tools**.
PyCharm must be able to find them on its own `PATH`; if it cannot, set each
program to its absolute path locally. Run `pyflakes` and `isort` with a file
selected (`isort` can rewrite it). `pydocstyle` checks the current project
directory.

## Maintain the snapshot

Run `python3 validate_xml.py` from the repository to parse every tracked XML
file. This checks well-formedness, not whether a particular IDE or plugin version
can use the settings.

Review `git diff --cached` before committing. Keep accounts, endpoints, Docker and
database connections, interpreters, absolute paths, and export ZIPs local. Ignore
rules are a safeguard, not a substitute for review. Removing settings from the
current snapshot does not remove them from earlier commits.

## Documentation

- Wiki seed (to be published to the GitHub wiki): [wiki/Home.md](wiki/Home.md); once published: https://github.com/sumoward/pycharm_settings/wiki
- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security: [SECURITY.md](SECURITY.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

## Licence

MIT — see [LICENSE](LICENSE).
