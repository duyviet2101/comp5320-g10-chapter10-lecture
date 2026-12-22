#!/bin/bash
# Make a copy of the repo for the class, with a new history and without team-only/.
# usage: team-only/make_class_copy.sh FOLDER
set -e
target=${1:?folder to create}
root=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
[ -e "$target" ] && { echo "$target already exists. Choose another folder."; exit 1; }
mkdir -p "$target"
git -C "$root" archive HEAD | tar -x -C "$target" --exclude 'team-only' --exclude 'CHECKLIST.md' --exclude 'AGENTS.md'
cd "$target"
git init -q -b main
git config user.name "$(git -C "$root" config user.name)"
git config user.email "$(git -C "$root" config user.email)"
git fetch -q "$root" 'refs/tags/*:refs/tags/*'
git add -A && git commit -q -m "Chapter 10: lecture, demo and tutorial"
echo "Not included: team-only/, CHECKLIST.md, AGENTS.md"
echo "Ready: $target. Nothing has been published."
