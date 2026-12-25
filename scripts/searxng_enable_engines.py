"""Switch on search engines that SearXNG ships but keeps disabled.

Why: when the engines it uses by default refuse a request, Agent-Zero's web search comes back blank. Adding engines
that answer keeps it working. An Agent-Zero image update puts the original settings back, so this has to be run again.

Runs inside the container, from stdin. Writes only <new file>, after checking that nothing else changed:

  docker exec -i <container> /opt/venv-a0/bin/python - /etc/searxng/settings.yml /etc/searxng/settings.new.yml \
      "right dao" seznam < scripts/searxng_enable_engines.py

Then keep a copy of the old settings.yml, move the new file into its place with the same owner and mode, and run
`supervisorctl restart run_searxng`. The extension _21_search_notice.py tells the agent why a search is still blank.
"""
import sys

import yaml

src, dst, names = sys.argv[1], sys.argv[2], sys.argv[3:]
text = open(src, encoding="utf-8").read()
old = yaml.safe_load(text)
if not names or {e["name"] for e in old["engines"]} & set(names):
    sys.exit("nothing to add, or an engine is already listed")
if text.count("\nengines:\n") != 1:
    sys.exit("no single 'engines:' line in the settings file")
new = text.replace("\nengines:\n", "\nengines:\n" + "".join(f"  - name: {n}\n    disabled: false\n\n" for n in names))
want = dict(old, engines=[{"name": n, "disabled": False} for n in names] + old["engines"])
if yaml.safe_load(new) != want:
    sys.exit("the new file would say something else; nothing written")
with open(dst, "w", encoding="utf-8", newline="\n") as f:
    f.write(new)
print("ok:", [e["name"] for e in want["engines"]])
