.PHONY: test demo check starter

test:
	cd demo && uv run pytest -q
	cd tutorial/starter && uv run pytest -q

# Replay the recorded agent mistake
demo:
	@folder=$$(mktemp -d)/replay && demo/tools/new_workspace.sh mistake $$folder && demo/tools/check.sh $$folder

check:
	@grep -rnE 'TODO' --include='*.md' . --exclude-dir=.venv --exclude-dir=evidence | grep -vE 'FIXME|TODOs|AGENTS.md' || echo "Nothing left to do"

starter:
	python3 team-only/lab/build_starter.py
