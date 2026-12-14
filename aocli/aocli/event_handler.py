import os
import threading
import time

from watchdog.events import DirModifiedEvent, FileModifiedEvent, PatternMatchingEventHandler

from .run import Runner


class Handler(PatternMatchingEventHandler):
    runner: Runner
    prev: tuple[str, float]

    def __init__(self, *args, runner: Runner, **kwargs):
        self.runner = runner
        self.prev = ("", 0)
        super().__init__(*args, **kwargs)

    def on_modified(self, event: DirModifiedEvent | FileModifiedEvent) -> None:
        src = os.fsdecode(event.src_path)
        # Debounce.
        prev_src, prev_time = self.prev
        now = time.time()
        if src == prev_src and now - prev_time < 0.2:
            return
        self.prev = (src, now)

        threading.Thread(target=self.runner.run, args=[src]).start()
