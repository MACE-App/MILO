# MILO Templates

Every template MILO knows lives here, one folder per company (the template's
`vendor`). When a pull request is merged, **MILO picks the template up within a
day** (Settings ▸ Templates ▸ *Get new and updated templates automatically*),
and it ships in the next release.

**Not sure how to write one?** [Request a template](https://github.com/MACE-App/MILO/issues/new?template=template-request.yml)
with 10–20 sample lines from the log, and it'll be made for you.

## Add or improve a template

1. **Write it and try it in MILO.** Choose **Templates ▸ Open Templates Folder**,
   save your `.json` there, then **Templates ▸ Reload Templates** (⇧⌘R) and open
   your log. To improve an existing one, open its log and choose
   **Templates ▸ Edit Current Template…**.
2. **Check it.** MILO tells you about problems when it loads the template, or run:

   ```sh
   "/Applications/MILO.app/Contents/MacOS/MILO" templates check path/to/your-template.json
   ```
3. **Open a pull request** that adds it to `Templates/<vendor>/`, for example
   `Templates/jamf/jamf.json`. Paste 5–10 sample lines from the log in the
   description, with anything private removed (MILO's **File ▸ Export** can do
   that: tick **Remove personal data**).

A check runs on every pull request, and the same check MILO uses has to pass
before it can be merged.

## Rules

- One template per file, ideally named after its `id` (`jamf.json` for `"id": "jamf"`).
- In a folder named exactly like its `"vendor"` (lowercase, e.g. `microsoft`).
- `id` is unique across all templates, and never changes once merged.
  Users' customized copies are matched by it.
- Only `.json` files go in this folder.
- Needs a feature from a newer MILO? Add `"minAppVersion": "1.2"` so older versions
  keep using what they have.

## What a template looks like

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
| `detect` | Words that show up in this kind of log, so MILO recognizes it |
| `paths` | Where the log usually lives, so it's on the start screen (optional) |
| `linePattern` | A regex that splits each line into named pieces, like `(?<time>…)` |
| `columns` | Which pieces to show. `"hidden": true` hides one; `"badge": true` shows it as a tag |
| `levelField` + `levels` | Map the log's own levels (ERROR, WARN…) to severities |
| `rules` | If a line contains these words, give it a severity, a `label` (a chip), and a `color`. First match wins. |

**Severities:** `error`, `warning`, `success`, `info`, `debug`, `normal`.
**Colors:** `red`, `orange`, `yellow`, `green`, `mint`, `teal`, `cyan`, `blue`,
`indigo`, `purple`, `pink`, `brown`, `gray`.

**Tip:** put "harmless" rules first, like
`{ "contains": ["expected error"], "severity": "debug", "label": "Note" }`, to keep
known noise out of the error count. The quickest start is copying a template
here that looks close to your log.
