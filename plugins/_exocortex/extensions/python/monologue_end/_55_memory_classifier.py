"""
Memory Classification Engine — Agent-Zero Hardening Layer
==========================================================
Hook: monologue_end
Priority: _55 (primary memory storage (stock _50/_51 memorizers disabled at install))

Classifies every memory on five deterministic axes:
  - Validity:           confirmed | inferred | deprecated | loop_period
  - Relevance:          active | dormant
  - Utility:            load_bearing | tactical | archived
  - Source:             user_asserted | agent_inferred | external_retrieved
  - Relational Salience: relationship_defining | collaboration_history | task_transient

After classification, runs deterministic conflict resolution:
  - Entity-value divergence detection
  - Negation pattern matching
  - Explicit correction detection
  - Priority: user_asserted > agent_inferred, confirmed > inferred,
    load_bearing > tactical > archived, recency as final tiebreaker

Also handles:
  - Memory health statistics for SALUTE integration (agent._memory_health)
  - Conflict audit log (agent._memory_conflict_log)
  - Periodic maintenance (tactical → archived after N cycles unused)

Storage: Classification metadata is stored INLINE in each Document.metadata
dict within FAISS InMemoryDocstore. Persisted via Memory._save_db().
No sidecar files required.
"""

import json
import os
import re
from datetime import datetime, timezone
from typing import Any

from agent import LoopData
from helpers.extension import Extension
from plugins._memory.helpers.memory import Memory

# R2 (memory lifecycle design, Opus 2026-09-23, A19): the source of a memory saved through the
# memory_save tool is decided by structure in helpers/memory_source.py, shared with _52 and
# _53. If the helper cannot load, _detect_source keeps its previous rules.
_EXOCORTEX_HELPERS = "/a0/usr/plugins/_exocortex/helpers"
if _EXOCORTEX_HELPERS not in __import__("sys").path:
    __import__("sys").path.insert(0, _EXOCORTEX_HELPERS)
try:
    import memory_source as _ms
except Exception:  # pragma: no cover - helper missing
    _ms = None

# R1 (memory lifecycle design, Opus 2026-09-23, A18): memories that name the same subject key
# are the same fact; one stands and the rest point to it (helpers/memory_supersede.py). If the
# helper cannot load, the keyed pass is skipped and this file behaves as before.
try:
    import memory_supersede as _msup
except Exception:  # pragma: no cover - helper missing
    _msup = None

# R3 (memory lifecycle design, Opus 2026-09-23): a memory this file classifies gets `observed_at`
# from its own save time, and a keyed memory without a volatility class gets its key's default
# (helpers/memory_temporal.py). If the helper cannot load, neither is written.
try:
    import memory_temporal as _mt
except Exception:  # pragma: no cover - helper missing
    _mt = None

# Tier 1 provenance (Opus, 2026-09-04 and 2026-09-27): which chat and which models wrote each
# memory, recorded in a sidecar the agent never reads (helpers/memory_provenance.py). If the
# helper cannot load, nothing is stamped and this file behaves as before.
try:
    import memory_provenance as _mp
except Exception:  # pragma: no cover - helper missing
    _mp = None

# ── Configuration ────────────────────────────────────────────────────────────

CONFIG_PATH = "/a0/usr/memory/classification_config.json"

DEFAULT_CONFIG = {
    "load_bearing_keywords": [
        "must", "always", "never", "requirement", "constraint",
        "critical", "essential", "mandatory", "do not", "required",
    ],
    "relational_defining_keywords": [
        "trust", "relationship", "partner", "collaboration", "together",
        "our work", "you and i", "you said", "i told you", "we agreed",
        "you prefer", "you like", "you dislike", "your style", "you always",
        "you never", "you tend to", "how you work", "the way you",
        "you feel", "you think", "you believe", "important to you",
    ],
    "collaboration_history_keywords": [
        "last session", "last time", "previously", "in the past",
        "we built", "we designed", "we deployed", "we discussed",
        "remember when", "that thing we", "as we established",
        "continuing from", "from our work on",
    ],
    "archival_threshold_cycles": 50,
    "deprecation_retention_cycles": 100,
    "max_injected_memories": 8,
    "maintenance_interval_loops": 25,
    "conflict_top_k": 5,
    "enable_purge": False,
}

# ── Agent attribute keys ─────────────────────────────────────────────────────

HEALTH_KEY = "_memory_health"
CONFLICT_LOG_KEY = "_memory_conflict_log"
MAINTENANCE_COUNTER_KEY = "_memory_maintenance_counter"

# ── Metadata keys stored on Document.metadata ────────────────────────────────

CLS_KEY = "classification"
LIN_KEY = "lineage"

# ── Regex patterns for conflict detection ────────────────────────────────────

# Entity-value extraction: "uses Python 3.11", "Python version 3.11"
_RE_USES_VERSION = re.compile(
    r'(?:uses?|using|runs?|running)\s+([\w\-]+(?:\s+[\w\-]+)?)\s+'
    r'(?:version\s+)?v?(\d+(?:\.\d+)*)',
    re.I,
)
_RE_NAME_VERSION = re.compile(
    r'([\w\-]+)\s+(?:version|v)\s*(\d+(?:\.\d+)*)',
    re.I,
)
_RE_IS_VALUE = re.compile(
    r'(?:the\s+)?([\w\-]+)\s+(?:is|are|was|uses?)\s+([\w\-./]+)',
    re.I,
)

# Negation patterns: "does not use X" vs "uses X"
_NEGATION_PAIRS = [
    (re.compile(r"\bdoes\s+not\s+use\s+([\w\-]+)", re.I), r"\buses?\s+{}"),
    # "is not X" is left out on purpose: in 62 of 64 live cases X was "a", "an" or "the".
    (re.compile(r"\bdon'?t\s+use\s+([\w\-]+)", re.I), r"\buses?\s+{}"),
    (re.compile(r"\bnot\s+using\s+([\w\-]+)", re.I), r"\busing\s+{}"),
    (re.compile(r"\bno\s+longer\s+uses?\s+([\w\-]+)", re.I), r"\buses?\s+{}"),
]

# Explicit correction: "actually, it's X", "no, the correct answer is Y"
_RE_CORRECTION = re.compile(
    r"(?:actually|no,?\s+(?:the\s+)?correct|correction|wrong|"
    r"not\s+\w+,?\s+but|I\s+meant|let\s+me\s+correct)",
    re.I,
)


def _provenance_pass(agent, all_docs: dict, newly_classified: list) -> dict:
    """Tier 1 provenance for memories nobody stamped at write time (helpers/memory_provenance.py).

    Two kinds, both recorded in the sidecar and never in the memory:
    - the memories this monologue newly classified (A0's memorizers and memory_save's fallback);
    - A0 consolidation REWRITES. They carry an older memory's classification, so they are never
      "newly classified", but their text and timestamp are new. So: any memory not yet in the
      sidecar whose timestamp is at or after the ledger's first event.
    Returns {attribution: count}. Never raises.
    """
    tiers = {}
    try:
        pcfg = _mp.cfg()
        if not pcfg.get("enabled", True):
            return tiers
        entries = _mp.read_ledger()
        stamped = _mp.stamped_ids()
        since = min((e["_t"] for e in entries), default=None)
        fresh = {doc_id for doc_id, _ in newly_classified}
        todo = [(doc_id, doc) for doc_id, doc in newly_classified if doc_id not in stamped]
        if since is not None:
            for doc_id, doc in all_docs.items():
                if doc_id in fresh or doc_id in stamped:
                    continue
                t = _mp.doc_time(getattr(doc, "metadata", None) or {})
                if t is not None and t >= since:
                    todo.append((doc_id, doc))
        if not todo:
            return tiers
        cur = _mp.current(agent)
        window = int(pcfg.get("window_s", _mp.DEFAULT_WINDOW_S))
        for doc_id, doc in todo:
            meta = getattr(doc, "metadata", None) or {}
            fields = _mp.attribute(meta, entries, cur, window)
            if doc_id not in fresh and meta.get("consolidation_action"):
                fields["created_by"] = "consolidation"
            if _mp.record(doc_id, fields):
                tiers[fields["attribution"]] = tiers.get(fields["attribution"], 0) + 1
        if tiers:
            print("[MEM-PROV] stamped %d unowned (%d rewrites): %s" % (
                sum(tiers.values()), sum(1 for d, _ in todo if d not in fresh),
                ", ".join("%s=%d" % kv for kv in sorted(tiers.items()))), flush=True)
    except Exception as e:
        print(f"[MEM-PROV] provenance pass skipped — {type(e).__name__}: {str(e)[:80]}", flush=True)
    return tiers


class MemoryClassifier(Extension):
    """Classifies memories on four axes with deterministic conflict resolution."""

    async def execute(self, loop_data: LoopData = LoopData(), **kwargs) -> Any:
        try:
            config = _load_config()
            db = await Memory.get(self.agent)
            if not db or not db.db:
                return

            all_docs = db.db.get_all_docs()
            if not all_docs:
                return

            # Extract user message for source detection
            user_msg = _extract_user_message(self.agent, loop_data)

            # Current role and BST domain for lineage
            role_id = None
            bst_domain = ""
            try:
                role = getattr(self.agent, "_org_active_role", None)
                if role:
                    role_id = role.get("role_id")
            except Exception:
                pass
            try:
                store = getattr(self.agent, "_bst_store", {})
                belief = store.get("__bst_belief_state__", {})
                bst_domain = belief.get("domain", "")
            except Exception:
                pass

            maint_cycle = getattr(self.agent, MAINTENANCE_COUNTER_KEY, 0)

            # ── Phase 1: Classify untagged memories ──────────────────────
            # Read loop state once; passed to _classify for loop_period tagging
            agent_is_looping = bool(self.agent.get_data("_loop_active"))
            # R2: this exchange's non-memory tool results, read once (helpers/memory_source.py)
            tool_texts = _ms.tool_returns(self.agent) if _ms else []

            newly_classified = []
            for doc_id, doc in all_docs.items():
                if not hasattr(doc, "metadata"):
                    continue
                if CLS_KEY in doc.metadata:
                    continue  # Already classified

                doc.metadata[CLS_KEY] = _classify(
                    doc, user_msg, config, agent_is_looping,
                    agent=self.agent, tool_texts=tool_texts,
                )
                doc.metadata[LIN_KEY] = _new_lineage(
                    role_id, bst_domain, maint_cycle,
                )
                if _mt is not None and not doc.metadata.get("observed_at"):
                    doc.metadata["observed_at"] = _mt.observed_at_for(doc, datetime.now(timezone.utc))
                newly_classified.append((doc_id, doc))

                # Staging buffer: record write for potential surgery rollback
                try:
                    staging = self.agent.get_data("_memory_staging_buffer") or []
                    staging.append({
                        "turn_idx": maint_cycle,
                        "store": "faiss",
                        "doc_id": doc_id,
                        "area": doc.metadata.get("area", ""),
                        "written_at": datetime.now(timezone.utc).isoformat(),
                    })
                    self.agent.set_data("_memory_staging_buffer", staging)
                except Exception:
                    pass

            # ── Tier 1 provenance: stamp what this monologue first saw ────────
            # A0's memorizers, consolidation and memory_save write without our stamp; the ledger
            # names the chat that wrote each one (helpers/memory_provenance.py). A memory already
            # in the sidecar (memory_save's exact stamp) is skipped there, never stamped twice.
            if _mp is not None:
                _provenance_pass(self.agent, all_docs, newly_classified)

            # ── Phase 2: Conflict resolution ─────────────────────────────
            conflict_count = 0
            for doc_id, doc in newly_classified:
                conflicts = await _detect_conflicts(
                    db, doc, doc_id, all_docs, config
                )
                for loser_id, winner_id in conflicts:
                    _resolve_conflict(all_docs, loser_id, winner_id)
                    conflict_count += 1

            # ── Phase 2b: Keyed supersession (R1, A18) ────────────────────
            # Found by KEY, not similarity: A13's "list_collections returned 526 books" and an
            # agent's "the library seems down" share little wording and one subject. Runs over
            # the whole store every pass, because A13's memories arrive already classified and
            # never enter Phase 1. Idempotent: a second pass changes nothing.
            # R3: a keyed memory without a volatility class takes its key's default first, so the
            # stale frame at recall can read it. Idempotent like the pass below.
            vol_set = []
            if _mt is not None:
                try:
                    vol_set = _mt.ensure_volatility(all_docs)
                except Exception as e:
                    print(f"[MEM-VOLATILITY] skipped — {type(e).__name__}: {e}", flush=True)
                    vol_set = []
            if vol_set:
                print("[MEM-VOLATILITY] set on %d keyed memories" % len(vol_set), flush=True)

            keyed = []
            if _msup is not None:
                try:
                    keyed = _msup.supersede_by_key(all_docs, datetime.now(timezone.utc))
                except Exception as e:
                    print(f"[MEM-KEYED] skipped — {type(e).__name__}: {e}", flush=True)
                    keyed = []
            if keyed:
                shown = "; ".join(f"{l}->{w} ({k})" for l, w, k in keyed[:10])
                more = " (first 10 of %d shown)" % len(keyed) if len(keyed) > 10 else ""
                print("[MEM-KEYED] superseded %d%s: %s" % (len(keyed), more, shown), flush=True)

            # ── Phase 3: Persist changes ─────────────────────────────────
            if newly_classified or keyed or vol_set:
                try:
                    db._save_db()
                except Exception:
                    pass  # Will persist on next natural Memory save

                self.agent.context.log.log(
                    type="info",
                    content=(
                        f"[MEM-CLASS] Classified {len(newly_classified)} memories, "
                        f"resolved {conflict_count} conflicts, "
                        f"superseded {len(keyed)} by subject key, "
                        f"set volatility on {len(vol_set)}"
                    ),
                )

            # ── Phase 4: Periodic maintenance ────────────────────────────
            counter = getattr(self.agent, MAINTENANCE_COUNTER_KEY, 0) + 1
            setattr(self.agent, MAINTENANCE_COUNTER_KEY, counter)

            interval = config.get("maintenance_interval_loops", 25)
            if interval > 0 and counter % interval == 0:
                changed = _run_maintenance(all_docs, config, counter)
                if changed:
                    try:
                        db._save_db()
                    except Exception:
                        pass

            # ── Phase 5: Update health stats ─────────────────────────────
            _update_health_stats(self.agent, all_docs, conflict_count)

            # ── Phase 6: Update conflict log ─────────────────────────────
            if conflict_count > 0:
                _append_conflict_log(self.agent, newly_classified)

        except Exception as e:
            try:
                self.agent.context.log.log(
                    type="warning",
                    content=f"[MEM-CLASS] Error (passthrough): {e}",
                )
            except Exception:
                pass


# ── User message extraction ──────────────────────────────────────────────────

def _extract_user_message(agent, loop_data) -> str:
    """Get user message text for source detection."""
    # Try loop_data first
    if loop_data and hasattr(loop_data, "user_message") and loop_data.user_message:
        try:
            if hasattr(loop_data.user_message, "output_text"):
                return loop_data.user_message.output_text()
            return str(loop_data.user_message)
        except Exception:
            pass

    # Fall back to most recent user message from history
    try:
        history = getattr(agent, "history", None) or []
        for msg in reversed(history):
            if isinstance(msg, dict) and msg.get("role") == "user":
                content = msg.get("content", "")
                if isinstance(content, str):
                    return content
                if isinstance(content, list):
                    return " ".join(
                        p.get("text", "") if isinstance(p, dict) else str(p)
                        for p in content
                    )
    except Exception:
        pass

    return ""


# ── Five-Axis Classification ────────────────────────────────────────────────

def _classify(doc, user_msg: str, config: dict,
              agent_is_looping: bool = False, agent=None, tool_texts=()) -> dict:
    """Deterministic classification on five axes."""
    text = getattr(doc, "page_content", "")
    area = doc.metadata.get("area", "")

    source, source_rule = _detect_source_rule(text, area, user_msg, agent=agent, tool_texts=tool_texts)
    validity = "confirmed" if source == "user_asserted" else "inferred"
    utility = _detect_utility(text, config)
    relevance = "active"
    relational_salience = _detect_relational_salience(text, config)

    # ── Loop-period gate ─────────────────────────────────────────────────────
    # Tag tactical agent-inferred memories written during a loop as loop_period.
    # Suppressed at retrieval (prevents Einstellung re-injection) but preserved
    # for audit and sleep-consolidation adjudication.
    # load_bearing and relational anchors survive regardless.
    if (agent_is_looping
            and source not in ("user_asserted", "external_retrieved")
            and utility != "load_bearing"
            and relational_salience not in ("relationship_defining",
                                            "collaboration_history")):
        validity = "loop_period"

    return {
        "validity": validity,
        "relevance": relevance,
        "utility": utility,
        "source": source,
        **({"source_rule": source_rule} if source_rule else {}),
        "relational_salience": relational_salience,
    }


def _detect_source_rule(text: str, area: str, user_msg: str, agent=None, tool_texts=()):
    """(source, rule). GT-2a (2026-09-25): the rule is the derivation marker, stored as
    classification.source_rule; the recall frame shows a source only when it is present. None
    when the source did not come from derive_source_rule: the fallback heuristics in
    _detect_source, or a cached memory_source from before the marker (until a container restart).
    """
    if _ms is not None and agent is not None:
        _derive = getattr(_ms, "derive_source_rule", None)
        if _derive is not None:
            return _derive(agent, text, user_msg=user_msg, tool_texts=tool_texts, area=area)
    return _detect_source(text, area, user_msg, agent=agent, tool_texts=tool_texts), None


def _detect_source(text: str, area: str, user_msg: str, agent=None, tool_texts=()) -> str:
    """Detect memory source.

    R2 (A19): with the agent in hand, structure decides, in helpers/memory_source.py. In an
    idle cycle `user_msg` is the daemon's activation prompt, so the overlap rule below would
    credit the prompt as the user's word; and a URL is not a tool return. The rules below are
    kept as the fallback when the helper cannot load.
    """
    if _ms is not None and agent is not None:
        return _ms.derive_source(agent, text, user_msg=user_msg, tool_texts=tool_texts, area=area)

    # Solutions are always agent-inferred
    if area == "solutions":
        return "agent_inferred"

    # Check for external data markers (URLs + timestamps)
    if (re.search(r"https?://\S+", text)
            and re.search(r"\d{4}-\d{2}-\d{2}", text)):
        return "external_retrieved"

    # Check content overlap with user message
    if user_msg and _text_overlaps(text, user_msg):
        return "user_asserted"

    return "agent_inferred"


def _text_overlaps(memory_text: str, user_msg: str) -> bool:
    """Check if memory text substantially overlaps with user message."""
    if not memory_text or not user_msg:
        return False

    mem = memory_text.lower().strip()
    msg = user_msg.lower().strip()

    # Direct substring match
    if len(mem) > 10 and mem in msg:
        return True

    # Word overlap ratio
    mem_words = set(mem.split())
    msg_words = set(msg.split())
    if not mem_words or not msg_words:
        return False

    overlap = len(mem_words & msg_words)
    smaller = min(len(mem_words), len(msg_words))
    return smaller > 0 and (overlap / smaller) >= 0.6


def _detect_utility(text: str, config: dict) -> str:
    """Detect utility class from keyword signals."""
    keywords = config.get("load_bearing_keywords", [])
    text_lower = text.lower()

    for keyword in keywords:
        if keyword.lower() in text_lower:
            return "load_bearing"

    return "tactical"


def _detect_relational_salience(text: str, config: dict) -> str:
    """
    Classify relational salience of a memory (5th axis).

    relationship_defining  — captures operator preferences, trust signals,
                             and interaction patterns. Never auto-archived.
    collaboration_history  — references to prior joint work, decisions made
                             together. Long half-life in temporal decay.
    task_transient         — default; purely task-scoped content with no
                             relational dimension.

    Grounded in HRI literature: Leite et al. (2011), Ligthart et al. (2022)
    — continuity (event tracking) outperforms preference tracking for
    long-term relationship quality.
    """
    text_lower = text.lower()

    defining_keywords = config.get("relational_defining_keywords", [])
    for kw in defining_keywords:
        if kw.lower() in text_lower:
            return "relationship_defining"

    history_keywords = config.get("collaboration_history_keywords", [])
    for kw in history_keywords:
        if kw.lower() in text_lower:
            return "collaboration_history"

    return "task_transient"


# ── Lineage ──────────────────────────────────────────────────────────────────

def _new_lineage(role_id: str | None, bst_domain: str = "",
                  maintenance_cycle: int = 0) -> dict:
    """Build initial lineage metadata."""
    return {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "created_by_role": role_id,
        "bst_domain": bst_domain,
        "classified_at_cycle": maintenance_cycle,
        "supersedes": None,
        "superseded_by": None,
        "access_count": 0,
        "last_accessed": None,
    }


# ── Conflict Detection ──────────────────────────────────────────────────────

async def _detect_conflicts(db, new_doc, new_doc_id, all_docs, config):
    """Find contradictions between new memory and existing ones.

    Keyed memories are out of scope here (A18). Their supersession is Phase 2b's, by key, and
    these text heuristics deprecate whole memories on any matching clause: on 2026-09-23, 6 of
    the 18 deprecated library memories had been retired by memories that were not about the
    library at all. So a keyed memory neither retires nor is retired by this path.
    """
    conflicts = []
    if (getattr(new_doc, "metadata", None) or {}).get("subject_key"):
        return conflicts
    top_k = config.get("conflict_top_k", 5)

    new_text = getattr(new_doc, "page_content", "")
    if not new_text or len(new_text) < 10:
        return conflicts

    # Similarity search for candidates
    try:
        results = await db.search_similarity_threshold(
            query=new_text,
            limit=top_k + 1,
            threshold=0.5,
        )
    except Exception:
        return conflicts

    for item in results:
        sim_doc, score = item if isinstance(item, tuple) else (item, 1.0)

        sim_id = sim_doc.metadata.get("id", "")
        new_id = new_doc.metadata.get("id", "")
        if sim_id == new_id:
            continue  # Skip self

        # Skip chunks from the same source document.
        # Knowledge base imports chunk documents into multiple FAISS entries.
        # Different chunks from the same file are NOT contradictions — they are
        # complementary parts of the same text. Without this guard, the conflict
        # resolver treats chunk pairs as contradictions and cascades false
        # deprecation through the knowledge base.
        new_source = (
            new_doc.metadata.get("source_file")
            or new_doc.metadata.get("source_path")
            or new_doc.metadata.get("source")
        )
        sim_source = (
            sim_doc.metadata.get("source_file")
            or sim_doc.metadata.get("source_path")
            or sim_doc.metadata.get("source")
        )
        if new_source and sim_source and new_source == sim_source:
            continue  # Same document, different chunks — not a conflict

        # Skip already deprecated
        sim_cls = sim_doc.metadata.get(CLS_KEY, {})
        if sim_cls.get("validity") == "deprecated":
            continue

        # Keyed memories are Phase 2b's (A18): never retired by these heuristics.
        if sim_doc.metadata.get("subject_key"):
            continue

        sim_text = getattr(sim_doc, "page_content", "")
        by_user = (new_doc.metadata.get(CLS_KEY) or {}).get("source") == "user_asserted"
        if not _is_contradiction(new_text, sim_text, by_user):
            continue

        # Determine winner
        new_cls = new_doc.metadata.get(CLS_KEY, {})
        loser_id = _pick_loser(
            new_id, new_cls, new_doc.metadata,
            sim_id, sim_cls, sim_doc.metadata,
        )
        winner_id = sim_id if loser_id == new_id else new_id
        conflicts.append((loser_id, winner_id))

    return conflicts


def _is_contradiction(text_a: str, text_b: str, a_by_user: bool = False) -> bool:
    """Deterministic contradiction detection via heuristics.

    The correction words count only when the user wrote text_a, as MEMORY_CLASSIFICATION_SPEC_L3
    says ("If user says ..."). Applied to the agent's own notes they retired 397 memories between
    2026-12-10 and 12-23: her notes say "wrong" or "actually" about their subject, and the rule
    fired on 31% of random pairs.
    """
    a = text_a.lower()
    b = text_b.lower()

    # 1. Explicit correction BY THE USER + topic overlap
    if a_by_user and _RE_CORRECTION.search(a):
        a_words = set(a.split())
        b_words = set(b.split())
        if len(a_words & b_words) >= 3:
            return True

    # 2. Entity-value divergence
    a_entities = _extract_entity_values(a)
    b_entities = _extract_entity_values(b)
    for entity in a_entities:
        if entity in b_entities and a_entities[entity] != b_entities[entity]:
            return True

    # 3. Negation detection
    for neg_re, pos_template in _NEGATION_PAIRS:
        match_a = neg_re.search(a)
        if match_a:
            target = match_a.group(1)
            pos_re = re.compile(pos_template.format(re.escape(target)), re.I)
            if pos_re.search(b):
                return True

        match_b = neg_re.search(b)
        if match_b:
            target = match_b.group(1)
            pos_re = re.compile(pos_template.format(re.escape(target)), re.I)
            if pos_re.search(a):
                return True

    return False


def _extract_entity_values(text: str) -> dict:
    """Extract entity-value pairs from text for divergence checking."""
    entities = {}

    for match in _RE_USES_VERSION.finditer(text):
        entities[match.group(1).strip().lower()] = match.group(2)

    for match in _RE_NAME_VERSION.finditer(text):
        key = match.group(1).strip().lower()
        if key not in entities:
            entities[key] = match.group(2)

    return entities


# ── Conflict Resolution ─────────────────────────────────────────────────────

_SOURCE_RANK = {
    "user_asserted": 3,
    "external_retrieved": 2,
    "agent_inferred": 1,
    "bookshelf_document": 0,
}
_VALIDITY_RANK = {"confirmed": 2, "inferred": 1, "deprecated": 0}
_UTILITY_RANK = {"load_bearing": 2, "tactical": 1, "archived": 0}


def _pick_loser(id_a, cls_a, meta_a, id_b, cls_b, meta_b) -> str:
    """Determine which memory loses. Returns loser's ID."""
    # Rule 1: user_asserted ALWAYS wins
    ra = _SOURCE_RANK.get(cls_a.get("source", ""), 0)
    rb = _SOURCE_RANK.get(cls_b.get("source", ""), 0)
    if ra != rb:
        return id_b if ra > rb else id_a

    # Rule 2: confirmed > inferred
    va = _VALIDITY_RANK.get(cls_a.get("validity", ""), 0)
    vb = _VALIDITY_RANK.get(cls_b.get("validity", ""), 0)
    if va != vb:
        return id_b if va > vb else id_a

    # Rule 3: utility class
    ua = _UTILITY_RANK.get(cls_a.get("utility", ""), 0)
    ub = _UTILITY_RANK.get(cls_b.get("utility", ""), 0)
    if ua != ub:
        return id_b if ua > ub else id_a

    # Rule 4: recency tiebreaker — newer wins, older loses
    ts_a = meta_a.get("timestamp", "")
    ts_b = meta_b.get("timestamp", "")
    if ts_a >= ts_b:
        return id_b  # A is newer or same → B loses
    return id_a  # B is strictly newer → A loses


def _resolve_conflict(all_docs: dict, loser_id: str, winner_id: str):
    """Mark loser as deprecated with cross-references."""
    loser = all_docs.get(loser_id)
    winner = all_docs.get(winner_id)

    if loser and hasattr(loser, "metadata"):
        if CLS_KEY not in loser.metadata:
            loser.metadata[CLS_KEY] = {}
        loser.metadata[CLS_KEY]["validity"] = "deprecated"

        if LIN_KEY not in loser.metadata:
            loser.metadata[LIN_KEY] = _new_lineage(None)
        loser.metadata[LIN_KEY]["superseded_by"] = winner_id
        loser.metadata[LIN_KEY]["deprecated_reason"] = "contradiction"

    if winner and hasattr(winner, "metadata"):
        if LIN_KEY not in winner.metadata:
            winner.metadata[LIN_KEY] = _new_lineage(None)
        winner.metadata[LIN_KEY]["supersedes"] = loser_id


# ── Maintenance ──────────────────────────────────────────────────────────────

def _run_maintenance(all_docs: dict, config: dict,
                     current_cycle: int = 0) -> bool:
    """Periodic archival promotion/demotion. Returns True if any changes."""
    changed = False
    archival_threshold = config.get("archival_threshold_cycles", 50)

    for doc_id, doc in list(all_docs.items()):
        if not hasattr(doc, "metadata"):
            continue

        cls = doc.metadata.get(CLS_KEY)
        lin = doc.metadata.get(LIN_KEY)
        if not cls or not lin:
            continue

        validity = cls.get("validity", "inferred")
        utility = cls.get("utility", "tactical")
        access_count = lin.get("access_count", 0)
        classified_at = lin.get("classified_at_cycle", 0)

        if validity == "deprecated":
            continue

        # Tactical → archived if never accessed AND old enough
        cycles_elapsed = current_cycle - classified_at
        if (utility == "tactical" and access_count == 0
                and cycles_elapsed >= archival_threshold):
            cls["utility"] = "archived"
            changed = True

        # Archived → tactical if accessed 3+ times
        elif utility == "archived" and access_count >= 3:
            cls["utility"] = "tactical"
            # Reset cycle so it gets another chance
            lin["classified_at_cycle"] = current_cycle
            lin["access_count"] = 0
            changed = True

    return changed


# ── Health Statistics ────────────────────────────────────────────────────────

def _update_health_stats(agent, all_docs: dict, new_conflicts: int):
    """Update memory health statistics for SALUTE integration."""
    stats = {
        "total_memories": 0,
        "by_validity": {"confirmed": 0, "inferred": 0, "deprecated": 0},
        "by_utility": {"load_bearing": 0, "tactical": 0, "archived": 0},
        "by_source": {
            "user_asserted": 0,
            "agent_inferred": 0,
            "external_retrieved": 0,
        },
        "by_relational_salience": {
            "relationship_defining": 0,
            "collaboration_history": 0,
            "task_transient": 0,
        },
        "conflicts_resolved_this_session": 0,
        "last_classification_run": datetime.now(timezone.utc).isoformat(),
    }

    # Carry forward session conflict count
    prev = getattr(agent, HEALTH_KEY, None)
    if prev:
        stats["conflicts_resolved_this_session"] = (
            prev.get("conflicts_resolved_this_session", 0) + new_conflicts
        )
    else:
        stats["conflicts_resolved_this_session"] = new_conflicts

    for doc_id, doc in all_docs.items():
        if not hasattr(doc, "metadata"):
            continue
        cls = doc.metadata.get(CLS_KEY)
        if not cls:
            continue

        stats["total_memories"] += 1

        v = cls.get("validity", "inferred")
        if v in stats["by_validity"]:
            stats["by_validity"][v] += 1

        u = cls.get("utility", "tactical")
        if u in stats["by_utility"]:
            stats["by_utility"][u] += 1

        s = cls.get("source", "agent_inferred")
        if s in stats["by_source"]:
            stats["by_source"][s] += 1

        rs = cls.get("relational_salience", "task_transient")
        if rs in stats["by_relational_salience"]:
            stats["by_relational_salience"][rs] += 1

    setattr(agent, HEALTH_KEY, stats)


# ── Conflict Log ─────────────────────────────────────────────────────────────

def _append_conflict_log(agent, newly_classified):
    """Append resolved conflicts to the audit log (last 20)."""
    log = getattr(agent, CONFLICT_LOG_KEY, None) or []
    now = datetime.now(timezone.utc).isoformat()

    for doc_id, doc in newly_classified:
        lin = doc.metadata.get(LIN_KEY, {})
        supersedes = lin.get("supersedes")
        if supersedes:
            log.append({
                "timestamp": now,
                "winner_id": doc_id,
                "loser_id": supersedes,
            })

    setattr(agent, CONFLICT_LOG_KEY, log[-20:])


# ── Config Loading ───────────────────────────────────────────────────────────

def _load_config() -> dict:
    """Load classification config with defaults."""
    try:
        if os.path.isfile(CONFIG_PATH):
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                user_config = json.load(f)
            merged = dict(DEFAULT_CONFIG)
            merged.update(user_config)
            return merged
    except Exception:
        pass
    return dict(DEFAULT_CONFIG)
