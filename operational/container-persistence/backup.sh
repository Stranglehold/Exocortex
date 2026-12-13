#!/usr/bin/env bash
# backup.sh — snapshot Aporia's custom layer from agent-zero-v2
# Run from Git Bash or WSL on the host. Uses docker cp.
#
# Usage: bash backup.sh [container_name]
#   default container: agent-zero-v2

set -euo pipefail

CONTAINER="${1:-agent-zero-v2}"
BACKUP_DIR="$(cd "$(dirname "$0")" && pwd)/snapshot"
TIMESTAMP=$(date -u +%Y%m%dT%H%M%SZ)

echo "Backing up $CONTAINER → $BACKUP_DIR ($TIMESTAMP)"
mkdir -p "$BACKUP_DIR"

# ── Plugins (our entire custom layer) ────────────────────────────────────────
echo "  plugins/_exocortex..."
docker cp "$CONTAINER:/a0/usr/plugins/_exocortex" "$BACKUP_DIR/_exocortex"

echo "  plugins/_office..."
docker cp "$CONTAINER:/a0/usr/plugins/_office" "$BACKUP_DIR/_office" 2>/dev/null || echo "    (empty or missing)"

# ── Agent profile ────────────────────────────────────────────────────────────
echo "  agents/tiny-local..."
docker cp "$CONTAINER:/a0/agents/tiny-local" "$BACKUP_DIR/tiny-local"

# ── Settings ─────────────────────────────────────────────────────────────────
echo "  settings.json..."
docker cp "$CONTAINER:/a0/usr/settings.json" "$BACKUP_DIR/settings.json"

# ── Ontology (custom, outside plugin) ────────────────────────────────────────
echo "  ontology..."
docker cp "$CONTAINER:/a0/usr/ontology" "$BACKUP_DIR/ontology" 2>/dev/null || echo "    (missing)"

# ── Memory config ────────────────────────────────────────────────────────────
echo "  memory config..."
mkdir -p "$BACKUP_DIR/memory"
docker cp "$CONTAINER:/a0/usr/memory/classification_config.json" "$BACKUP_DIR/memory/classification_config.json" 2>/dev/null || true
docker cp "$CONTAINER:/a0/usr/memory/co_retrieval_log.json" "$BACKUP_DIR/memory/co_retrieval_log.json" 2>/dev/null || true

# ── Knowledge files ──────────────────────────────────────────────────────────
echo "  knowledge..."
docker cp "$CONTAINER:/a0/usr/knowledge" "$BACKUP_DIR/knowledge" 2>/dev/null || echo "    (missing)"

# ── Uploads (letters, design notes sent to her) ─────────────────────────────
echo "  uploads..."
docker cp "$CONTAINER:/a0/usr/uploads" "$BACKUP_DIR/uploads" 2>/dev/null || echo "    (missing)"

# ── Exocortex operator files ────────────────────────────────────────────────
echo "  Exocortex operator files..."
docker cp "$CONTAINER:/a0/usr/Exocortex" "$BACKUP_DIR/Exocortex" 2>/dev/null || echo "    (missing)"

# ── Scheduler ────────────────────────────────────────────────────────────────
echo "  scheduler..."
docker cp "$CONTAINER:/a0/usr/scheduler" "$BACKUP_DIR/scheduler" 2>/dev/null || true

# ── Skills ───────────────────────────────────────────────────────────────────
echo "  skills..."
docker cp "$CONTAINER:/a0/usr/skills" "$BACKUP_DIR/skills" 2>/dev/null || echo "    (missing)"

# ── Workspace (her research, wiki, office, artifacts) ────────────────────────
echo "  workspace..."
docker cp "$CONTAINER:/a0/usr/workdir/workspace" "$BACKUP_DIR/workspace" 2>/dev/null || echo "    (missing)"

# ── Stamp ────────────────────────────────────────────────────────────────────
echo "$TIMESTAMP" > "$BACKUP_DIR/.backup_timestamp"
echo ""
echo "Done. Snapshot at: $BACKUP_DIR"
echo "Timestamp: $TIMESTAMP"
