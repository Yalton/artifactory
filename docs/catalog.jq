"# Kit catalog\n\nEvery kit in the library that has a release tag and a valid `module.yaml`. Each kit is its own repository in the `artifactory` org on repo.billbert.co, tagged `v<version>`. Regenerate this file with:\n\n```\nartifactory catalog --json --provider forgejo:repo.billbert.co/artifactory \\\n  | jq -r -f docs/catalog.jq > CATALOG.md\n```\n",
(.modules | group_by(.ecosystem)[] |
  "## \(.[0].ecosystem)\n\n| Kit | Version | What it does | Replaces |\n|---|---|---|---|",
  (.[] | "| \(.name) | \(.version) | \(.summary | gsub("\\|"; "\\|")) | \((.replaces // []) | join("; ") | gsub("\\|"; "\\|")) |"),
  "")
