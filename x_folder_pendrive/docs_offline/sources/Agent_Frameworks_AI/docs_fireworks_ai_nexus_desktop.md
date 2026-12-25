# Reference: docs_fireworks_ai_nexus_desktop
> Source: https://docs.fireworks.ai/nexus/desktop.md | Category: Agent_Frameworks_AI

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.fireworks.ai/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.fireworks.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Nexus Desktop

> Download Nexus Desktop for macOS or Windows and connect Claude Code, ChatGPT, Codex, Cursor, and your other AI tools to Nexus Auto with one switch, no terminal needed.

## Download

> [card] [Download for macOS](https://nexus.fireworks.ai/desktop/download/darwin-universal/latest)
>
> Universal build for Apple silicon and Intel Macs.

> [card] [Download for Windows](https://nexus.fireworks.ai/desktop/download/win32-x64/latest)
>
> Installer for 64-bit Windows (x64).

On Linux, use the [Nexus CLI](https://docs.fireworks.ai/nexus/cli.md).

* Nexus Desktop is also available from [nexus.fireworks.ai/download](https://nexus.fireworks.ai/download).

## Set up

**1. Install**

On macOS, open the `.dmg` and drag Nexus to your Applications folder. On Windows, run the installer.

**2. Sign in**

Open Nexus and select **Sign in**. Finish signing in with your [Nexus account](https://docs.fireworks.ai/nexus/plans.md) in your browser, and Nexus continues on its own. New to Nexus? Select **Create an account**. See [Sign in and out](#sign-in-and-out).

**3. Turn on your tools**

Open **Connect** in the sidebar. Turn on each tool you use, then restart that tool. Nexus Auto (`auto`) appears in its model picker.

![Nexus Desktop Connect screen with Claude Code on, Codex and OpenCode off, and more tools available to install](https://mintcdn.com/fireworksai/e7FpT2sG9jUG6gwK/images/nexus/nexus-desktop-connect.png?fit=max\&auto=format\&n=e7FpT2sG9jUG6gwK\&q=85\&s=f05a7b2f336c8f5dc3be374c71e52b85)

Nexus Desktop: turn on Fireworks in each app

If first-launch setup fails, Nexus shows what went wrong and suggests what to try next. Follow the guidance, then select **Try again** if offered.

To restore your original setup, turn the tool off and restart it.

Nexus Desktop sets up tools on this computer only. It doesn't connect cloud or remote agents.

## Sign in and out

Nexus Desktop signs in through your browser. There's no API key to paste.

1. Select **Sign in**. Nexus opens a sign-in page in your default browser. If it didn't open, select **Open sign-in page**.
2. Sign in and choose your Nexus account on that page. If your browser is already signed in to Fireworks, you continue as that person.
3. Nexus creates an API key for this computer and opens the app.

To start over, select **Cancel** in Nexus or on the browser page.

Sign-in keys expire. See [Sign in and key storage](https://docs.fireworks.ai/nexus/cli-reference.md#sign-in-and-key-storage) for how long they last.

If Nexus Desktop created your key at sign-in, select **Refresh key** in **Settings**. You approve the new key in your browser. Nexus moves the tools you turned on to the new key, then tries to delete the old one and tells you if it might still work. Restart any tool that's open.

Select **Log out** in the account menu. Nexus may open a browser page to approve revoking this computer's key. The tools you turned on keep their Nexus settings, but if the key is revoked, they can't use it to connect to Fireworks. To restore their original settings, turn them off in **Connect** before you log out.

## Find your way around

Nexus Desktop opens to **Overview** when it finds a Nexus plan on your account. If your account has no plan or the app can't load it, Nexus opens **Connect** instead.

| Sidebar item | What it shows |
| - | - |
| **Connect** | A switch for each tool found on this computer, under **Coding** and **Chat and cowork**. Tools you don't have yet show **Get**, which opens their download page. |
| **Overview** | Your plan usage or, on Enterprise, your own Fireworks spend. |
| **Savings** | Opens your savings in your browser when available. |
| **Analytics** | Opens your routing analytics in your browser when available. |

![Nexus Desktop Overview showing Pro plan usage, current session usage, and cache hit rate](https://mintcdn.com/fireworksai/e7FpT2sG9jUG6gwK/images/nexus/nexus-desktop-overview.png?fit=max\&auto=format\&n=e7FpT2sG9jUG6gwK\&q=85\&s=cd020a8615989213992b7c793b10680f)

Nexus Desktop Overview with plan usage and shortcuts to Savings and Analytics

On Connect:

* **Select a tool** to open its page: how to use it, what to know before you turn it on, and less common settings under **Details**.
* **More actions** (the ⋮ menu) has **Turn all on**, **Turn all off**, and **Check for new models**. Check for new models refreshes the model list in every tool that's on.

Your name at the bottom of the sidebar opens the account menu: **Settings**, **Billing**, **Privacy**, **Open Nexus on web**, **Support**, **Documentation**, and **Log out**. Choose **Light**, **Dark**, or **System** just above it.

To open Nexus privacy settings in your browser, open **Settings**, expand **Advanced**, and select **Learn more about Nexus Privacy**.

## Desktop diagnostics

While you're signed in, Nexus Desktop shares app usage and crash events without your name, email, or API key. To stop this sharing, open the account menu and select **Log out**. Signing out leaves connected tools on. Without a sign-in, Nexus can still send limited first-launch setup failure codes under a random launch ID. It doesn't send the error message or file paths with those codes.

## Menu bar

On macOS, Nexus adds an icon to the menu bar. On Windows, the icon is in the system tray. From there you can:

* Turn each tool on or off.
* **Connect all** or **Disconnect all**. Connect all skips Claude Desktop.
* **Refresh models**.
* **Check for updates…**, or **Restart to update** once an update has downloaded.
* **Open Nexus** or **Quit Nexus**.

Closing the window keeps Nexus running in the menu bar or system tray.

## Updates

Nexus Desktop checks for updates in the background and downloads them for you. When one is ready, select **Restart to update** in Settings, the sidebar, or the menu bar. To check now, use **Check for updates** in Settings or the menu bar.

## What you can connect

Nexus Desktop connects Claude Code, ChatGPT, Codex, Cursor IDE, VS Code, OpenCode, Pi, Copilot, and DeepSeek Harness. Hermes Agent needs the [Nexus CLI](https://docs.fireworks.ai/nexus/harnesses/hermes.md). [Claude Desktop](https://docs.fireworks.ai/nexus/harnesses/claude-desktop.md) has limited support. What works in each tool is listed in [Harness support](https://docs.fireworks.ai/nexus/harnesses.md).

To keep Nexus Auto on Fireworks-hosted open models, see [Open Models: Nexus Desktop](https://docs.fireworks.ai/nexus/open-models.md#nexus-desktop).

## Nexus Desktop or Nexus CLI

Nexus Desktop and the [Nexus CLI](https://docs.fireworks.ai/nexus/cli.md) read the same settings on your computer. A tool you turn on in one shows as on in the other. See [supported systems](https://docs.fireworks.ai/nexus/quickstart.md#supported-systems) for platform differences.
