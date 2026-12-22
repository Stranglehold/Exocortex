"""
Lost Call Notice: say which call did not run, and keep its text
===============================================================
Hook: message_loop_result (_15_, after _10_context_doctor)

A0 answers an unreadable call with "Your reply did not include a valid tool call" and replaces the message in the agent's
history with "{}". She then has nothing that says a write was in it. This adds what is missing: the tool, the file, why it
did not run, and where the full text is saved. The state comes from _06_lost_call.

Speaks only when A0 did drop the reply (skip_default_processing). Otherwise the call is still on its way through the normal
path, which gives its own answer. No model call. Never raises. Log line: [LOST-CALL].
"""

import os
import time

from helpers.extension import Extension

LOG_TAG = "[LOST-CALL]"
STATE = "_exo_lost_call"


def _folder(agent):
    from helpers import persist_chat

    return os.path.join(persist_chat.get_chat_folder_path(agent.context.id), "lost_calls")


def notice(lost, path):
    what = " ".join(x for x in (lost.get("tool"), lost.get("action"), lost.get("path")) if x)
    kept = (f" Your message is no longer in this history, but its full text is saved in {path}." if path
            else " Your message is no longer in this history, and its text could not be saved.")
    return (f"{LOG_TAG} A tool call in your last message did NOT run: {what} ({lost.get('chars')} characters). Nothing was "
            f"written, changed or executed by it. Why: {lost.get('why')}.{kept} If you still need it, send it again as one "
            f"JSON tool call with nothing around it. Do not report it as done.")


class LostCallNotice(Extension):
    def execute(self, result_data=None, **kwargs):
        try:
            lost = result_data.pop(STATE, None) if isinstance(result_data, dict) else None
            if not lost or not self.agent or not result_data.get("skip_default_processing"):
                return
            path = ""
            try:
                folder = _folder(self.agent)
                os.makedirs(folder, exist_ok=True)
                path = os.path.join(folder, f"{time.time_ns()}.txt")
                with open(path, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(lost.get("text") or "")
            except Exception as e:
                path = ""
                print(f"{LOG_TAG} could not save the text: {type(e).__name__}: {e}", flush=True)
            msg = notice(lost, path)
            self.agent.hist_add_warning(msg)
            print(msg, flush=True)
            try:
                self.agent.context.log.log(type="warning", content=msg)
            except Exception:
                pass
        except Exception as e:
            print(f"{LOG_TAG} notice error (passthrough): {type(e).__name__}: {e}", flush=True)
