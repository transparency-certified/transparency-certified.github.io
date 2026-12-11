---
title: "Sample TRS landing page with trs-template"
---

:::{note} Draft, not published
This page is excluded from the site build (see `exclude` in `myst.yml`). It was taken out of the [provider tutorial](provider-tutorial.md) while we consider whether it belongs in the README of [trs-template](https://github.com/transparency-certified/trs-template) instead.
:::

A TRS should publish its description, and a way to confirm that the public key in its TROs is its own. [trs-template](https://github.com/transparency-certified/trs-template) is a small Flask app that does this: it lists the TROs, and shows the TRS description and the fingerprint and public key of the signing key.

This page continues the [provider tutorial](provider-tutorial.md). It uses its settings (`$PROJBASE`, `$TRS_LOCATION`, `$GPG_FINGERPRINT`) and the signed TRO it creates. In the tutorial's container, the server is reachable from the host only if the container was started with the port published: add `-p 5000:5000` to its `docker run` command.

:::{admonition} Example: Publishing TROs and TRS all-in-one
:class: attention

Download the app and install its requirements in a separate virtual environment:

```bash
WEBBASE=$PROJBASE/trs-template
cd $PROJBASE
git clone --branch v1.1.0 https://github.com/transparency-certified/trs-template
python3 -m venv ~/server-env
source ~/server-env/bin/activate
```

(All subsequent prompts should show `(server-env)`.)

```bash
cd $WEBBASE
python3 -m pip install -r requirements.txt
```

**Publishing TROs**

Copy the TROs to the web server directory:

```bash
cp $PROJBASE/sample_tro-*  $WEBBASE/data/
```

Start the web server:

```bash
source ~/server-env/bin/activate
cd $WEBBASE
python3 app.py
```

The web server is available at `http://localhost:5000/`. Stop it with {kbd}`Ctrl+C`.

The server reads the TRS description from `$TRS_LOCATION` and shows the key named by `$GPG_FINGERPRINT`, both set in the tutorial. It looks for the key in your default GnuPG directory; set `GNUPGHOME` if you keep it elsewhere.

For each TRO, the page says whether the public key inside it is the server's key. A TRO carries the key it was signed with, so anyone checking it needs a source outside the TRO to confirm that the key is yours; this page, with the key's fingerprint, is that source.

![The sample web server, listing one TRO with links to its declaration, signature and timestamp, followed by the server's identifier, capabilities, description and key](../figs/flask-sample-server-1.png)

:::
