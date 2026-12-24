#!/usr/bin/env bash

if ! command -v gh >/dev/null 2>&1; then
  echo 'Install GitHub CLI before running this script.' >&2
  exit 1
fi

read -r -p 'Source template (OWNER/REPO): ' source_template || exit 1
read -r -p 'Destination sandbox organization: ' destination_org || exit 1

if [[ ! "$source_template" =~ ^[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+$ || ! "$destination_org" =~ ^[a-zA-Z0-9-]+$ ]]; then
  echo 'Enter the source as OWNER/REPO and the destination as an organization name, not a URL.' >&2
  exit 1
fi

if ! gh api "orgs/$destination_org" --silent; then
  echo 'Could not verify the destination organization. No repositories were created.' >&2
  exit 1
fi

repositories=(
  burrow-bookings
  burrow-payments
  burrow-host-portal
  burrow-tube-maze-test
  burrow-snack-catalog
)

printf 'Create these private repositories in %s from %s:\n' "$destination_org" "$source_template"
printf '  %s\n' "${repositories[@]}"
read -r -p 'Is this the dedicated sandbox organization? Type yes to create the repositories: ' confirm || exit 1
if [[ "$confirm" != yes ]]; then
  echo 'Cancelled. No repositories were created.'
  exit 1
fi

for repo in "${repositories[@]}"; do
  if ! gh repo create "$destination_org/$repo" --template "$source_template" --private; then
    printf 'Stopped at %s/%s. Check which repositories already exist before creating the rest.\n' "$destination_org" "$repo" >&2
    exit 1
  fi
done
