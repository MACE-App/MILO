<p align="center">
  <img src=".github/images/app-icon.webp" alt="MILO app icon" width="120" />
</p>

<h1 align="center">MILO</h1>
<p align="center"><strong>A log viewer for Mac admins. Open any log and see what matters, without squinting.</strong></p>

<p align="center">
  <img alt="macOS" src="https://img.shields.io/badge/macOS-14%2B-blue?style=flat&logo=apple&logoColor=white" />
  <a href="https://github.com/MACE-App/MILO/releases/latest">
    <img alt="GitHub release" src="https://img.shields.io/github/v/release/MACE-App/MILO?style=flat&logo=github&label=Release" />
  </a>
  <a href="https://github.com/MACE-App/MILO/releases">
    <img alt="Downloads" src="https://img.shields.io/github/downloads/MACE-App/MILO/total?style=flat&logo=github&label=Downloads" />
  </a>
  <a href="https://github.com/MACE-App/MILO/blob/main/.github/LICENSE">
    <img alt="License" src="https://img.shields.io/badge/License-MIT-green?style=flat" />
  </a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/main-dark.webp">
    <img alt="MILO showing install.log: columns, errors in red, counts at the bottom" src=".github/images/main-light.webp" width="700">
  </picture>
</p>
<p align="center"><em>install.log in MILO: columns, errors in red, and a count of every kind of line</em></p>

<p align="center"><strong><a href="https://github.com/MACE-App/MILO/releases/latest">Download MILO</a></strong> · Free, for macOS 14 (Sonoma) or later</p>

> **This repo holds MILO's log templates.** Every log type MILO understands is a small
> file in [`Templates/`](Templates). Add one with a pull request, or
> [request one](https://github.com/MACE-App/MILO/issues/new?template=template-request.yml)
> with a sample log. [How templates work ↓](#templates-teach-milo-any-log)
>
> **MILO's source code will be made public here soon.**

## Contents

- [Console vs. MILO](#console-vs-milo)
- [Install](#install)
- [Quick Start](#quick-start)
- [What MILO Does](#what-milo-does)
- [Make It Yours](#make-it-yours)
- [Templates: Teach MILO Any Log](#templates-teach-milo-any-log)
- [Keyboard Shortcuts](#keyboard-shortcuts)
- [Feedback](#feedback)

---

## Console vs. MILO

The same `install.log`, opened in each app:

<table>
<tr>
<td align="center" width="50%">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/console-dark.webp">
    <img alt="install.log in Console: one wall of plain text" src=".github/images/console-light.webp">
  </picture>
  <p align="center"><em><b>Console</b>: one wall of text</em></p>
</td>
<td align="center" width="50%">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/main-dark.webp">
    <img alt="The same install.log in MILO" src=".github/images/main-light.webp">
  </picture>
  <p align="center"><em><b>MILO</b>: columns, errors in red, counts at the bottom</em></p>
</td>
</tr>
</table>

| | Console | MILO |
| --- | --- | --- |
| **Each line** | One long line of text | Columns: Time, Process, Message |
| **Errors** | Same color as everything else | Red, with a count you can click |
| **Next problem** | Scroll and hope | **⌘E** |
| **Finding the log** | You need to know the path | Lists every log on your Mac |
| **Logs from a user's Mac** | Ask for files one by one | One `.zip` with everything |
| **Sharing a log** | Scrub it by hand | **Remove personal data** in one click |

If MILO doesn't recognize a log, it shows it as plain text, just like Console.

---

## Install

1. Download **MILO** from [Releases](https://github.com/MACE-App/MILO/releases/latest).
2. Drag it into **Applications** and open it.

MILO tells you when a new version is out.

## Quick Start

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/home-dark.webp">
    <img alt="The start screen: this Mac's logs on the right, another Mac's on the left" src=".github/images/home-light.webp" width="700">
  </picture>
</p>
<p align="center"><em>The start screen: every log on this Mac, sorted by folder, with favorites on top</em></p>

1. **Open MILO.** The start screen lists the logs it found on your Mac.
2. **Click a log**, press **⌘O**, or drag a file onto the window.
3. **Find the problem.** Click **Error** at the bottom, press **⌘E** for the next
   error, or **⌘F** to search.
4. **Share it.** **File ▸ Export**, and tick **Remove personal data** if it's
   leaving your team.

---

## What MILO Does

### Each log type gets its own errors

"Error" doesn't mean the same thing in every log. MILO has a **template** for
each kind of log, with its own rules. In `install.log`, lines like
`package authoring: error` are harmless, so MILO grays them out as **Note** and
only real failures are red. In Jamf's log, lines are tagged **Policy**,
**Install**, **Check**, **Error**, and so on.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/jamf-dark.webp">
    <img alt="A Jamf log with each line tagged Check, Policy, Verify, Install or Error" src=".github/images/jamf-light.webp" width="700">
  </picture>
</p>
<p align="center"><em>A Jamf log: every line tagged, and a count of each tag at the bottom</em></p>

The bar at the bottom counts each kind of line. Click **Error 4** to read just
those lines. MILO knows **80+ log types** and picks the right one on its own.

<details>
<summary>Built-in log types</summary>

| Vendor | Logs |
| --- | --- |
| **Apple** | System, Install, Unified Log, Wi-Fi, Firewall, launchd, CUPS, fsck, and more |
| **Microsoft** | Intune, AutoUpdate, Defender install, Enterprise SSO extension, Teams, OneDrive, VS Code |
| **Jamf** | Jamf Pro, Jamf Connect login, Self Service, DEPNotify |
| **Other MDM agents** | Fleet (orbit), JumpCloud |
| **Network & security** | GlobalProtect, DEM, Zscaler, Netskope, Cloudflare WARP, Wazuh |
| **Mac admin tools** | Munki, Nudge, Installomator, Setup Your Mac, App Auto-Patch, Santa, Okta, osquery, Super, and more |
| **Other apps** | Adobe Creative Cloud, Zoom installer, Google Drive, 1Password, Docker Desktop, Slack, Parallels, HP, Plex, and more |

Wrong one? Pick another from **View ▸ Template**: **Plain** for raw text, or
**Smart** to let MILO guess the columns of a log it doesn't know.
[Browse all templates](https://github.com/MACE-App/MILO/tree/main/Templates).

</details>

### Read a log

<table>
<tr>
<td align="center" width="50%">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/line-details-dark.webp">
    <img alt="Line details: every field, the message, and the lines around it" src=".github/images/line-details-light.webp">
  </picture>
  <p align="center"><em>Line details</em></p>
</td>
<td align="center" width="50%">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/top-messages-dark.webp">
    <img alt="Top Messages: the messages that repeat the most" src=".github/images/top-messages-light.webp">
  </picture>
  <p align="center"><em>Top Messages and Collapse Repeats</em></p>
</td>
</tr>
</table>

- **Double-click a line** (or **Return**) for its details and the lines around it.
- **Right-click a line** to copy it for a ticket, save it as a clip, or
  **Show Only Lines With** a GUID or bundle ID in it.
- **Collapse Repeats** (**⌥⌘R**) folds near-identical lines into one.
- **Top Messages** (**⇧⌘M**) shows which messages repeat the most.
- **Focus Mode** (**⇧⌘F**) hides everything but the log.
- **Runs**: logs with clear start and end markers (like Intune syncs) list each
  run with its duration and errors.

### Find things

- **⌘F** to search: regex, match case, whole word, highlight only, show the
  lines around each match, or hide lines with certain words.
- **Filter** by severity or label, **Time Range** for the last few minutes or a
  custom range, **⌘L** to go to a line, **⌥⌘L** to go to a time.
- **⌘B** bookmarks lines; **⌘J** jumps between them. They're kept for next time.
- **Follow** shows new lines as they're written, like `tail -f`.
- Shortcuts: type `-word` to hide lines with that word, or `/pattern/` for a regex.

### The macOS unified log

Click **Open Unified Log…** on the start screen for a live stream or a snapshot
of the last minutes or hours. **Start with "errors & faults only"**: the full log
can be millions of lines an hour.

<details>
<summary>All unified log options</summary>

| Option | What you get |
| --- | --- |
| **Live Stream** | New messages as they happen |
| **Live Stream: errors & faults** | Only the problems, as they happen |
| **Snapshot: all messages** | The last 1, 5, or 15 minutes, or the last hour |
| **Snapshot: errors & faults only** | The last hour or the last 24 hours |
| **Custom predicate** | Your own `log` predicate, e.g. `subsystem == "com.apple.ManagedClient"`, live or for a time range. MILO checks it first. |
| **Open Log Archive…** | A `.logarchive` from a sysdiagnose or `log collect` (or drop it on the window) |

Subsystem gets its own column, each message type (**ERROR**, **FAULT**,
**INFO**…) gets a colored badge, and search, filters, and ⌘E all work.
Saved `log show` output opens like any other log.

</details>

### Logs from another Mac

On the user's Mac, choose **File ▸ Collect All Logs…**. Everything goes into one
`.zip`. Drop the `.zip` on your MILO's start screen and that Mac's logs show up
next to yours, under a card with its serial, model, and macOS version.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/home-dark.webp">
    <img alt="Another Mac's logs (left) next to this Mac's (right)" src=".github/images/home-light.webp" width="700">
  </picture>
</p>
<p align="center"><em>Another Mac's logs on the left, with its serial, model, and macOS version</em></p>

<details>
<summary>What's in the .zip, sizes, and running it from Jamf or Intune</summary>

| Size | What it keeps |
| --- | --- |
| **Small** | Newest 2 MB of each log, last hour of system errors. Easy to email. |
| **Standard** | Newest 10 MB of each log, last 4 hours of system errors. Usually 10–20 MB zipped. |
| **Full** | Newest 100 MB of each log, last 24 hours of system errors. Slow, can be large. |

Besides the logs, the `.zip` has `_DEVICE_INFO.txt` (macOS, model, disk, battery,
FileVault, SIP, firewall, MDM, network) and reports: recent unified-log errors,
install history, installed apps, background items, and profiles. With Full Disk
Access it also grabs logs that apps like Teams and OneDrive keep in their
containers.

**From Jamf or Intune**, run MILO's command as a script. The `.zip` lands in
`/Users/Shared`:

```sh
"/Applications/MILO.app/Contents/MacOS/MILO" collect
```

Options: `--size small|standard|full`, `--redact` (remove personal data),
`--include /path/one,/path/two`, `--output <path>`, `--help`. As root it also
includes full profile details and every login and background item.

</details>

### Merge logs into one timeline

**Merge Logs…** on the start screen sorts two or more logs together by time, with
a **Source** column. Handy for seeing how an install, an enrollment, and a policy
run lined up.

### Export and share

**File ▸ Export** saves the **full log**, the **lines you filtered to**, your
**bookmarked lines**, a **PDF report**, or a **clip** (`.miloclip`: a few lines
plus your notes). Press Space on a clip or a `.log` in Finder to preview it with
**Quick Look**.

### Remove personal data

Every export, and **Collect All Logs**, has a **Remove personal data** checkbox.
It starts unchecked, so you decide each time.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/export-options-dark.webp">
    <img alt="The Remove personal data options in the save dialog" src=".github/images/export-options-light.webp" width="520">
  </picture>
</p>
<p align="center"><em>The options under every export's save dialog</em></p>

Each value becomes a placeholder. The same value always gets the same one, so
you can still follow a machine or address through the log:

<table>
<tr>
<td align="center" width="50%">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/redact-before-dark.webp">
    <img alt="A log with real IP addresses" src=".github/images/redact-before-light.webp">
  </picture>
  <p align="center"><em>Before</em></p>
</td>
<td align="center" width="50%">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/redact-after-dark.webp">
    <img alt="The same log with [IP-1] and [IPv6-1] placeholders" src=".github/images/redact-after-light.webp">
  </picture>
  <p align="center"><em>After</em></p>
</td>
</tr>
</table>

GUIDs are off by default, since policy and app IDs are usually what you need.
It's best effort, so look the file over before sharing it.

### Logs only an admin can read

They stay on the start screen with a lock. Click one and choose **Unlock**: MILO
asks for your password once and opens a read-only copy.

### Tabs

**⌘T** opens a new tab. Right-click a log ▸ **Open in New Tab**.

---

## Make It Yours

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/theme-dark.webp">
    <img alt="MILO with the Catppuccin theme" src=".github/images/theme-light.webp" width="700">
  </picture>
</p>
<p align="center"><em>The Catppuccin theme, in its light and dark versions</em></p>

In **Settings (⌘,)**:

- **Theme**: 21 built-in themes, each with a light and a dark version. A theme
  colors the whole window. Every built-in meets WCAG contrast, so it stays easy
  to read.
- **Appearance**: Match System, Light, or Dark.
- **Use custom colors**: change any color yourself, then **Save as Theme…**.
  **Keep text readable** fixes colors that are too faint.
- **Import…** iTerm2 color schemes (`.itermcolors`, from
  [iterm2colorschemes.com](https://iterm2colorschemes.com)). **Browse Themes…**
  shows the themes folder and the file format.
- **Log Text**: the font and size of the log (**⌘+** / **⌘−**).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/settings-dark.webp">
    <img alt="MILO Settings with the Catppuccin theme" src=".github/images/settings-light.webp" width="380">
  </picture>
</p>
<p align="center"><em>Settings: font, appearance, theme, and your own colors</em></p>

The **View** menu has the rest: columns, date and time format, time since the
previous line (`+3s`), line numbers, coloring whole rows, the color map in the
scrollbar, day dividers, wrapping, and row spacing.

---

## Templates: Teach MILO Any Log

A **template** is a small `.json` file that tells MILO how to read one kind of log:
how to spot it, how to split lines into columns, and which lines are errors. All 80+
built-in ones live in [`Templates/`](Templates), one folder per company.

**Make your own:** **Templates ▸ Open Templates Folder**, save a `.json` there (copy one
that looks close), then **Templates ▸ Reload Templates** (**⇧⌘R**). To tweak a built-in
one, choose **Templates ▸ Edit Current Template…**. Your edits survive updates.

**Share it:** open a pull request adding it to `Templates/<company>/`. It's checked
automatically, and once merged **every MILO gets it within a day** (and in the next
release). See the [template guide](Templates/README.md).

**Don't know how to write one?** [Request a template](https://github.com/MACE-App/MILO/issues/new?template=template-request.yml)
and paste 10–20 sample lines from the log (export them from MILO with **Remove
personal data** ticked). We'll write it, and it reaches everyone the same way.

<details>
<summary>Template updates and MDM</summary>

Once a day, at launch, MILO downloads templates that are new or changed in this repo,
checks them, and uses them. Nothing about you or your logs is sent. **Settings ▸
Templates ▸ Check Now** checks right away. To turn it off for a fleet:

| Domain | Key | Type | Value |
| --- | --- | --- | --- |
| `com.milo.app` | `autoUpdateTemplates` | Boolean | `false` |

</details>

<details>
<summary>A complete template, explained</summary>

Say your script writes lines like this:

```
2026-12-01 09:14:02 [ERROR] Could not reach server
2026-12-01 09:14:05 [INFO]  Policy "Install Chrome" started
```

This template turns them into columns, colors errors red, and adds a **Policy**
chip you can click:

```json
{
  "id": "myscript",
  "name": "My Script",
  "vendor": "acme",
  "detect": ["myscript"],
  "paths": ["/var/log/myscript.log"],
  "linePattern": "^(?<time>\\S+ \\S+) \\[(?<level>\\w+)\\]\\s+(?<message>.*)$",
  "columns": [
    { "field": "time",    "title": "Time",  "width": 150, "secondary": true },
    { "field": "level",   "title": "Level", "width": 70,  "badge": true },
    { "field": "message", "title": "Message" }
  ],
  "levelField": "level",
  "levels": {
    "ERROR": { "severity": "error" },
    "WARN":  { "severity": "warning" },
    "INFO":  { "severity": "info" }
  },
  "rules": [
    { "contains": ["policy"], "severity": "info", "label": "Policy", "color": "blue" }
  ]
}
```

| Part | What it means |
| --- | --- |
| `vendor` | The company it's for, lowercase. Also its folder in `Templates/` |
| `detect` | Words that show up in this kind of log, so MILO recognizes it |
| `paths` | Where the log usually lives, so it's on the start screen (optional) |
| `linePattern` | A regex that splits each line into named pieces, like `(?<time>…)` |
| `columns` | Which pieces to show. `"hidden": true` hides one; `"badge": true` shows it as a tag |
| `levelField` + `levels` | Map the log's own levels (ERROR, WARN…) to severities |
| `rules` | If a line contains these words, give it a severity, a `label` (a chip), and a `color`. First match wins. |

**Severities:** `error`, `warning`, `success`, `info`, `debug`, `normal`.
**Colors:** `red`, `orange`, `yellow`, `green`, `blue`, `teal`, `purple`, `gray`, and more.

**Tip:** put "harmless" rules first, like
`{ "contains": ["expected error"], "severity": "debug", "label": "Note" }`, to keep
known noise out of your error count. The easiest start is copying a
[built-in template](Templates) that looks close.

</details>

---

## Keyboard Shortcuts

<details>
<summary>Show all shortcuts</summary>

| Shortcut | What it does |
| --- | --- |
| **⌘O** | Open a log |
| **⌘T** | New tab |
| **⌥⌘O** | Merge logs into one timeline |
| **⌘F** | Search (on the start screen: search this Mac's logs) |
| **⌘G** / **⇧⌘G** | Next / previous match |
| **⌘E** / **⇧⌘E** | Next / previous error or warning |
| **⌥⌘E** | Show only errors & warnings |
| **⌥⌘K** | Clear all filters |
| **⌘L** / **⌥⌘L** | Go to line / time |
| **⌘B** | Bookmark selected lines |
| **⌘J** / **⇧⌘J** | Next / previous bookmark |
| **⌘↑** / **⌘↓** | Top / bottom of the log |
| **⇧⌘↑** / **⇧⌘↓** | Previous / next day |
| **Return** | Details for the selected line |
| **⌥⌘C** | Copy selected lines for a ticket |
| **⌥⌘R** | Collapse repeats |
| **⇧⌘M** | Top messages |
| **⇧⌘F** | Focus mode (**Esc** leaves it) |
| **⌘R** | Reload the log |
| **⇧⌘H** | Start screen without closing the log |
| **⌘+** / **⌘−** / **⌘0** | Bigger / smaller / normal text |
| **⇧⌘R** | Reload templates |
| **⌘W** | Close the log |

</details>

---

## Feedback

Found a bug or have an idea? [Open an issue](https://github.com/MACE-App/MILO/issues).
If MILO doesn't recognize a log you use, share a few sample lines and it may
become a built-in template, or [add the template yourself](#templates-teach-milo-any-log).

## About the Developer

**Cody Keats**, Mac Admin & Developer · [Website](https://codykeats.com) · [GitHub](https://github.com/cocopuff2u)

[MIT License](https://github.com/MACE-App/MILO/blob/main/.github/LICENSE)
