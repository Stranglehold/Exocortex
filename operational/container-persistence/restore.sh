#!/usr/bin/env bash
# restore.sh — push Aporia's custom layer into a fresh agent-zero container
# Run from Git Bash or WSL on the host. Uses docker cp and docker exec.
#
# Usage: bash restore.sh [container_name]
#   default container: agent-zero-v2
#
# Expects a snapshot/ directory next to this script (from backup.sh).

set -euo pipefail

CONTAINER="${1:-agent-zero-v2}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
BACKUP_DIR="$SCRIPT_DIR/snapshot"

if [ ! -d "$BACKUP_DIR" ]; then
    echo "ERROR: No snapshot directory at $BACKUP_DIR"
    echo "Run backup.sh first, or point to a snapshot."
    exit 1
fi

if [ -f "$BACKUP_DIR/.backup_timestamp" ]; then
    echo "Restoring from snapshot taken at: $(cat "$BACKUP_DIR/.backup_timestamp")"
fi

echo "Restoring into $CONTAINER..."

# ── Plugins ──────────────────────────────────────────────────────────────────
echo "  plugins/_exocortex..."
docker cp "$BACKUP_DIR/_exocortex" "$CONTAINER:/a0/usr/plugins/_exocortex"

if [ -d "$BACKUP_DIR/_office" ]; then
    echo "  plugins/_office..."
    docker cp "$BACKUP_DIR/_office" "$CONTAINER:/a0/usr/plugins/_office"
fi

# ── Agent profile ────────────────────────────────────────────────────────────
echo "  agents/tiny-local..."
docker cp "$BACKUP_DIR/tiny-local" "$CONTAINER:/a0/agents/tiny-local"

# ── Settings ─────────────────────────────────────────────────────────────────
echo "  settings.json..."
docker cp "$BACKUP_DIR/settings.json" "$CONTAINER:/a0/usr/settings.json"

# ── Ontology ─────────────────────────────────────────────────────────────────
if [ -d "$BACKUP_DIR/ontology" ]; then
    echo "  ontology..."
    docker cp "$BACKUP_DIR/ontology" "$CONTAINER:/a0/usr/ontology"
fi

# ── Memory config ────────────────────────────────────────────────────────────
if [ -d "$BACKUP_DIR/memory" ]; then
    echo "  memory config..."
    docker exec "$CONTAINER" mkdir -p /a0/usr/memory
    for f in "$BACKUP_DIR"/memory/*.json; do
        [ -f "$f" ] && docker cp "$f" "$CONTAINER:/a0/usr/memory/$(basename "$f")"
    done
fi

# ── Knowledge ────────────────────────────────────────────────────────────────
if [ -d "$BACKUP_DIR/knowledge" ]; then
    echo "  knowledge..."
    docker cp "$BACKUP_DIR/knowledge" "$CONTAINER:/a0/usr/knowledge"
fi

# ── Uploads ──────────────────────────────────────────────────────────────────
if [ -d "$BACKUP_DIR/uploads" ]; then
    echo "  uploads..."
    docker cp "$BACKUP_DIR/uploads" "$CONTAINER:/a0/usr/uploads"
fi

# ── Exocortex operator files ────────────────────────────────────────────────
if [ -d "$BACKUP_DIR/Exocortex" ]; then
    echo "  Exocortex operator files..."
    docker cp "$BACKUP_DIR/Exocortex" "$CONTAINER:/a0/usr/Exocortex"
fi

# ── Scheduler ────────────────────────────────────────────────────────────────
if [ -d "$BACKUP_DIR/scheduler" ]; then
    echo "  scheduler..."
    docker cp "$BACKUP_DIR/scheduler" "$CONTAINER:/a0/usr/scheduler"
fi

# ── Skills ───────────────────────────────────────────────────────────────────
if [ -d "$BACKUP_DIR/skills" ]; then
    echo "  skills..."
    docker cp "$BACKUP_DIR/skills" "$CONTAINER:/a0/usr/skills"
fi

# ── Workspace ────────────────────────────────────────────────────────────────
if [ -d "$BACKUP_DIR/workspace" ]; then
    echo "  workspace..."
    docker cp "$BACKUP_DIR/workspace" "$CONTAINER:/a0/usr/workdir/workspace"
fi

# ── Clear pycache so patched files reload ────────────────────────────────────
echo "  clearing pycache..."
docker exec "$CONTAINER" bash -c '
    find /a0/usr/plugins/_exocortex -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null
    find /a0/usr/plugins/_office -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null
' || true

echo ""
echo "Done. Restart the A0 process (or the container) for changes to take effect."
echo "  docker restart $CONTAINER"
