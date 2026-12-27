# plyer — notification notify battery filechooser cross platform

- Category: GUI_Desktop_Python
- Library ID: /websites/plyer_readthedocs_io_en
- Source: Context7 MCP

### Display Notifications

Source: https://plyer.readthedocs.io/en/latest/index

This snippet demonstrates how to display notifications to the user. It requires the `notification` module and platform support for notifications.

```Python
from plyer import notification

# Display a notification
notification.notify(
    title='My Notification',
    message='This is the notification message.',
    app_name='My App'
)
```

--------------------------------

### File Chooser Dialog

Source: https://plyer.readthedocs.io/en/latest/index

This snippet demonstrates how to open a file chooser dialog for selecting files. It requires the `filechooser` module and platform-specific implementation.

```Python
from plyer import filechooser

# Open file chooser to select a file
# file_path = filechooser.open_file()
# print(f"Selected file: {file_path}")

# Open file chooser to save a file
# file_path = filechooser.save_file()
# print(f"Save file path: {file_path}")
```

--------------------------------

### File Chooser Operations with Plyer

Source: https://plyer.readthedocs.io/en/latest/api

Provides methods to interact with the file chooser dialog for selecting directories or files for opening or saving. Note that directory choosing is limited on Windows.

```Python
from plyer import filechooser

# Open directory chooser
filechooser.choose_dir()

# Open file chooser to open a file
filechooser.open_file()

# Open file chooser to save a file
filechooser.save_file()
```

--------------------------------

### Notification Sending

Source: https://plyer.readthedocs.io/en/latest/api

Enables sending notifications to the user. Allows customization of title, message, app name, icon, and timeout. Supports creating toast messages for Android and passing hints for Linux.

```python
from plyer import notification

notification.notify(
    title='My Notification',
    message='This is a test notification.',
    app_name='My App',
    app_icon='path/to/icon.ico',  # Required for Windows
    timeout=10
)

# Example for Android toast message
# notification.notify(message='This is a toast.', toast=True)

```

--------------------------------

### Battery Status Retrieval

Source: https://plyer.readthedocs.io/en/latest/api

Retrieve the current status of the device's battery. This includes whether the battery is charging and the remaining charge percentage.

```Python
from plyer import battery

# Get battery status
battery_status = battery.status
print(f"Is Charging: {battery_status['isCharging']}")
print(f"Percentage: {battery_status['percentage']}%")
```
