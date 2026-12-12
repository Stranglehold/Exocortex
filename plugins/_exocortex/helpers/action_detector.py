"""
Action detector: what an ACTION cycle may run (2026-12-10)
==========================================================
Spec: Opus/design-notes/2026-12-10-cycle-pipeline-evolution.md §Phase 2 "Action detector (Fable correction)", with
Opus's rulings G1-G3 of 2026-12-10. Called by services/idle_watch.py when the rotation reaches an ACTION slot.

The model never judges whether anything is buildable. This file decides, mechanically.

CANDIDATE  a synthesis page (wiki/synthesis/*.md) that
             - has a "What would test it" section (the SYNTHESIZE template's refutation section: 77 of 80 pages on
               2026-12-10, as a `##`/`###` heading, numbered or not, or a bold line), and
             - has NO VERDICT yet: the first line of artifacts/<its stem>/VERDICT is not a verdict line (Fable's
               pipeline_measures M5 pattern: a line starting "Verdict" that carries SURVIVED, REFUTED or COULD NOT RUN
               in capitals; COULD NOT RUN is a verdict: the instrument was built and its run was blocked). The FILE is
               the authority, never the page text, which may quote another page's verdict (12-10 ruling), and
             - has been INVOLVED in fewer than SKIP_AFTER (2) completed ACTION fires.
           Memory is the point (Fable, 2026-12-10). A directory test alone has none: an honest empty close creates no
           directory, so the same pages would come back at every ACTION slot, which is the draft fall-through that put
           66 of 104 BUILDs on one page.
INVOLVED   (spec lines ~155-185, Fable's counting rule) N counts FIRES, not rows. In a completed fire:
             - she took a page (a `taken` row): that page is involved; the candidates she passed over are not (a page is
               not used up by being listed and ignored);
             - she took nothing (a `closed_empty` row, or no close row at all): EVERY page offered in that fire is
               involved; she read the excerpts and judged none runnable, which is a judgment on all of them.
           A dead cycle involves nothing (Opus 12-02: "a dead cycle is not evidence"). Offers do not expire.
GATE       at least one candidate. With none, the watcher fires BUILD in the ACTION slot and logs why.
OFFER      up to MAX_CANDIDATES (3), newest first by the date in the file name (not mtime: BUILD deepens synthesis
           pages), each with an excerpt of its section. Which one she runs is HER choice ("may, not shall").
RECORD     state/action_offers.jsonl, one row per fact, each with `kind`, `page_slug` (null when the row is about the
           fire, not a page), `cycle`, `context_id`, `at`:
             slot      (watcher, every ACTION slot) what fired (ACTION or BUILD), why, how many candidates; Fable's
                       per-slot measurement row
             offered   (watcher, one per candidate shown) with its rank
             taken     (cycle_close) the page she took: the stem of her --artifact-dir, checked to be a real page
             closed_with_verdict / closed_could_not_run / closed_no_verdict   (cycle_close, after a taken row)
             closed_empty   (cycle_close, page_slug null) nothing taken; `considered` lists what she says she read,
                       checked against this fire's offered rows
           record_fire() writes the watcher's rows; cycle_close.py writes the close rows in the same shape; load_offers()
           is the one reader.

No LLM calls. find() reads files only; record() appends one row.
"""
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone

WORKSPACE = "/a0/usr/workdir/workspace"
SYNTH_DIR = WORKSPACE + "/wiki/synthesis"
ARTIFACTS = WORKSPACE + "/artifacts"
ENDINGS = WORKSPACE + "/office/cycle_endings.jsonl"
STATE = "/a0/usr/plugins/_exocortex/state"
OFFERS = STATE + "/action_offers.jsonl"
MAX_CANDIDATES = 3
SKIP_AFTER = 2
EXCERPT = 600

_START = re.compile(r"^\s*(#{1,4}\s*|\*\*\s*)(?:\d+[.)]\s*)?what would test it\b", re.I)
_HEADING = re.compile(r"^\s*(#{1,6})\s+\S")
# the template's sibling sections, for a section that STARTS as a bold line (bold lines inside a section are content)
_BOLD_SIBLING = re.compile(r"^\s*\*\*\s*(?:\d+[.)]\s*)?(?:actionable items|the connection|builds_on|what would test it)",
                           re.I)
_DATE = re.compile(r"^(20\d\d-\d\d-\d\d)[_-]")
# Fable's pipeline_measures.py M5 pattern, verbatim (cycle_close.py's gate uses the same one).
VERDICT_LINE = re.compile(r"(?m)^\W{0,6}[Vv]erdict\b[^\n]{0,80}?\b(SURVIVED|REFUTED|COULD NOT RUN)\b")


def section(text: str) -> str | None:
    """The body of the first "What would test it" section (its own line excluded), or None when there is none.
    A heading-started section runs to the next heading of the same or a higher level (its sub-headings and bold lines
    are content); a bold-started one runs to the next heading or the template's next bold section label."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        m = _START.match(line)
        if not m:
            continue
        level = m.group(1).count("#")
        body = []
        for nxt in lines[i + 1:]:
            h = _HEADING.match(nxt)
            if level and h and len(h.group(1)) <= level:
                break
            if not level and (h or _BOLD_SIBLING.match(nxt)):
                break
            body.append(nxt)
        return "\n".join(body).strip()
    return None


def _key(name: str):
    m = _DATE.match(name)
    return (m.group(1) if m else "0000-00-00", name)


def _jsonl(path: str):
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            if isinstance(ev, dict):
                yield ev


def completed_contexts(path: str = ENDINGS) -> set:
    """Context ids whose cycle ended with outcome `completed`, per idle_watch's ledger."""
    return {ev["context_id"] for ev in _jsonl(path)
            if ev.get("event") == "ended" and ev.get("outcome") == "completed" and ev.get("context_id")}


def load_offers(path: str = OFFERS, endings_path: str = ENDINGS) -> Counter:
    """Completed ACTION fires each page was INVOLVED in (see INVOLVED above), keyed by page stem."""
    done = completed_contexts(endings_path)
    fires = {}
    for ev in _jsonl(path):
        cid = ev.get("context_id")
        if not cid or cid not in done:
            continue
        f = fires.setdefault(cid, {"offered": set(), "taken": set(), "fired": None})
        kind, slug = ev.get("kind"), ev.get("page_slug")
        if kind == "slot":
            f["fired"] = ev.get("fired")
        elif kind == "offered" and slug:
            f["offered"].add(str(slug))
        elif kind == "taken" and slug:
            f["taken"].add(str(slug))
    involved = Counter()
    for f in fires.values():
        if f["fired"] != "ACTION":       # only the watcher's own slot row makes a fire an ACTION fire
            continue
        for slug in (f["taken"] or f["offered"]):
            involved[slug] += 1
    return involved


def verdict_of(page_text: str, artifact_dir: str) -> str | None:
    """The page's verdict: the first line of artifacts/<stem>/VERDICT, when it is a verdict line. ONLY the file
    (Fable's read and Opus's ruling, 2026-12-10): the page text is not consulted, because a synthesis written from a
    REFUTED seed quotes that verdict line, and a page-text search would then mark the NEW page as already tested and
    never offer it. The close gate reads the same file, so the detector and the gate agree on what "tested" means.
    page_text is kept in the signature for callers; it is deliberately unused."""
    vpath = os.path.join(artifact_dir, "VERDICT")
    if os.path.isfile(vpath):
        try:
            first = next((ln for ln in open(vpath, encoding="utf-8", errors="replace") if ln.strip()), "")
        except OSError:
            first = ""
        m = VERDICT_LINE.match(first)
        if m:
            return m.group(1)
    return None


def candidates(synth_dir: str = SYNTH_DIR, artifacts_dir: str = ARTIFACTS, offers_path: str = OFFERS,
               endings_path: str = ENDINGS, limit: int = MAX_CANDIDATES) -> dict:
    """{'candidates': [{page, stem, artifact_dir, excerpt, offers}], 'n_total', 'with_section', 'with_verdict',
    'skipped' (offered SKIP_AFTER+ times, no verdict), 'pages'}. Raises when the synthesis directory is absent (the
    caller fires BUILD and logs it)."""
    if not os.path.isdir(synth_dir):
        raise FileNotFoundError("synthesis directory not found: %s" % synth_dir)
    offers = load_offers(offers_path, endings_path)
    names = sorted((n for n in os.listdir(synth_dir) if n.lower().endswith(".md")), key=_key, reverse=True)
    out, with_section, with_verdict, skipped = [], 0, 0, 0
    for name in names:
        with open(os.path.join(synth_dir, name), encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        body = section(text)
        if body is None:
            continue
        with_section += 1
        stem = name[:-3]
        if verdict_of(text, os.path.join(artifacts_dir, stem)):
            with_verdict += 1
            continue
        if offers[stem] >= SKIP_AFTER:
            skipped += 1
            continue
        excerpt = re.sub(r"\s+", " ", body)
        if len(excerpt) > EXCERPT:
            excerpt = excerpt[:EXCERPT].rsplit(" ", 1)[0] + " …"
        out.append({"page": "wiki/synthesis/" + name, "stem": stem, "artifact_dir": "artifacts/" + stem,
                    "excerpt": excerpt, "offers": offers[stem]})
    return {"candidates": out[:limit], "n_total": len(out), "with_section": with_section,
            "with_verdict": with_verdict, "skipped": skipped, "pages": len(names)}


def render(found: dict) -> str:
    cands = found["candidates"]
    lines = ["[ACTION] %d synthesis page(s) have an untested \"What would test it\" section. Your candidates, newest "
             "first:" % found["n_total"]]
    for i, c in enumerate(cands, 1):
        lines.append("%d. %s" % (i, c["page"]))
        lines.append("   artifact dir: /a0/usr/workdir/workspace/%s/" % c["artifact_dir"])
        lines.append("   What would test it: %s" % (c["excerpt"] or "(section is empty)"))
    return "\n".join(lines)


def summary(found: dict) -> str:
    first = found["candidates"][0]["stem"] if found["candidates"] else None
    return ("candidates=%d offered=%d with_section=%d with_verdict=%d skipped=%d pages=%d first=%s"
            % (found["n_total"], len(found["candidates"]), found["with_section"], found["with_verdict"],
               found["skipped"], found["pages"], first))


def record_fire(path: str = OFFERS, cycle=None, context_id=None, fired=None, reason=None, found=None,
                profile=None, pos=None) -> None:
    """The watcher's rows for one ACTION slot, after the fire: one `slot` row, then one `offered` row per candidate
    shown (none when the slot fired BUILD)."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    found = found or {}
    base = {"cycle": cycle, "context_id": context_id, "at": now}
    rows = [{"kind": "slot", "page_slug": None, **base, "fired": fired, "reason": reason, "profile": profile,
             "pos": pos, "candidates": found.get("n_total"), "skipped": found.get("skipped")}]
    if fired == "ACTION":
        rows += [{"kind": "offered", "page_slug": c["stem"], **base, "rank": i}
                 for i, c in enumerate(found.get("candidates") or [], 1)]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
