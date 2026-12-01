#!/usr/bin/env bash
# Build upload-ready packages for Microsoft Copilot from skills/.
#
# dist/copilot/<skill>.zip   one zip per skill, SKILL.md at the zip root
#                            -> Copilot Chat "Upload skill", Copilot Studio agent
#                               "Upload skill", PowerPoint/SharePoint skills
# dist/agile-skills-all.zip  every skill folder side by side
#                            -> unzip into OneDrive /Documents/Cowork/skills/,
#                               .github/skills/ (GitHub Copilot) or ~/.claude/skills/
set -euo pipefail
cd "$(dirname "$0")/.."

python3 scripts/validate_skills.py skills

rm -rf dist && mkdir -p dist/copilot
for dir in skills/*/; do
  name=$(basename "$dir")
  (cd "$dir" && zip -qr -X "../../dist/copilot/${name}.zip" . -x '.*' -x '__MACOSX/*')
done
(cd skills && zip -qr -X ../dist/agile-skills-all.zip . -x '.*' -x '*/.*')

echo "Built:"
ls -1 dist/copilot dist/*.zip
