"""
Queue detector: what a BUILD cycle works on (2026-12-02)
========================================================
Spec: Opus/design-notes/2026-12-02-build-saturation-fix.md (Opus; Jake's directive). Called from the idle_cycle API
`fire` action, so the finding is written INTO the BUILD activation message before the cycle starts. The model never
judges whether the wiki is "saturated": this file decides, mechanically, and the prompt says to work on what it says.

WHY (Kestrel/studies/2026-12-02-maintain-efficacy, BUILD audit 2026-12-02)
5 of 47 BUILDs deepened a page from 09-29 on (27 of 38 in early September). Her saturation check tested whether each
threads_candidates row's `source` exists on disk; `source` is the synthesis page that ASKED the question, so it always
exists and the check could never find work. Meanwhile 20 of 49 source syntheses (~53 questions) were cited by no wiki
content page, and index.md listed 17 DRAFT entries.

FALLBACK CHAIN (spec, Layer 1 and Layer 2)
  1. unanswered question  -> [QUEUE] with the FIRST unanswered question (file order; no prioritisation, by spec)
  2. else a DRAFT page    -> [QUEUE] with the FIRST DRAFT entry in wiki/index.md whose file exists and that has not
                             rotated out (DRAFTS ROTATE TOO, below)
  3. else                 -> [ANALYZE] (cross-cutting analysis of existing pages, spec text verbatim)

RULES (each one is tested in Kestrel/studies/2026-12-02-build-queue/test_queue_detector.py)
  - A question is UNANSWERED when no wiki CONTENT page cites its source synthesis by file stem. Content pages are
    wiki/**/*.md minus index.md and log.md (both list every page, so a mention there is not an answer), and minus the
    source page itself.
  - '_' and '-' are equivalent when matching a stem: one live row names `2026-09-21_entity-...md`, but the page on disk
    is `2026-09-21-entity-...md`.
  - Rows whose `source` does not name a .md file are skipped (two live rows say `source: "synth"`), as are rows with
    no question and lines that are not JSON. Identical question texts count once.
  - The answered test is per SOURCE, as specified: one page citing the source answers all of that source's rows.
    A later synthesis that cites an earlier one also counts as citing it. Both make the detector offer FEWER
    questions, never more.
  - No wiki directory, or no index.md when it is needed: raise. The caller fails open (message unchanged, error line
    in the log), and the prompt tells her that a missing injection is a system error.

SKIP AND ROTATE (Opus's ruling, 2026-12-02)
  A source offered SKIP_AFTER (2) times with no page citing it yet is skipped, and the next open question is offered.
  Two offers give her one retry; at 30-min cycles a third would cost hours on one stuck question. When every open
  question's source is skipped, the chain falls through to DRAFTs, then ANALYZE. Offers and skips are appended to
  state/queue_offers.jsonl by record(), which the fire handler calls; each skip is recorded (and logged) once, as data
  on which questions are too hard or malformed for her. A source that gets cited leaves the queue whatever its count.

OFFERS COUNT ONLY FOR COMPLETED CYCLES (Opus's ruling, 2026-12-02 ~20:3xZ, after #981 died)
  "A dead cycle is not evidence the question is too hard." Each offer row carries the cycle's context_id, and
  load_offers() counts it only if office/cycle_endings.jsonl (written by idle_watch when it resolves a cycle) shows an
  `ended` event for that context with outcome `completed`. A cycle that died, was reaped or is still running costs its
  question nothing. Offer rows without a context_id (the format before this change; #981's is the only one) never
  count. The log stays append-only: the outcome is read from the ledger instead of being written back.

ANSWERED IN PLACE (Opus's ruling, 2026-12-02 ~21:0xZ, option (a) with OR)
  #981 answered its question INSIDE the asking synthesis page; a self-citation is not a citation, so the question still
  read as open. A source is therefore answered if EITHER another content page cites it (above) OR a cycle that was
  offered it closed with pages_deepened >= 1 (cycle_close.py's verify gate counts real wiki writes). Her close row is
  matched by context_id; a row without one (a cycle idle_watch declared dead and a nudge then resumed: #981's row has
  context_id None) is matched through idle_watch's `fired` event for the same cycle number, and only if the row is
  timestamped after that fire, so a June row that reused the number cannot match.

DRAFTS ROTATE TOO (Opus's cleanup plan step 0, 2026-12-10; authorised by Jake, deployed on his word)
  The 12-02 spec offered "First: {draft_title}" with no skip, and deepening never clears a DRAFT mark, so once the
  questions ran out (12-06 23:25Z) every BUILD fall-through offered the same page: 66 of 104 BUILDs since #991 went to
  wiki/synthesis/2026-09-22_partition-saturation-diagnostic-cross-substrate.md, which grew from ~500 lines to 5,408
  (Kestrel/studies/2026-12-10-cleanup-inputs). The same rule as questions now applies to drafts, per PAGE: a draft
  offered SKIP_AFTER times in COMPLETED cycles rotates out and the next DRAFT line in index.md is offered. Each
  rotation is recorded once (`draft_skip`). Draft offers are their own events (`draft_offer`, keyed by `page`, never
  `stem`), so a page that is both a question source and a draft never spends one count on the other. When every
  draft has rotated out, the chain falls through to ANALYZE. Draft offers before this change were never recorded, so
  every draft starts at zero.
  Every offer row carries `kind` ("question" | "draft"), for Fable's pipeline_measures M1 (2026-12-10).

No LLM calls. find() reads files only; record() appends to the offers log.
"""
import hashlib
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone

WORKSPACE = "/a0/usr/workdir/workspace"
CANDIDATES = WORKSPACE + "/self-improvement/threads_candidates.jsonl"
WIKI = WORKSPACE + "/wiki"
INDEX = WIKI + "/index.md"
ENDINGS = WORKSPACE + "/office/cycle_endings.jsonl"
JOURNAL = WORKSPACE + "/self-improvement/journal.jsonl"
STATE = "/a0/usr/plugins/_exocortex/state"
OFFERS = STATE + "/queue_offers.jsonl"
SKIP_AFTER = 2
NON_CONTENT = {"index.md", "log.md"}

BUILD_HEADER = re.compile(r"^### Cycle Type: BUILD\b", re.M)
ANCHOR = "**Your task this cycle — BUILD:**"
_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+\.md)\)")

ANALYZE_TEXT = (
    "[ANALYZE] No open build queue. Deepen existing work:\n"
    "Pick 2-3 wiki pages from different domains that share an unstated connection.\n"
    "Read them. Write a cross-cutting analysis:\n"
    "  - What pattern connects them that neither page states?\n"
    "  - What would someone working in domain A learn from domain B's findings?\n"
    "  - What question does the connection raise that neither page asks?\n"
    "Add the analysis as a new section to the most relevant page, or as a new\n"
    "synthesis page if the connection spans 3+ domains.\n"
    "Cite the source pages."
)


def norm(text: str) -> str:
    return str(text).lower().replace("_", "-")


def stem_of(source) -> str | None:
    """Normalised file stem of a `source` value, or None when it does not name a .md file."""
    base = os.path.basename(str(source or "").strip())
    if not base.lower().endswith(".md") or len(base) <= 3:
        return None
    return norm(base[:-3])


def load_candidates(path: str = CANDIDATES) -> list:
    """Valid queue rows in file order. A missing file is an empty queue."""
    if not os.path.exists(path):
        return []
    rows = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if not isinstance(row, dict):
                continue
            question = str(row.get("question") or "").strip()
            stem = stem_of(row.get("source"))
            if question and stem:
                rows.append({**row, "question": question, "_stem": stem})
    return rows


def content_pages(wiki_dir: str = WIKI) -> dict:
    """{normalised page stem: [normalised text, ...]} for every content page under the wiki. Raises if absent."""
    if not os.path.isdir(wiki_dir):
        raise FileNotFoundError(f"wiki directory not found: {wiki_dir}")
    pages = {}
    for d, dirs, files in os.walk(wiki_dir):
        dirs[:] = sorted(x for x in dirs if not x.startswith("."))
        for name in sorted(files):
            if not name.lower().endswith(".md") or name.lower() in NON_CONTENT:
                continue
            with open(os.path.join(d, name), encoding="utf-8", errors="replace") as fh:
                pages.setdefault(norm(name[:-3]), []).append(norm(fh.read()))
    return pages


def unanswered(rows: list, pages: dict) -> list:
    """Rows whose source synthesis no other content page cites, deduplicated by question text, in file order."""
    cited = {}
    out, seen = [], set()
    for row in rows:
        stem = row["_stem"]
        if stem not in cited:
            cited[stem] = any(stem in text for page, texts in pages.items() if page != stem for text in texts)
        if cited[stem] or row["question"] in seen:
            continue
        seen.add(row["question"])
        out.append(row)
    return out


def drafts(index_path: str = INDEX, wiki_dir: str = WIKI) -> list:
    """[(title, path relative to the wiki)] for index.md lines marked **DRAFT** whose page exists; first link per
    line, deduplicated by path, in file order. Raises if index.md is absent."""
    out, seen = [], set()
    with open(index_path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if "**DRAFT**" not in line:
                continue
            m = _LINK.search(line)
            if not m:
                continue
            title, rel = m.group(1).strip(), m.group(2).strip().lstrip("./")
            if rel in seen or not os.path.isfile(os.path.join(wiki_dir, rel)):
                continue
            seen.add(rel)
            out.append((title, rel))
    return out


def completed_contexts(path: str = ENDINGS) -> set:
    """Context ids whose cycle ended with outcome `completed`, per idle_watch's ledger. A missing ledger is none."""
    done = set()
    if not os.path.exists(path):
        return done
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            if isinstance(ev, dict) and ev.get("event") == "ended" and ev.get("outcome") == "completed" \
                    and ev.get("context_id"):
                done.add(ev["context_id"])
    return done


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


def _when(value):
    """An ISO timestamp ('...Z' or '+00:00') as an aware datetime, or None."""
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def deepened_contexts(journal_path: str = JOURNAL, endings_path: str = ENDINGS) -> set:
    """Context ids of cycles whose cycle_close row reports pages_deepened >= 1. A row without a context_id is
    matched through idle_watch's `fired` event for its cycle number, if the row is timestamped after that fire."""
    fired = {}
    for ev in _jsonl(endings_path):
        if ev.get("event") == "fired" and ev.get("context_id") and _when(ev.get("at")):
            try:
                fired[int(ev.get("cycle"))] = (ev["context_id"], _when(ev["at"]))
            except (TypeError, ValueError):
                continue
    out = set()
    for row in _jsonl(journal_path):
        if row.get("type") != "cycle_close":
            continue
        try:
            if int(row.get("pages_deepened") or 0) < 1:
                continue
        except (TypeError, ValueError):
            continue
        cid = row.get("context_id")
        if not cid:
            try:
                f = fired.get(int(row.get("cycle_number")))
            except (TypeError, ValueError):
                f = None
            ts = _when(row.get("timestamp"))
            if f and ts and ts >= f[1]:
                cid = f[0]
        if cid:
            out.add(cid)
    return out


def offered_contexts(path: str = OFFERS) -> dict:
    """{source stem: set of context ids it was offered in}, from every offer row that carries a context id."""
    out = {}
    for ev in _jsonl(path):
        if ev.get("event") == "offer" and ev.get("stem") and ev.get("context_id"):
            out.setdefault(ev["stem"], set()).add(ev["context_id"])
    return out


def load_offers(path: str = OFFERS, endings_path: str = ENDINGS):
    """(offers per source stem that belong to COMPLETED cycles, stems already recorded as skipped)."""
    offers, skipped = Counter(), set()
    if not os.path.exists(path):
        return offers, skipped
    done = completed_contexts(endings_path)
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            if not isinstance(ev, dict) or not ev.get("stem"):
                continue
            if ev.get("event") == "offer" and ev.get("context_id") in done:
                offers[ev["stem"]] += 1
            elif ev.get("event") == "skip":
                skipped.add(ev["stem"])
    return offers, skipped


def load_draft_offers(path: str = OFFERS, endings_path: str = ENDINGS):
    """(offers per draft page that belong to COMPLETED cycles, pages already recorded as rotated out). The same
    counting rule as load_offers(), over the draft events only."""
    offers, skipped = Counter(), set()
    if not os.path.exists(path):
        return offers, skipped
    done = completed_contexts(endings_path)
    for ev in _jsonl(path):
        page = ev.get("page")
        if not page:
            continue
        if ev.get("event") == "draft_offer" and ev.get("context_id") in done:
            offers[page] += 1
        elif ev.get("event") == "draft_skip":
            skipped.add(page)
    return offers, skipped


def find(candidates_path: str = CANDIDATES, wiki_dir: str = WIKI, index_path: str = INDEX,
         offers_path: str = OFFERS, endings_path: str = ENDINGS, journal_path: str = JOURNAL) -> dict:
    open_rows = unanswered(load_candidates(candidates_path), content_pages(wiki_dir))
    worked = deepened_contexts(journal_path, endings_path)
    by_cycle = {stem for stem, cids in offered_contexts(offers_path).items() if cids & worked}
    answered_by_cycle = len({r["_stem"] for r in open_rows if r["_stem"] in by_cycle})
    open_rows = [r for r in open_rows if r["_stem"] not in by_cycle]
    offers, already = load_offers(offers_path, endings_path)
    offerable = [r for r in open_rows if offers[r["_stem"]] < SKIP_AFTER]
    stuck = {}
    for r in open_rows:
        if offers[r["_stem"]] >= SKIP_AFTER:
            stuck.setdefault(r["_stem"], r.get("source"))
    skips = {"skipped_sources": len(stuck), "answered_by_cycle": answered_by_cycle,
             "newly_skipped": [(stem, src, offers[stem]) for stem, src in stuck.items() if stem not in already]}
    if offerable:
        return {"kind": "question", "n": len(offerable), "first": offerable[0], **skips}
    pending = drafts(index_path, wiki_dir)
    d_offers, d_already = load_draft_offers(offers_path, endings_path)
    d_offerable = [d for d in pending if d_offers[d[1]] < SKIP_AFTER]
    d_stuck = [d for d in pending if d_offers[d[1]] >= SKIP_AFTER]
    skips["draft_skipped"] = len(d_stuck)
    skips["newly_skipped_drafts"] = [(rel, title, d_offers[rel]) for title, rel in d_stuck if rel not in d_already]
    if d_offerable:
        return {"kind": "draft", "n": len(d_offerable), "first": d_offerable[0], **skips}
    return {"kind": "analyze", "n": 0, "first": None, **skips}


def qid(stem: str, question: str) -> str:
    """Stable id for one queue question: the detector's own source normalisation (stem_of) plus the stripped question.
    No id field exists in the candidates file, so the id is derived; one duplicate question collapses to one id."""
    return hashlib.sha1(("%s\n%s" % (stem, question)).encode("utf-8")).hexdigest()[:12]


def snapshot(candidates_path: str = CANDIDATES, wiki_dir: str = WIKI, index_path: str = INDEX,
             offers_path: str = OFFERS, endings_path: str = ENDINGS, journal_path: str = JOURNAL) -> dict:
    """READ-ONLY: every queue row with the status find() derives for it, for the Office pane.

    The same functions as find(), in the same order, so the pane shows the detector's answer rather than a second
    opinion. Closure and skip are PER SOURCE (a synthesis answers its own questions together; a source offered
    SKIP_AFTER times in completed cycles is skipped with all its questions); ids are per question. Statuses:
      answered_citation  another content page cites the source
      duplicate          the same question appeared earlier in the file (find() offers it once)
      answered_cycle     an offered cycle for this source closed with pages_deepened >= 1
      skipped            offered SKIP_AFTER or more times in completed cycles, unanswered
      open               offerable; `next` marks the one find() will offer at the next BUILD fire
    """
    rows = load_candidates(candidates_path)
    pages = content_pages(wiki_dir)
    cited = {}
    for stem in {r["_stem"] for r in rows}:
        cited[stem] = any(stem in text for page, texts in pages.items() if page != stem for text in texts)
    worked = deepened_contexts(journal_path, endings_path)
    by_cycle = {stem for stem, cids in offered_contexts(offers_path).items() if cids & worked}
    offers, _already = load_offers(offers_path, endings_path)
    finding = find(candidates_path, wiki_dir, index_path, offers_path, endings_path, journal_path)
    nxt = finding["first"] if finding["kind"] == "question" else None
    next_id = qid(nxt["_stem"], nxt["question"]) if nxt else None
    out, seen, ids = [], set(), set()
    for r in rows:
        stem, q = r["_stem"], r["question"]
        i = qid(stem, q)
        if i in ids:
            status = "duplicate"  # display only: the same source+question again (find() never offers it twice)
        elif cited[stem]:
            status = "answered_citation"
        elif q in seen:
            status = "duplicate"
        else:
            seen.add(q)
            if stem in by_cycle:
                status = "answered_cycle"
            elif offers[stem] >= SKIP_AFTER:
                status = "skipped"
            else:
                status = "open"
        ids.add(i)
        out.append({"id": i, "question": q, "source": r.get("source"), "stem": stem, "status": status,
                    "offers": offers[stem], "next": i == next_id})
    return {"rows": out, "kind": finding["kind"], "next_id": next_id, "skip_after": SKIP_AFTER,
            "unit": "source", "n_open": sum(1 for x in out if x["status"] == "open")}


def record(finding: dict, path: str = OFFERS, context_id: str | None = None) -> None:
    """Append this fire's skips (each source once) and its offer, stamped with the cycle's context id, to the log."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    events = [{"event": "skip", "at": now, "stem": stem, "source": src, "offers": n}
              for stem, src, n in finding.get("newly_skipped", [])]
    events += [{"event": "draft_skip", "at": now, "page": rel, "title": title, "offers": n}
               for rel, title, n in finding.get("newly_skipped_drafts", [])]
    if finding["kind"] == "question":
        first = finding["first"]
        events.append({"event": "offer", "kind": "question", "at": now, "context_id": context_id,
                       "stem": first["_stem"], "source": first.get("source"), "question": first["question"]})
    elif finding["kind"] == "draft":
        title, rel = finding["first"]
        events.append({"event": "draft_offer", "kind": "draft", "at": now, "context_id": context_id, "page": rel,
                       "title": title})
    if not events:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        for ev in events:
            fh.write(json.dumps(ev) + "\n")


def render(finding: dict) -> str:
    kind, n, first = finding["kind"], finding["n"], finding["first"]
    if kind == "question":
        lines = [f"[QUEUE] {n} unanswered questions. First:",
                 f"Source: {first.get('source')}",
                 f"Question: {first['question']}"]
        builds_on = first.get("builds_on") or []
        if isinstance(builds_on, str):
            builds_on = [builds_on]
        if builds_on:
            lines.append("Builds on: " + ", ".join(str(b) for b in builds_on))
        lines.append("Work on this question. Cite the source synthesis and its builds_on paths in the page that "
                     "answers it: that citation is how the queue detector sees the question as answered.")
        return "\n".join(lines)
    if kind == "draft":
        title, rel = first
        return (f"[QUEUE] No open questions. {n} DRAFT pages in index.md.\n"
                f"First: {title} (wiki/{rel}). Deepen this draft.")
    return ANALYZE_TEXT


def summary(finding: dict) -> str:
    """One log-line fragment: the finding and what was offered."""
    kind, n, first = finding["kind"], finding["n"], finding["first"]
    tail = (f" skipped_sources={finding.get('skipped_sources', 0)}"
            f" answered_by_cycle={finding.get('answered_by_cycle', 0)}")
    if finding.get("draft_skipped"):
        tail += f" draft_skipped={finding['draft_skipped']}"
    newly = [rel for rel, _title, _n in finding.get("newly_skipped_drafts", [])]
    if newly:
        tail += " draft_rotated_out=" + ",".join("wiki/" + rel for rel in newly)
    if kind == "question":
        return f"finding=question n={n} source={first.get('source')}" + tail
    if kind == "draft":
        return f"finding=draft n={n} page=wiki/{first[1]}" + tail
    return "finding=analyze n=0" + tail


def is_build_activation(message: str) -> bool:
    """True for the activation message idle_watch renders for a BUILD cycle (idle_activation.md header)."""
    return bool(BUILD_HEADER.search(message or ""))


def inject(message: str, block: str) -> str:
    """Put the block directly under the BUILD task heading, above Step 1. Without the heading, put it first."""
    if ANCHOR in message:
        return message.replace(ANCHOR, ANCHOR + "\n\n" + block, 1)
    return block + "\n\n" + message
