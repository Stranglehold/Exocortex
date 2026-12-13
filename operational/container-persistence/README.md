# Container persistence

Everything Aporia runs on lives inside the `agent-zero-v2` container with zero
host mounts. An Agent Zero update means a new container image, which wipes
the filesystem. This directory holds what we need to rebuild our layer.

## What's here

- `backup.sh` — pulls everything worth keeping out of the container to this directory
- `restore.sh` — pushes it back into a fresh container
- `inventory.md` — what we own, what's stock, what's retired

## How it works

Run `backup.sh` periodically (or before an update) to snapshot the custom layer.
Run `restore.sh` after spinning up a fresh A0 container to re-apply our changes.

The scripts are meant to be run from a Git Bash or WSL shell on the host.
They use `docker cp` and `docker exec` — nothing fancy.

## What survives vs. what doesn't

Agent Zero's plugin system loads anything under `/a0/usr/plugins/`. Our
`_exocortex` and `_office` plugins live there. If A0 preserves `/a0/usr/`
across updates (which some versions do via Docker volumes), the plugins
survive. If the whole container is replaced, nothing survives without these
scripts.

The agent profile (`tiny-local`), settings, MCP config, and the idle
activation prompt are outside the plugin directory and always need restore.
