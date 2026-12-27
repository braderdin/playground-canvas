# watchdog — PatternMatchingEventHandler recursive observer debounce

- Category: Automation_Cron_Webhooks
- Library ID: /gorakhargosh/watchdog
- Source: Context7 MCP

### Debouncing Events

Source: https://github.com/gorakhargosh/watchdog/blob/master/docs/source/examples.rst

Text editors and build tools can emit several events for a single logical change. Use `watchdog.utils.event_debouncer.EventDebouncer` to collect a burst of events and run an expensive action once the watched directory has been quiet for a short interval:

--------------------------------

### Filter events with PatternMatchingEventHandler

Source: https://github.com/gorakhargosh/watchdog/blob/master/docs/source/examples.rst

Use watchdog.events.PatternMatchingEventHandler to filter file system events by glob patterns. Configure patterns, ignore_patterns, and ignore_directories; schedule an observer on a directory passed as the first command-line argument with recursive=True. Logs events at DEBUG level and runs until interrupted.

```python
import logging
import sys
import time

from watchdog.events import FileSystemEvent, PatternMatchingEventHandler
from watchdog.observers import Observer

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class MyEventHandler(PatternMatchingEventHandler):
    def on_any_event(self, event: FileSystemEvent) -> None:
        logger.debug(event)


event_handler = MyEventHandler(
    patterns=["**/*.py", "**/*.pyc"], ignore_patterns=["**/version.py"], ignore_directories=True
)
observer = Observer()
observer.schedule(event_handler, sys.argv[1], recursive=True)
observer.start()
try:
    while True:
        time.sleep(1)
finally:
    observer.stop()
    observer.join()
```

--------------------------------

### Debounce filesystem events with watchdog.utils.event_debouncer.EventDebouncer

Source: https://github.com/gorakhargosh/watchdog/blob/master/docs/source/examples.rst

Collects a burst of filesystem events and runs an expensive rebuild action once the watched directory has been quiet for 1 second. Uses a custom FileSystemEventHandler that forwards non-directory events to the debouncer; the observer and debouncer are started and stopped together.

```python
from __future__ import annotations

import logging
import sys
import time

from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer
from watchdog.utils.event_debouncer import EventDebouncer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def rebuild(events: list[FileSystemEvent]) -> None:
    """Run an expensive action once after a burst of file changes."""
    logger.info("Rebuilding after %d filesystem events", len(events))


class DebouncedEventHandler(FileSystemEventHandler):
    def __init__(self, debouncer: EventDebouncer) -> None:
        self.debouncer = debouncer

    def on_any_event(self, event: FileSystemEvent) -> None:
        if not event.is_directory:
            self.debouncer.handle_event(event)


path = sys.argv[1] if len(sys.argv) > 1 else "."

debouncer = EventDebouncer(debounce_interval=1, events_callback=rebuild)
event_handler = DebouncedEventHandler(debouncer)
observer = Observer()
observer.schedule(event_handler, path, recursive=True)

debouncer.start()
observer.start()
try:
    while True:
        time.sleep(1)
finally:
    observer.stop()
    debouncer.stop()
    observer.join()
    debouncer.join()
```

--------------------------------

### Quickstart

Source: https://github.com/gorakhargosh/watchdog/blob/master/docs/source/quickstart.rst

Below we present a simple example that monitors the current directory
recursively (which means, it will traverse any sub-directories)
to detect changes. Here is what we will do with the API:

1. Create an instance of the `watchdog.observers.Observer` thread class.
2. Implement a subclass of `watchdog.events.FileSystemEventHandler`.
3. Schedule monitoring a few paths with the observer instance
   attaching the event handler.
4. Start the observer thread and wait for it generate events
   without blocking our main thread.

By default, an `watchdog.observers.Observer` instance will not monitor
sub-directories. By passing `recursive=True` in the call to
`schedule()` monitoring
entire directory trees is ensured.

--------------------------------

### Monitor current directory recursively with Observer and FileSystemEventHandler

Source: https://github.com/gorakhargosh/watchdog/blob/master/docs/source/quickstart.rst

Creates an Observer thread, schedules a custom FileSystemEventHandler on the current directory with recursive=True, and runs until interrupted. Logs all file system events at DEBUG level. Press Control-C to stop; the finally block stops and joins the observer.

```python
from __future__ import annotations

import logging
import time

from watchdog import events
from watchdog.observers import Observer

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class MyEventHandler(events.FileSystemEventHandler):
    def on_any_event(self, event: events.FileSystemEvent) -> None:
        logger.info("Any event: %s", event)

    def on_created(self, event: events.DirCreatedEvent | events.FileCreatedEvent) -> None:
        logger.info("Created: %s", event)

    def on_deleted(self, event: events.DirDeletedEvent | events.FileDeletedEvent) -> None:
        logger.info("Deleted: %s", event)

    def on_modified(self, event: events.DirModifiedEvent | events.FileModifiedEvent) -> None:
        logger.info("Modified: %s", event)

    def on_moved(self, event: events.DirMovedEvent | events.FileMovedEvent) -> None:
        logger.info("Moved: %s", event)

    def on_opened(self, event: events.FileOpenedEvent) -> None:
        logger.info("Opened: %s", event)

    def on_closed(self, event: events.FileClosedEvent) -> None:
        logger.info("Closed: %s", event)

    def on_closed_no_write(self, event: events.FileClosedNoWriteEvent) -> None:
        logger.info("Closed no write: %s", event)


event_handler = MyEventHandler()
observer = Observer()
observer.schedule(event_handler, ".", recursive=True)
observer.start()
try:
    while True:
        time.sleep(1)
finally:
    observer.stop()
    observer.join()

```
