# watchdog — Observer FileSystemEventHandler on_modified on_created

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /gorakhargosh/watchdog
- Source: Context7 MCP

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

--------------------------------

### File Organizer Script Using watchdog Observer and FileSystemEventHandler

Source: https://github.com/gorakhargosh/watchdog/blob/master/docs/source/examples.rst

Moves newly created files in a watched directory into category subfolders based on file extension. Run with `python file_organizer.py [path]`; defaults to the current directory. Uses a non-recursive observer and handles filename collisions by appending a counter.

```python
"""Organize files in a watched directory into category subfolders.

When a new file appears in the watched directory it is immediately moved
into a subfolder based on its file extension (for example ``.png`` files
are moved into ``images/`` and ``.mp4`` files into ``videos/``).

Usage::

    python file_organizer.py [path]

The directory to watch defaults to the current directory.
"""

from __future__ import annotations

import logging
import shutil
import sys
import time
from pathlib import Path

from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", datefmt="%H:%M:%S")
logger = logging.getLogger(__name__)

#: Map a file extension to the subfolder it should be moved into.
CATEGORIES = {
    ".gif": "images",
    ".jpeg": "images",
    ".jpg": "images",
    ".png": "images",
    ".mkv": "videos",
    ".mov": "videos",
    ".mp4": "videos",
    ".docx": "documents",
    ".pdf": "documents",
    ".txt": "documents",
}


class FileOrganizerHandler(FileSystemEventHandler):
    def __init__(self, base_dir: Path) -> None:
        self.base_dir = base_dir

    def on_created(self, event: FileSystemEvent) -> None:
        if event.is_directory:
            return
        source = Path(event.src_path)
        category = CATEGORIES.get(source.suffix.lower(), "misc")
        target_dir = self.base_dir / category
        target_dir.mkdir(exist_ok=True)
        target = target_dir / source.name
        counter = 1
        while target.exists():
            target = target_dir / f"{source.stem}_{counter}{source.suffix}"
            counter += 1
        shutil.move(str(source), str(target))
        logger.info("Moved %s -> %s", source.name, target)


path = sys.argv[1] if len(sys.argv) > 1 else "."
base_dir = Path(path).resolve()

event_handler = FileOrganizerHandler(base_dir)
observer = Observer()
observer.schedule(event_handler, str(base_dir), recursive=False)
observer.start()
try:
    while True:
        time.sleep(1)
finally:
    observer.stop()
    observer.join()

```

--------------------------------

### Monitor directories with Observer and FileSystemEventHandler

Source: https://github.com/gorakhargosh/watchdog/blob/master/README.rst

A simple program that uses watchdog to monitor directories specified as command-line arguments and logs events generated. It schedules the event handler recursively for each path, starts the observer, and keeps running until interrupted, then stops and joins the observer.

```python
import sys
import time

from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer


class MyEventHandler(FileSystemEventHandler):
    def on_any_event(self, event: FileSystemEvent) -> None:
        print(event)


event_handler = MyEventHandler()
observer = Observer()
paths = sys.argv[1:] if len(sys.argv) > 1 else ["."]
for path in paths:
    observer.schedule(event_handler, path, recursive=True)
observer.start()
try:
    while True:
        time.sleep(1)
finally:
    observer.stop()
    observer.join()
```

--------------------------------

### Define CallableEventHandler to forward events to a callback

Source: https://github.com/gorakhargosh/watchdog/blob/master/docs/source/examples.rst

Subclass FileSystemEventHandler to send events to an existing function or bound method. The handler instance can be reused with add_handler_for_watch() and remove_handler_for_watch(). Callbacks run on the observer's dispatch thread.

```python
from __future__ import annotations

import logging
import sys
import time
from typing import TYPE_CHECKING

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

if TYPE_CHECKING:
    from collections.abc import Callable

    from watchdog.events import FileSystemEvent

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CallableEventHandler(FileSystemEventHandler):
    def __init__(self, callback: Callable[[FileSystemEvent], None]) -> None:
        super().__init__()
        self._callback = callback

    def on_any_event(self, event: FileSystemEvent) -> None:
        self._callback(event)


event_handler = CallableEventHandler(lambda event: logger.info("%s", event))
observer = Observer()
observer.schedule(event_handler, sys.argv[1] if len(sys.argv) > 1 else ".", recursive=True)
observer.start()
try:
    while True:
        time.sleep(1)
finally:
    observer.stop()
    observer.join()
```

--------------------------------

### Use Observer as context manager for cleaner monitoring

Source: https://github.com/gorakhargosh/watchdog/blob/master/docs/source/quickstart.rst

Alternative to the manual start/stop approach. The context manager automatically starts and stops the observer, ensuring proper cleanup even if an exception occurs. Monitors the current directory recursively and prints events.

```python
 import time

 from watchdog.events import FileSystemEvent, FileSystemEventHandler
 from watchdog.observers import Observer


 class MyEventHandler(FileSystemEventHandler):
     def on_any_event(self, event: FileSystemEvent) -> None:
         print(event)


 event_handler = MyEventHandler()
 observer = Observer()
 observer.schedule(event_handler, ".", recursive=True)

 with observer:
     while True:
         time.sleep(1)

```
