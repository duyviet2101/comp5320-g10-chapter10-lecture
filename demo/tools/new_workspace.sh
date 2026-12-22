#!/bin/bash
# Make a clean copy for the agent. It contains only the app: no prompts, tools or answers.
# usage: tools/new_workspace.sh start|pinned|fallback|mistake FOLDER
set -e
version=${1:?which version}; target=${2:?folder to create}
root=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
[ -e "$target" ] && { echo "$target already exists. Choose another folder."; exit 1; }
git -c advice.detachedHead=false clone -q --single-branch --no-tags --branch "$version" "$root" "$target"
cd "$target"
git switch -q -c work
git remote remove origin
git tag -d "$version" > /dev/null
uv sync -q
echo "Ready: $(pwd) ($(git log --oneline | wc -l | tr -d ' ') commits)"
