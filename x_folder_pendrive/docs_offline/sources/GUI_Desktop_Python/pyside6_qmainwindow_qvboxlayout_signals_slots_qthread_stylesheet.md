# pyside6 — QMainWindow QVBoxLayout signals slots QThread stylesheet

- Category: GUI_Desktop_Python
- Library ID: /fernicar/pyside6_examples_doc_2025_v6.9.1
- Source: Context7 MCP

### Connect worker signals to parent slots

Source: https://github.com/fernicar/pyside6_examples_doc_2025_v6.9.1/blob/6.9.1/examples/widgets/thread_signals/README.md

In the WorkerThread's __init__, the worker's signals are connected to the parent's slots. Qt ensures that when these signals are emitted from the worker thread, the connected slots execute in the receiver's thread (the main GUI thread).

```python
# parent is the MainForm instance
self.signals.signal_str.connect(parent.update_str_field)
self.signals.signal_int.connect(parent.update_int_field)
```

--------------------------------

### Threading with Custom Signals Example > Key Concepts and Functionality

Source: https://github.com/fernicar/pyside6_examples_doc_2025_v6.9.1/blob/6.9.1/examples/widgets/thread_signals/README.md

**`WorkerThread` Class (subclass of `QThread`)**:
    *   **Initialization (`__init__`)**:
        *   It's good practice to pass the parent widget (owner of the slots) to the thread's constructor.
        *   An instance of `MySignals` is created (`self.signals`).
        *   **Connecting Signals**: The crucial step of connecting the worker's signals to the main window's slots happens here:
            ```python
            # parent is the MainForm instance
            self.signals.signal_str.connect(parent.update_str_field)
            self.signals.signal_int.connect(parent.update_int_field)
            ```
            Qt ensures that when these signals are emitted from the worker thread, the connected slots will be executed in the thread of the receiver object (`parent`), which is the main GUI thread.
    *   **`run()` Method**:
        *   This method contains the code that executes in the separate thread when `QThread.start()` is called.
        *   After performing its task (e.g., a calculation), it emits the signals with the results:
            ```python
            self.signals.signal_int.emit(calculated_integer)
            self.signals.signal_str.emit("Some message from worker.")
            ```

--------------------------------

### Emit signals from worker thread's run method

Source: https://github.com/fernicar/pyside6_examples_doc_2025_v6.9.1/blob/6.9.1/examples/widgets/thread_signals/README.md

Inside the run() method, after performing the task, the worker emits the signals with the results. This code runs in the separate thread when QThread.start() is called.

```python
self.signals.signal_int.emit(calculated_integer)
self.signals.signal_str.emit("Some message from worker.")
```

--------------------------------

### Define custom signals with MySignals class

Source: https://github.com/fernicar/pyside6_examples_doc_2025_v6.9.1/blob/6.9.1/examples/widgets/thread_signals/README.md

MySignals inherits from QObject and defines two signals: signal_str carrying a string and signal_int carrying an integer. These signals are used for communication between the worker thread and the main thread.

```python
class MySignals(QObject):
    signal_str = Signal(str)  # Signal to carry a string
    signal_int = Signal(int)  # Signal to carry an integer
```

--------------------------------

### QLabel styling via setStyleSheet (background color)

Source: https://github.com/fernicar/pyside6_examples_doc_2025_v6.9.1/blob/6.9.1/examples/multimedia/screencapture/screencapturepreview.py

In the screen capture preview, a QLabel's style sheet is set to give it a red background when an error occurs, and cleared (empty style sheet) to restore the default look. This directly demonstrates runtime QLabel styling with setStyleSheet.

```python
    def set_error_string(self, t):
        self._status_label.setStyleSheet("background-color: rgb(255, 0, 0);")
        self._status_label.setText(t)

    def clear_error_string(self):
        self._status_label.clear()
        self._status_label.setStyleSheet("")

```
