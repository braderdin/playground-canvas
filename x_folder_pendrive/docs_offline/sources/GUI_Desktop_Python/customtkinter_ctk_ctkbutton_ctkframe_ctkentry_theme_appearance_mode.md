# customtkinter — CTk CTkButton CTkFrame CTkEntry theme appearance mode

- Category: GUI_Desktop_Python
- Library ID: /tomschimansky/customtkinter
- Source: Context7 MCP

### Set appearance mode with customtkinter.set_appearance_mode

Source: https://github.com/tomschimansky/customtkinter/wiki/AppearanceMode

Sets the appearance mode to "system" (default), "dark", or "light". In "system" mode, the current mode is read from the operating system and adapts to changes during runtime. On Linux, "system" always results in "light" mode because the OS mode cannot be read.

```python
import customtkinter

customtkinter.set_appearance_mode("system")  # default value
customtkinter.set_appearance_mode("dark")
customtkinter.set_appearance_mode("light")
```

--------------------------------

### Simple CTkButton example

Source: https://github.com/tomschimansky/customtkinter/blob/master/Readme.md

Basic example creating a CTk window with a single button. Sets appearance mode to system (default) and color theme to blue (default). The button prints 'button pressed' when clicked.

```python
import customtkinter

customtkinter.set_appearance_mode("System")  # Modes: system (default), light, dark
customtkinter.set_default_color_theme("blue")  # Themes: blue (default), dark-blue, green

app = customtkinter.CTk()  # create CTk window like you do with the Tk window
app.geometry("400x240")

def button_function():
    print("button pressed")

# Use CTkButton instead of tkinter Button
button = customtkinter.CTkButton(master=app, text="CTkButton", command=button_function)
button.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER)

app.mainloop()
```

--------------------------------

### Appearance Mode

Source: https://github.com/tomschimansky/customtkinter/wiki/AppearanceMode

The appearance mode decides, which color will be picked from tuple colors, if the color is specified as a tuple color.
You can set the appearance mode at any time with the following command:

```python
import customtkinter

customtkinter.set_appearance_mode("system")  # default value
customtkinter.set_appearance_mode("dark")
customtkinter.set_appearance_mode("light")
```

If you set the appearance mode to `"system"`, the current mode is read from the operating system. It will also adapt if the appearance mode of the operating system changes during the runtime of the program. Note that on Linux it will be always in `"light"` mode if set to `"system"`, because the mode can't get read from the operating system at the moment, this will probably be implemented in the future.

--------------------------------

### Example Program

Source: https://github.com/tomschimansky/customtkinter/blob/master/Readme.md

## Example Program
To test customtkinter you can try this simple example with only a single button:
```python
import customtkinter

customtkinter.set_appearance_mode("System")  # Modes: system (default), light, dark
customtkinter.set_default_color_theme("blue")  # Themes: blue (default), dark-blue, green

app = customtkinter.CTk()  # create CTk window like you do with the Tk window
app.geometry("400x240")

def button_function():
    print("button pressed")

# Use CTkButton instead of tkinter Button
button = customtkinter.CTkButton(master=app, text="CTkButton", command=button_function)
button.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER)

app.mainloop()
```
which results in the following window on macOS:

<img src="documentation_images/single_button_macOS.png" width="400"/>

In the [examples folder](https://github.com/TomSchimansky/CustomTkinter/tree/master/examples), you
can find more example programs and in the [Documentation](https://github.com/TomSchimansky/CustomTkinter/wiki)
you can find further information on the appearance mode, scaling, themes and all widgets.

--------------------------------

### Themes

Source: https://github.com/tomschimansky/customtkinter/wiki/Themes

By default all colours are set by the color theme. Currently there a three themes available: `"blue"`, `"dark-blue"` and `"green"`, where "blue" is the standard theme. All themes provide tuple colors for a light and dark [appearance mode](https://github.com/TomSchimansky/CustomTkinter/wiki/AppearanceMode).
