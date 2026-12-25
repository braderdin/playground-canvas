# Reference: appium_github_io_appium_io_docs_en_drivers_android_uiautomator2
> Source: https://appium.github.io/appium.io/docs/en/drivers/android-uiautomator2/ | Category: Compile_Security_Android_Cpp_CSharp

UIAutomator2 (Android) - Appium

-  About
-  Introduction
-  The Appium Clients
-  Getting Started
-  Supported Platforms
-  API Documentation
-  Drivers
-  XCUITest (iOS)
-  XCUITest Real Devices (iOS)
-  UIAutomation (iOS)
-  UIAutomation Safari Launcher (iOS)
-  UIAutomator (Android)
-  UIAutomator2 (Android)
-  Espresso (Android)
-  Windows
-  Safari (Mac/iOS)
-  Gecko (Firefox)
-  Mac
-  Mac2
-  Commands
-  Status
-  Execute Mobile Command
-  Session
-  Create
-  End
-  Get Session Capabilities
-  Go Back
-  Screenshot
-  Source
-  Timeouts
-  Timeouts
-  Implicit Wait
-  Async Script
-  Orientation
-  Get Orientation
-  Set Orientation
-  Geolocation
-  Get Geolocation
-  Set Geolocation
-  Logs
-  Get Log Types
-  Get Logs
-  Events
-  Log event
-  Get events
-  Settings
-  Update Settings
-  Get Device Settings
-  Execute Driver Script
-  Device
-  Activity
-  Start Activity
-  Current Activity
-  Current Package
-  App
-  Install App
-  Is App Installed
-  Launch App
-  Background App
-  Close App
-  Reset App
-  Remove App
-  Activate App
-  Terminate App
-  Get App State
-  Get App Strings
-  End Test Coverage
-  Clipboard
-  Get Clipboard
-  Set Clipboard
-  Emulator
-  Power AC
-  Power Capacity
-  Files
-  Push File
-  Pull File
-  Pull Folder
-  Interactions
-  Shake
-  Lock
-  Unlock
-  Is Locked
-  Rotate
-  Keys
-  Press keycode
-  Long press keycode
-  Hide Keyboard
-  Is Keyboard Shown
-  Network
-  Toggle Airplane Mode
-  Toggle Data
-  Toggle WiFi
-  Toggle Location Services
-  Send SMS
-  GSM Call
-  GSM Signal
-  GSM Voice
-  Network Speed
-  Performance Data
-  Get Performance Data
-  Performance Data Types
-  Screen Recording
-  Start Screen Recording
-  Stop Screen Recording
-  Simulator
-  Perform Touch ID
-  Toggle Touch ID Enrollment
-  System
-  Open Notifications
-  System Bars
-  System Time
-  Display density
-  Authentication
-  Finger Print
-  Element
-  Find Element
-  Find Elements
-  Actions
-  Click
-  Send Keys
-  Clear
-  Attributes
-  Text
-  Name
-  Attribute
-  Selected
-  Enabled
-  Displayed
-  Location
-  Size
-  Rect
-  CSS Property
-  Location in View
-  Other
-  Submit
-  Active Element
-  Equals Element
-  Context
-  Get Context
-  Get All Contexts
-  Set Context
-  Interactions
-  Mouse
-  Move To
-  Click
-  Double Click
-  Button Down
-  Button Up
-  Touch
-  Single Tap
-  Double Tap
-  Move
-  Touch Down
-  Touch Up
-  Long Press
-  Scroll
-  Flick
-  Multi Touch Perform
-  Touch Perform
-  W3C Actions
-  Web
-  Window
-  Set Window
-  Close Window
-  Get Handle
-  Get Handles
-  Get Title
-  Get Window Size
-  Set Window Size
-  Get Window Position
-  Set Window Position
-  Maximize Window
-  Navigation
-  Go to URL
-  Get URL
-  Back
-  Forward
-  Refresh
-  Storage
-  Get All Cookies
-  Set Cookie
-  Delete Cookie
-  Delete All Cookies
-  Frame
-  Switch to Frame
-  Switch to Parent Frame
-  Execute Async
-  Execute
-  Writing & Running Tests
-  Running Tests
-  Desired Capabilities
-  The --default-capabilities flag
-  Finding Elements
-  Touch Actions
-  CLI Arguments
-  Server Security
-  Web/Web Views
-  Mobile Web Testing
-  Automating Hybrid Apps
-  Using ios-webkit-debug-proxy
-  Using Chromedriver
-  Image Comparison
-  iOS
-  Low-Level Insights on iOS Input Events
-  XCUITest Mobile Gestures
-  XCUITest Mobile App Management
-  iOS Pasteboard Guide
-  iOS Predicate Guide
-  iOS Touch ID Guide
-  iOS Install Certificate
-  tvOS support
-  Pushing/Pulling files
-  Audio Capture
-  Android
-  Low-Level Insights on Android Input Events
-  UiSelector Guide
-  Espresso Datamatcher Guide
-  Android Code Coverage Guide
-  Activities Startup Troubleshooting Guide
-  How To Execute Shell Commands On The Remote Device
-  Android Device Screen Streaming
-  Automating Mobile Gestures With UiAutomator2 Backend
-  How To Emulate IME Actions Generation
-  How To Test Android App Bundle
-  Other
-  Reset Strategies
-  Network Connection Guide
-  Using Unicode with Appium
-  Troubleshooting
-  Tutorial
-  Swipe Tutorial
-  Simple swipe
-  Screen
-  Element
-  Partial screen
-  Android swipe
-  Simple
-  Multiple scroll views
-  Add scroll layout
-  Tricks and Tips
-  iOS swipe
-  Screen
-  Element
-  Element search
-  iOS pickerWheels
-  Fast
-  Slow
-  Troubleshoot
-  Guide
-  Advanced
-  Finding Image Elements
-  Using Element Finding Plugins
-  Migrating to XCUITest
-  Using Selenium Grid with Appium
-  Appium Logs Filtering
-  Cross-domain iframes
-  Using a custom WDA server
-  Running with multiple versions of Xcode
-  The Event Timings API
-  Setup for Parallel Testing
-  The Settings API
-  Memory Collection
-  Contributing
-  Running Appium from Source
-  Developer Overview
-  Standard Dev Commands
-  Appium Style Guide
-  How to Write Docs
-  Appium Package Structure
-  Release Appium
-  Credits
-    Search
-    Previous
-   Next

- The UiAutomator2 Driver for Android
- Requirements and Support
- Usage
- Capabilities
- Commands
- Basic Setup
- Emulator Setup
- Real Device Setup

##   Edit this Doc The UiAutomator2 Driver for Android

Appium's flagship support for automating Android apps is via the `UiAutomator2` driver. (New to Appium? Read our introduction to Appium drivers). This driver leverages Google's UiAutomator2 technology to facilitate automation on a device or emulator.

Development of the UiAutomator2 driver happens at the appium-uiautomator2-driver repo.

Older Android-based drivers include: * The UiAutomator Driver

### Requirements and Support

In addition to Appium's general requirements:
- Java 8 installed and configured correctly for your platform
- Mac, Windows, or Linux OS with the ability to run the Android SDK
- The minimum required Android SDK Build Tools version is 24

Further, the UiAutomator2 driver does not support Android versions below 5.0 (Lollipop, API level 21). If you are automating such versions, consider using the UiAutomator driver;

### Usage

The way to start a session using the UiAutomator2 driver is to include the `automationName` capability in your new session request, with the value `UiAutomator2`. Of course, you must also include appropriate `platformName` (=`Android`), `platformVersion`, `deviceName`, and `app` capabilities, at a minimum.

It is highly recommended to also set the `appPackage` and `appActivity` capabilities in order to let Appium know exactly which package and activity should be launched for your application. Otherwise, Appium will try to determine these automatically from your app manifest.

### Capabilities

The UiAutomator2 driver supports a number of standard Appium capabilities, but has an additional set of capabilities that modulate the behavior of the driver. These can be found currently at the Android section of the aforementioned doc.

For web tests, to automate Chrome instead of your own application, leave the `app` capability empty and instead set the `browserName` capability to `Chrome`. Note that you are responsible for ensuring that Chrome is on the emulator/device, and that it is of a version compatible with Chromedriver.

### Commands

To see the various commands Appium supports, and specifically for information on how the commands map to behaviors for the UiAutomator2 driver, see the API Reference.

### Basic Setup

-

Ensure that you have Appium's general dependencies (e.g., Node & NPM) installed and configured.
-

Ensure that Java (the JDK, not just the JRE) is installed and Java binaries are added to your path. The instructions for this step differ for Mac/Linux and for Windows. Please consult platform-specific documentation, as this is a common task. An example of how to change the PATH on Windows is here.
-

Ensure that the `JAVA_HOME` environment variable is also set to the JDK path. For Mac/Linux, for example (the specifics of this path will vary greatly by system), put this in your login script:

`export JAVA_HOME="/Library/Java/JavaVirtualMachines/jdk1.8.0_111.jdk/Contents/Home"`

On Windows, this will be done by setting the environment variable in the control panel, using the same strategy as for setting PATH above. Android Studio also has JDK in the path like `/Applications/Android Studio.app/Contents/jre/jdk/Contents/Home` (Mac). You can specify the path, too.
-

Install the Android SDK. The supported way of doing this nowadays is to use Android Studio. Use the provided GUI to install the Android SDK to a path of your choosing.
-

Set the `ANDROID_HOME` environment variable to match this path. For example, if you installed the SDK to `/usr/local/adt`, then there will typically be a `sdk` folder inside of that which contains the SDK files. In that case, on Mac and Linux, add the following line to your login script (e.g., `~/.bashrc`, `~/.bash_profile`, etc...):

`export ANDROID_HOME="/usr/local/adt/sdk"`

On Windows, follow the same steps as before to set the environment variable in the control panel.
-

Using the SDK manager, ensure you have installed the SDK for Android API levels you wish to automate (e.g., 24).
-

On Windows, ensure that you always run Appium in Administrator mode.

At this point, your general system setup is done. Follow the steps below based on whether you want to automate an emulator or a real device. In addition you will need your app's APK (preferably built in Debug mode), whose path or URL you will use as the value of the `app` capability when running your tests.

### Emulator Setup

To run tests on emulators, use the AVD Manager included with Android Studio or the SDK. With this tool, create the emulator that matches your needs. With the emulator launched, Appium will automatically find and use it for its tests. Otherwise, if you specify the `avd` capability with the value matching the name of your emulator, then Appium will attempt to launch the emulator for you.

Additional tips for emulators:
- There exists a hardware accelerated emulator for Android, though it has its own limitations. It can be installed from Intel's website, or through the Android SDK Manager. For more information, go here.
- Make sure that `hw.battery=yes` in your AVD's `config.ini`, if you want to run any of the Appium tests, or use any of the power commands. (As of Android 5.0, this is the default.)

### Real Device Setup

For Android automation, no additional setup is required for testing on real devices, other than these simple requirements:
- Ensure that Developer mode is turned on for the device.
- Ensure that the device is connected via USB to the Appium host, and can be seen by ADB (run `adb devices` to make sure).
- Ensure that "Verify Apps" in settings is disabled, to allow Appium's helper apps to function without manual intervention.

(For some specific commands, the device might need to be rooted, though this is not the norm.)

### Search

 From here you can search these documents. Enter your search terms below.
