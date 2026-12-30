# Publishing a scheme

Part of the `union-dashboards` skill. Do not build from this file until the person has explicitly
asked ("publish it"). Until then use it only to understand and answer.

Publishing puts the scheme folder on Union as the next version of the artifact `scheme-<name>` and
deploys the app `scheme-<name>`, which shows that version. Earlier versions stay; dashboards
already built are not touched.

## Steps

1. **Tools.** If `dashboards/_tools/` does not exist in the project, copy `templates/tools/` there.
   They are small scripts the person can read and rerun.
2. **Folder.** New scheme: copy `templates/scheme/` to `dashboards/schemes/<name>/`. New version:
   edit the existing folder; if it is not on this machine, fetch the latest version first:

   ```bash
   python dashboards/_tools/fetch_scheme.py "<name>" latest "dashboards/schemes/<name>"
   ```

   Then fill `scheme.json`, write `.streamlit/config.toml` from it and rewrite `README.md`, as
   `scheme-format.md` says.
3. **Check locally**, from the scheme folder, so the theme is picked up:

   ```bash
   cd "dashboards/schemes/<name>" && python -c "
   from streamlit.testing.v1 import AppTest
   at = AppTest.from_file('preview.py', default_timeout=30).run()
   assert not at.exception, [e.message for e in at.exception]
   print([(m.label, m.value) for m in at.metric])"
   ```

   Pass: no exception, and the card values are formatted as the scheme says.
4. **Publish**, from the project root:

   ```bash
   python dashboards/_tools/publish_scheme.py "dashboards/schemes/<name>"
   ```

   It works out the next version, writes it into `scheme.json`, uploads the folder (as a task on
   this machine, so `.streamlit/` keeps its place), creates the artifact version and deploys the
   scheme app pinned to it. It prints `{"artifact", "version", "url"}`. The upload and later
   downloads read and write storage with the person's own cloud credentials; if they fail, show
   the error as it is.
5. **Check on Union**: `flyte get app "scheme-<name>"` shows the app, and the artifact has the new
   version (`flyte get artifact "scheme-<name>"`).
6. **Report**: the app link, "published as <name> vN", what was left out, and that dashboards built
   from now on start from vN unless they say otherwise.

The first publish builds the app image (about a minute); later ones reuse it.

## Listing schemes

Reading only, no go-ahead needed:

```bash
flyte get artifact --search scheme-
```

Each scheme's versions: `flyte get artifact "scheme-<name>"`. Its app: `flyte get app "scheme-<name>"`.

## Names and versions

- Schemes live in the project and domain in `.flyte/config.yaml`. Another project sees its own
  schemes only; to use one there, publish it there.
- Versions are `v1`, `v2`, … and never change once published. Anyone who can write to the project
  can publish the next version of any scheme.
- Publishing a version number that already exists is refused by Union; the tool counts the
  existing versions first.
