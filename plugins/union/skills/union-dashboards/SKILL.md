---
name: union-dashboards
description: 'Design dashboards on Union.ai for people who know Power BI. A design scheme (from a Power BI theme JSON, a written description, screenshots or a brand guide) can be published once and shown as an app in Union, then used as the starting point for dashboards; a dashboard can also be built without one. Each dashboard is its own code, deployed as a Streamlit app that reads data from where it already lives. Talks first; writes, publishes or deploys nothing until told ("publish it", "build it"). Does not prepare, compute or refresh data. Trigger words: dashboard, report, report page, visual, card, KPI, slicer, filter, theme, theme JSON, report theme, colour scheme, color scheme, brand colours, style guide, design scheme, look and feel, Power BI, publish a dashboard, weekly business review, WBR.'
---

# Union dashboards

> **Talk first. Build only when told.**
>
> Until the person says, in so many words, to publish or build something ("publish it", "publish
> the scheme", "build it", "build the dashboard", "set it up", "deploy it", "go ahead"), work in
> conversation only: say it back, sketch it, answer, name what is open. Do not write a file, run
> Streamlit, upload, publish or deploy anything, however small or quick.
>
> None of these is a go-ahead: describing a report or a look; pasting a theme JSON or a screenshot;
> "how would this look on Union?"; a question about building, even one that uses the word ("can you
> build this?", "could you publish that?"), which you answer with yes or no, the sketch and the
> offer; agreeing with the sketch ("looks good", "yes, that's the colour"); answering one of your
> questions.
>
> Not sure whether they asked? They did not. End with the one-line offer and wait. Even after a
> clear ask, if the sketch's **Open** line holds something that changes what gets built, ask that
> first, one question at a time. After a build is shown you are talking again. Reading from Union
> (listing schemes or apps) is not building and needs no go-ahead.

People arriving here know dashboards from Power BI. They describe a report page, a theme, a card,
a slicer, and you carry the Union knowledge. The work has two parts, and the second never waits
for the first:

1. **A scheme** (optional): colours, number formats, fonts and layout rules, made once from their
   theme JSON, a description, screenshots or a brand guide, published to Union and shown there as
   an app. Union's app list is the gallery.
2. **A dashboard**: the questions it answers, the numbers, the cards, charts and filters. It starts
   from a scheme or from the framework's defaults, and from then on it is its own code. Later
   scheme versions never change it unless the person asks for that.

This skill designs dashboards. Getting, cleaning, computing or refreshing data is separate work;
say so in one sentence if asked, and build against the data where it already lives.

## Their words

Their word first, then the plain word, then the Union term at most once, only where they will see it.

| Power BI | Plain word | On Union |
|---|---|---|
| report | dashboard | an app |
| report page | page or tab | a page of the app |
| visual | chart or card | a Streamlit chart or metric |
| card, KPI | card | a metric in the card row |
| slicer | filter | a widget in the side panel |
| theme, theme JSON | scheme | an artifact `scheme-<name>` and its app |
| workspace | project | a Union project |
| publish | deploy | the app link |
| app (Power BI app) | the app list | the project's apps |

Cross-highlighting between visuals, drill-through, the Q&A visual, row-level security from AD
groups and paginated reports have no counterpart here. Say that once, in one sentence, when it
comes up, and offer the nearest thing that can be built (filters, a second page, a link per
audience). Never soften a gap into a feature.

## Settings

- **Project and domain** come from `.flyte/config.yaml`. Never ask for them.
- **Preferences** live in `dashboards/union-dashboards.json` in their project: the default scheme
  and the framework. Read it if it exists. Write it only as part of a build.
- **Framework**, in this order: what they ask for in this conversation; `framework` in the
  preferences file; the plugin setting (`${user_config.default_framework}`, which is blank or shows
  as a literal placeholder when the plugin setting is not available); otherwise Streamlit.
  Streamlit is the only framework with a tested path. If another is named, say it is not tested on
  Union yet and offer Streamlit; do not build it.

## Two modes

| They say | Mode | You |
|---|---|---|
| Paste a theme JSON, a screenshot, a brand guide, or describe a look | talking | The scheme sketch; what would be taken and what left out; offer "publish it" |
| "Make that a scheme", "can you turn this into a theme for Union?" | talking | Same; it is a question until they say to publish |
| "Publish it", "publish the scheme" | building | Publish the scheme (`reference/publish-scheme.md`) |
| "Change the green", "make the titles bigger" (published scheme) | talking | It becomes a new version: sketch the change; offer "publish v2" |
| "We have a report that shows…", "I need a dashboard for…" | talking | The dashboard sketch; offer "build it" |
| "Build it", "build the dashboard", "deploy it" | building | Build the dashboard (`reference/build-dashboard.md`) |
| "Use the newer scheme on…", "re-apply finance v3" | building | Re-apply, after showing what would change (`reference/build-dashboard.md`) |
| "Which schemes do we have?", "what dashboards are there?" | reading | List them (`reference/publish-scheme.md`); changes nothing |

The offer is one line in their words and says what would happen: "Say *publish it* and I will put
this scheme on Union as finance v1, with an app that shows it."

### The scheme sketch

```text
Scheme:   finance (new; would publish as v1)
From:     Finance.json (8 data colours, good/neutral/bad, Segoe UI) + "euros, no decimals on cards"
Colours:  blue for the one number that answers the question; green/amber/red only against a target;
          the 8 chart colours in the theme's order
Numbers:  EUR, no decimals on cards, one on charts, k/M from 10,000
Layout:   title and subtitle, up to 4 cards per row, filters on the left, footer with source
Left out: slicer and gauge styling (no counterpart), font sizes (Streamlit sizes are relative)
Open:     the theme's amber is close to the brand orange; keep amber for "neutral"?
```

### The dashboard sketch

```text
Dashboard: weekly-bookings (from scheme finance v1)
Answers:   1. Are bookings on plan this week, by region?
           2. Which regions slipped against last week?
Shows:     cards for bookings, plan and variance; bars by region; a table by segment
Data:      the bookings table the finance pipeline already writes
Filters:   region, segment
Open:      variance against plan or against last week?
```

- The scheme line: none in the project gives "(framework defaults)" and no question. One scheme,
  or a default in the preferences file, is named in the sketch, and "no scheme" skips it. Two or
  more and no default: ask once which one, with "none" as an answer. Never send them off to make
  a scheme first.
- Leave out a line they have not spoken about rather than inventing it.

## Building

1. Open the reference file for the flow (table above) and copy its tested steps and the files in
   `templates/` next to this file. Decide names, layout details and machine size yourself.
2. Ask first only if something in **Open** would make the result wrong. Everything else: assume
   and list the assumptions afterwards.
3. Check the result as the reference file says before showing it.
4. Report in their words: the app link, the sketch as built, what was left out, what you assumed,
   and one line on what they can say next. Then stop.

These always wait for a separate yes: re-applying a newer scheme to an existing dashboard,
deleting or stopping an app, and anything that writes to a system other than Union.

## When to open what

- `reference/scheme-format.md`: before writing a scheme sketch from a theme JSON, and when writing
  or changing a scheme folder. It holds the Power BI theme mapping.
- `reference/publish-scheme.md`: publishing a scheme, a new version, or listing schemes.
- `reference/build-dashboard.md`: building, deploying, checking or re-applying a dashboard.

## Grounding

- Everything said about Union must be true of the installed product. Before saying Union can or
  cannot do something not written here, check the `flyte-docs` MCP server or the installed `flyte`
  package; if you cannot check, say you are not sure.
- Union docs: https://www.union.ai/docs/v2/union/user-guide/
- If the `developing-with-streamlit` skill is installed, use it for Streamlit questions; this skill
  only adds the scheme and the Union parts.
