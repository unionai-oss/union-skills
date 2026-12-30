# Building a dashboard

Part of the `union-dashboards` skill. Do not build from this file until the person has explicitly
asked ("build it"). Until then use it only to understand and answer.

A dashboard is a folder of its own, `dashboards/<dashboard>/`, deployed as the app `<dashboard>`.
It starts from a scheme version or from the framework's defaults, and from then on its files are
its own: edit them freely.

```text
dashboards/<dashboard>/
├── app.py                 the dashboard, from templates/dashboard/app.py
├── deploy.py              its app definition, from templates/dashboard/deploy.py
├── scheme.json            ┐
├── scheme_ui.py           │ copied from the scheme (or templates/scheme/ without one)
├── .streamlit/config.toml ┘
├── scheme-base/           an untouched copy of the scheme version it started from
└── dashboard.json         {"name", "started_from": {"scheme", "version"} or null, "questions"}
```

## Steps

1. **Start the folder.**
   - With a scheme: fetch the version into a temporary folder and copy it in.

     ```bash
     python dashboards/_tools/fetch_scheme.py "<scheme>" "<version-or-latest>" "<tmp-folder>"
     ```

     Copy `scheme.json`, `scheme_ui.py` and `.streamlit/config.toml` into the dashboard folder,
     and the whole fetched folder to `scheme-base/`.
   - Without one: copy the same three files from `templates/scheme/`; no `scheme-base/`.
   - Copy `templates/tools/` to `dashboards/_tools/` first if it is not there.
2. **Write `app.py`** from the template: the title, the questions as the subtitle, the cards
   (`kpi_row`), charts and filters from the sketch, and `footer(source=...)`. Use the helpers in
   `scheme_ui.py` for every number shown.
3. **Connect the data** in `load_data()`: read it from where it already lives. If the app needs a
   Union artifact, add it to `deploy.py` as a `Parameter` with `ArtifactValue(...)`, `mount=` and
   `env_var=`; the variable holds the mounted file's path. Keys go in with `flyte create secret`,
   typed by the person, and into `deploy.py` as `secrets=[flyte.Secret(...)]`.
4. **Set the name** in `deploy.py` (`name="<dashboard>"`, kebab-case) and write `dashboard.json`.
5. **Check locally**, from the dashboard folder, with whatever the data needs set in the
   environment:

   ```bash
   cd "dashboards/<dashboard>" && python -c "
   from streamlit.testing.v1 import AppTest
   at = AppTest.from_file('app.py', default_timeout=60).run()
   assert not at.exception, [e.message for e in at.exception]
   print([(m.label, m.value) for m in at.metric])"
   ```

   Pass: no exception; the cards show the numbers the data holds; the footer names the source.
6. **Deploy**, from the project root:

   ```bash
   python "dashboards/<dashboard>/deploy.py"
   ```

   It prints the link. `deploy.py` roots the code bundle at its own folder, so `app.py`,
   `scheme_ui.py`, `scheme.json` and `.streamlit/config.toml` sit side by side in the container and
   the theme is found.
7. **Check on Union**: `flyte get app "<dashboard>"` reaches "Service is ready". If it does not,
   read `flyte.remote.App.get("<dashboard>").show_logs()`, fix, redeploy.
8. **Report**: the link, the sketch as built, what it started from, assumptions. A screenshot is
   optional; never say the page was looked at unless it was.

## Re-applying a newer scheme

Only on an explicit ask, and only after showing what would change.

1. Fetch the target version into a temporary folder.
2. Compare `scheme-base/` (what the dashboard started from) with the target: that is the scheme's
   change. Show it as a short list in their words.
3. On a yes, apply that change to the dashboard's `scheme.json`, `scheme_ui.py` and
   `.streamlit/config.toml`. Where the dashboard edited the same lines, keep the dashboard's edit
   and list it as a conflict.
4. Replace `scheme-base/` with the target, update `dashboard.json`, run steps 5 to 7, report.
