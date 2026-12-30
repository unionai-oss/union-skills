# Scheme format

Part of the `union-dashboards` skill. Do not write or publish from this file until the person has
explicitly asked ("publish it"). Until then use it only to understand and answer.

## The folder

A scheme is a folder in the person's project, `dashboards/schemes/<name>/`, started from
`templates/scheme/`:

```text
<name>/
├── scheme.json            the scheme in plain fields (below); the source of truth
├── .streamlit/config.toml the same colours and font as a Streamlit theme
├── scheme_ui.py           header, card row, footer and number formats, read from scheme.json
├── preview.py             the scheme app's page: every piece on fixed preview numbers
└── README.md              plain words: the inputs, what was taken, what was left out, what is open
```

Keep `scheme_ui.py` and `preview.py` as they are unless the scheme needs a layout piece they do not
have. Every dashboard started from the scheme copies `scheme.json`, `scheme_ui.py` and
`.streamlit/config.toml`, so they must work on their own.

## `scheme.json`

The template holds every field. Fill what the inputs give; leave the rest empty, which means
"Streamlit's default".

| Field | Meaning |
|---|---|
| `name` | kebab-case, at most 40 characters; the artifact and the app are `scheme-<name>` |
| `version` | written by the publish tool (`v1`, `v2`, …); never set by hand |
| `description` | one line for the artifact |
| `sources` | the inputs, e.g. `{"type": "powerbi_theme", "file": "Finance.json"}` |
| `colors.primary` | emphasis: the one number that answers the question, links, the active filter |
| `colors.background`, `surface`, `text` | page, panels and cards, body text |
| `colors.good`, `neutral`, `bad` | only where the data has a target or a threshold |
| `colors.series` | chart colours in order |
| `colors.dark` | the same keys for a dark variant; empty means light only |
| `numbers` | `locale`, `currency`, `card_decimals`, `chart_decimals`, `percent_decimals`, `abbreviate_from` |
| `layout` | `max_cards_per_row` (default 4), `filters` (`sidebar`) |
| `text` | `font` (as intent; the container renders a fallback if it is missing), `title_case` |
| `footer` | which of source, updated time and "started from" the footer shows |

Rules:

- Colour carries meaning or marks a real threshold. Never colour every card with `primary`.
- A written description wins over a theme JSON where they disagree; say which way you went in the
  sketch's **Open** line and in `README.md`.
- Dark mode only when the inputs give one. Do not derive it.

## `.streamlit/config.toml`

Write it from `scheme.json` every time `scheme.json` changes. Streamlit 1.69 reads these keys:

| `scheme.json` | `[theme]` key |
|---|---|
| `colors.primary` | `primaryColor` |
| `colors.background` | `backgroundColor` |
| `colors.surface` | `secondaryBackgroundColor` |
| `colors.text` | `textColor` |
| `colors.good` / `neutral` / `bad` | `greenColor` / `orangeColor` / `redColor` |
| `colors.series` | `chartCategoricalColors` (a list) |
| `text.font` | `font` (with a generic fallback, e.g. `"Segoe UI, sans-serif"`) |
| `colors.dark.*` | the same keys under `[theme.dark]` |

Streamlit finds the file only in the folder it is started from, which is why the preview and the
dashboard apps start from the folder that holds `.streamlit/`.

## From a Power BI theme JSON

| Theme JSON | Scheme field | Say |
|---|---|---|
| `name` | `sources[].theme_name` | the scheme's name comes from the person, not the theme |
| `dataColors` | `colors.series` | all kept, in order |
| `good`, `neutral`, `bad` | `colors.good` / `neutral` / `bad` | kept; used only against a target |
| `maximum`, `center`, `minimum`, `null` | — | left out: gradient colouring is set per chart |
| `background` | `colors.background` | kept |
| `foreground` (or `firstLevelElements`) | `colors.text` | kept |
| `secondaryBackground` (or `thirdLevelElements`) | `colors.surface` | kept |
| `secondLevelElements`, `fourthLevelElements` | — | left out: secondary text uses Streamlit's own |
| `tableAccent`, `hyperlink`, `visitedHyperlink` | — | left out: links and tables follow `primary` |
| `textClasses.*.fontFace` | `text.font` | kept as intent |
| `textClasses.*.fontSize` | — | left out: Streamlit sizes are relative |
| `visualStyles` | — | left out, naming the visual types it styled (slicer, gauge, …) |

Every key in the input is either taken or named as left out, in the sketch and in `README.md`.
