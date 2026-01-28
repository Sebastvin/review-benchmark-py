import queue
import threading
from typing import Callable, Any


def run_worker(q: queue.Queue, stop: threading.Event, process: Callable[[Any], None]) -> None:
    """Consume items until 'stop' is set. Uses timeout to check stop periodically."""
    while not stop.is_set():
        try:
            item = q.get(timeout=0.1)
        except queue.Empty:
            continue
        try:
            process(item)
        finally:
            q.task_done()
