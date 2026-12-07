# On Color Theory 1.1.0 (build 3)

Follows 1.0.1. This release moves the app into the App Sandbox. No color mathematics, no analysis, and no stored data changed.

## App Sandbox

The app now runs in the App Sandbox, which limits what it can reach on your Mac to what it needs. It may open outgoing connections, and it uses them only to reach Ollama on this computer. Two file exceptions let Help show and remove Ollama's app and its model folder (`~/.ollama/models`) when you ask it to.

Your Color Tray and settings move into the app's container the first time the new version opens. There is nothing to do by hand, and nothing is lost.

## Contrast wording

Check now calls the stricter WCAG contrast level "AAA", the name the standard and most tools use. The thresholds are unchanged.

## For developers

- `Scripts/build-app.sh` signs with `Support/OnColorTheory.entitlements` and copies `Support/container-migration.plist` into the app, so macOS can move the Color Tray and settings on first launch.
- The app looks for Ollama's files under the account's real home folder, because inside the sandbox the usual home folder is the app's container.
- The first CI workflow builds and tests the app, checks the property lists, and runs the writing standards. Dependabot watches the workflow actions and the Swift packages.
- The writing rules now come from `house-standards/`, the copy every app in the portfolio carries. The rule against comments that narrate history stays with this app, in `Scripts/standards/writing_gate.py`.
