# camoufox — python playwright anti-detect browser stealth fingerprint

- Category: IDE_Scraping_Docs_PDF
- Library ID: /cloverlabsai/camoufox
- Source: Context7 MCP

### Enable real fingerprint presets

Source: https://github.com/cloverlabsai/camoufox/blob/main/README.md

Opt into bundled real fingerprint presets for better evasion against complex consistency checks. Recommended for v149+ binaries. Pass a preset dict instead of `True` to pin a specific fingerprint.

```python
with Camoufox(fingerprint_preset=True, os="macos") as browser:
    ...
```

--------------------------------

### AsyncCamoufox with fingerprint_preset=True

Source: https://github.com/cloverlabsai/camoufox/blob/main/docs/per-context-patches.md

Opt into bundled real fingerprints for v149+ binaries. The library auto-selects the v150 preset bundle for Firefox ≥ 149 and falls back to the original bundle for older binaries. UA strings are rewritten to match the active binary's Firefox version.

```python
from camoufox.async_api import AsyncCamoufox

# Use a randomly-sampled real preset matching the binary's Firefox version
async with AsyncCamoufox(fingerprint_preset=True, os='macos') as browser:
    page = await browser.new_page()
    ...

# Or pin a specific preset dict
async with AsyncCamoufox(fingerprint_preset=my_preset_dict) as browser:
    ...
```

--------------------------------

### Python Usage > Making Full use of Hardware Spoofing > Real fingerprint presets (recommended for v149+ binaries)

Source: https://github.com/cloverlabsai/camoufox/blob/main/README.md

#### Real fingerprint presets (recommended for v149+ binaries)

By default, fingerprint values are synthesized by BrowserForge. For better evasion against complex consistency checks, opt into the bundled presets — real fingerprints scraped from in-the-wild Firefox traffic:

```python
with Camoufox(fingerprint_preset=True, os="macos") as browser:
    ...
```

The library auto-routes by binary version: Firefox ≥ 149 loads `fingerprint-presets-v150.json` (312 presets covering v149–v152, 67 macOS / 180 Windows / 65 Linux); older binaries fall back to the original bundle. UA strings are rewritten to match the active binary, so opting in is safe across versions. Pass a preset dict instead of `True` to pin a specific fingerprint.

--------------------------------

### Stealth launch options: humanize, main-world eval, and disable_coop

Source: https://github.com/cloverlabsai/camoufox/blob/main/pythonlib/camoufox/utils.py

In `launch_options()`, Camoufox translates the `humanize` (cursor/click movement), `main_world_eval` (allows running `page.evaluate` scripts in the main world instead of the isolated sandboxed world), and `disable_coop` (allows clicking cross-origin iframe elements like the Turnstile checkbox) parameters into browser config / prefs, emitting `LeakWarning` detection warnings for risky settings. This is the core of the stealth-detection option handling the user asked about.

```python
    # Pass the humanize option
    if humanize:
        set_into(config, 'humanize', True)
        if isinstance(humanize, (int, float)):
            set_into(config, 'humanize:maxTime', humanize)

    # Enable the main world context creation
    if main_world_eval:
        set_into(config, 'allowMainWorld', True)

    # Set Firefox user preferences
    if block_images:
        LeakWarning.warn('block_images', i_know_what_im_doing)
        firefox_user_prefs['permissions.default.image'] = 2
    if block_webrtc:
        firefox_user_prefs['media.peerconnection.enabled'] = False
    if disable_coop:
        LeakWarning.warn('disable_coop', i_know_what_im_doing)
        firefox_user_prefs['browser.tabs.remote.useCrossOriginOpenerPolicy'] = False
```

--------------------------------

### What is this?

Source: https://github.com/cloverlabsai/camoufox/blob/main/pythonlib/README.md

## What is this?

This Python library wraps around Playwright's API to help automatically generate & inject unique device characteristics (OS, CPU info, navigator, fonts, headers, screen dimensions, viewport size, WebGL, addons, etc.) into Camoufox.

It uses [BrowserForge](https://github.com/daijro/browserforge) under the hood to generate fingerprints that mimic the statistical distribution of device characteristics in real-world traffic.

In addition, it will also calculate your target geolocation, timezone, and locale to avoid proxy protection ([see demo](https://i.imgur.com/UhSHfaV.png)).
