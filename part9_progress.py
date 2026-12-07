"""Part 9: the work channel. It carries only what the browser did (Part 3) to the chat (Part 1).
It never goes to the AI, and the AI's own thinking is never shown here."""
_hub = None                                  # Part 1's say/step/ask, given by Part 2 when a task starts


def set_hub(hub) -> None:
    """Part 2 hands over the hub when a task starts."""
    global _hub
    _hub = hub


def work(job: dict, text: str) -> None:
    """Part 3 -> Part 9 -> Part 1: one line about what the browser did. Silent for 'tell me when' tasks."""
    if job.get("watch") or _hub is None:
        return
    _hub.step("✓ " + str(text))
