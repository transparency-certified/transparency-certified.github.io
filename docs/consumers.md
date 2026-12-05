---
title: "For consumers"
---


A TRO is meant to be verifiable by anyone: a journal verifying compliance with a policy; a reader of the article, wishing to assess the credibility of the research; a researcher who wants to build on the replication package and extend it, but wants to be sure it is worth it. We define these as the "**consumers**" of a TRO. This page explains what a consumer can verify, and how. We illustrate this using the first-party tool [`tro-utils`](https://github.com/transparency-certified/tro-utils), but other tools may also be created, and some scenarios can be verified directly with cryptographic software like GnuPG.

## Levels of verification

A TRO can be verified on three levels:

1. **Who signed it.** The [declaration](how.md#tro-declaration)'s [signature](how.md#tro-signature) matches a key that the issuing organization, which controls the TRS, publishes.
2. **When it was signed.** A trusted [timestamp](how.md#tro-timestamp) proves that the contents, the declaration, and its signature existed at a given time.
3. **Whether it was manipulated.** The files a consumer sees  match the (unmodified) cryptographic hashes recorded in one of the TRO's arrangements. All files that were used to produce the package are present; only a few files have been removed intentionally, and are recorded as such.

None of these checks requires re-running the code. A TRO comes with the declaration (`.jsonld`), its detached signature (`.sig`) and the timestamp response (`.tsr`); see the [example TRO file layout](how.md#tro-file-layout), and [TRO packages](https://transparency-certified.github.io/trace-specification/docs/tro-packages#package-contents) in the specification. In the commands below, `tro.jsonld` stands for the declaration.

:::{note} Example: SIVACOR packages
Packages verified by [SIVACOR](https://sivacor.org) contain a `tro` folder with these three files, named `tro-<id>.jsonld`, `tro-<id>.sig` and `tro-<id>.tsr`. The project files are in the `project/` folder.
:::

## Who signed it: checking the signature

::::{sidebar} Installing `tro-utils`

```bash
pip install tro-utils
```

or

```bash
pipx install tro-utils
```

The signature check below needs `tro-utils` 0.5.3 or later.
::::

The TRO contains a copy of the signer's public key (`trov:publicKey`), but that copy cannot be used to verify **who** signed it: anyone can sign a declaration with a key of their own and embed that key. To know that a TRO was signed by a given organization, check its signature against the key that organization publishes **outside** the TRO, and compare the key's fingerprint, not its name or e-mail address.

:::{warning}
Do not check the signature with the key embedded in the TRO (`trov:publicKey`). That only shows that the declaration, its signature and the embedded key agree with each other, which a forged TRO also achieves.
:::

### With `tro-utils`

An organization can publish a machine-readable list of the keys it has signed with, and when. You can download the list (`<trs-keys>.json`)and check the signature against that list:

```bash
tro-utils verify-signature tro.jsonld --trs-keys <trs-keys>.json
```

The key list vouches for the key's fingerprint, so `tro-utils` can take the key itself from the TRO. It also checks the trusted timestamp, and assesses the validity of the key as at the time it was created: a TRO stays verifiable even after its key is retired. To take the key from the TRS's published key file instead of the TRO, add `--keyring <trs-key>.asc`.

::::{note} Example: SIVACOR signature check with `tro-utils`
SIVACOR publishes its signing key, its fingerprint, and its key list on its [Signing key](https://docs.sivacor.org/keys) page.[^tro-util-versions]

```bash
curl -fsSO https://docs.sivacor.org/keys/sivacor-trs-keys.json
tro-utils verify-signature tro/tro-<id>.jsonld --trs-keys sivacor-trs-keys.json
```

A valid signature looks like this:

```
Signature: OK
Signed by: Admin SIVACOR <admin@sivacor.org>
Key fingerprint: F7DB48539F207AD4612DC408D8BB2071862AFF4A
Key listed in: sivacor-trs-keys.json (current)
Timestamp: 2026-09-20T09:06:42+00:00
```

To use the published key file instead of the key in the TRO, download <https://docs.sivacor.org/keys/sivacor-trs.asc> and add `--keyring sivacor-trs.asc`.

[^tro-util-versions]: TROs that SIVACOR made until about the end of March 2026 use an earlier draft of the TRO vocabulary; their declaration has no `trov:vocabularyVersion`. Current versions of `tro-utils` cannot read them. You can install previous versions of `tro-utils` to check, or check their signature with GnuPG, as below; the signature is just as valid.

::::

### With GnuPG alone

Without `tro-utils`, use `gpgv` with a keyring holding only the organization's key. This ensures that this key, and only this key, can be used to verify the signature.

```bash
gpg --dearmor < <trs-key>.asc > trs-key.gpg
gpgv --keyring ./trs-key.gpg tro.sig tro.jsonld
```

::::{sidebar}
The `./` matters: without it, `gpgv` looks for the keyring in its own home directory. 
::::

Compare the fingerprint `gpgv` prints with the one the TRS publishes. `Good signature` means the declaration is exactly as it was signed; any change to it, down to a single byte, makes the check fail.

::::{note} Example: SIVACOR signature check with GnuPG

```bash
curl -fsSO https://docs.sivacor.org/keys/sivacor-trs.asc
gpg --dearmor < sivacor-trs.asc > sivacor-trs.gpg
gpgv --keyring ./sivacor-trs.gpg tro/tro-<id>.sig tro/tro-<id>.jsonld
```

A valid signature looks like this:

```
gpgv: Signature made ...
gpgv:                using EDDSA key F7DB48539F207AD4612DC408D8BB2071862AFF4A
gpgv: Good signature from "Admin SIVACOR <admin@sivacor.org>"
gpgv:                 aka "SIVACOR TRS <editors@sivacor.org>"
```

Compare the fingerprint with the one on SIVACOR's [Signing key](https://docs.sivacor.org/keys) page.
::::

## When it was signed: checking the timestamp

The trusted timestamp (the `.tsr` file) is checked with `tro-utils`:

```bash
$ tro-utils verify-timestamp tro.jsonld
   ...
   Verification: OK
```

::::{sidebar}
A warning that the timestamp authority's certificate "is not a CA cert" can be ignored. The timestamp authority's certificate does not need to be a CA certificate because it is only used to verify the timestamp, not to establish a chain of trust for signing the TRO.
::::

This shows that the declaration and signature have not changed since they were timestamped. It does not show *who* signed them; that was already accomplished with the signature check. The timestamp is what keeps a TRO verifiable after the key that signed it is retired, or even revoked: it proves the signature existed while the key was still trustworthy. It also shows that the declaration was not made before or after that time, which may be important.

:::{note} Example: SIVACOR timestamp check

```bash
tro-utils verify-timestamp tro/tro-<id>.jsonld
```

:::

## Checking integrity of the package

The TRACE protocol is decentralized: No organization maintains a central registry of all packages created and sealed. So it is important to verify that none of its contents have been removed, added, or manipulated since the organization that created it handed it to the author.

::::{note}
It is currently the normal process for journals to receive replication packages directly from authors, not from the organization running the code.
::::

::::{sidebar}
As of November 2026, an exception is the [World Bank Reproducible Research Repository](https://reproducibility.worldbank.org/home), which posts replication packages that were verified by the World Bank itself. World Bank reproducibility reports are not (yet) TRACE-compliant.
::::

The `verify-package` sub-command in `tro-utils`  checks a replication package (a directory or `.zip`) against the hashes stored in the TRO's arrangements. Without `-a`, every arrangement is tried; with `-a` and `-v`, a single arrangement is checked and differences are listed file by file. The latter is of interest when the focus is on the **final arrangement**, namely the one that is provided to a journal, or exported from a restricted environment. 

```bash
tro-utils verify-package tro.jsonld <package>
```

```bash
$ tro-utils verify-package toy_tro.jsonld pkg -a arrangement/1 -v
```

Note that it remains feasible in some cases (e.g., [restricted data environments](scenarios.md#scn1)) to also verify earlier arrangements, once access to the restricted data has been made available. 

### When the package is fine


:::{figure} ../figs/tro-verify-verified.png
:width: 90%
:alt: Terminal session. tro-utils verify-package confirms that arrangement/1 matches the package contents of pkg, and tro-utils verify-timestamp reports Verification OK for the RFC 3161 timestamp and GPG signature.

Verifying a TRO with `tro-utils`: the package matches the signed arrangement.
:::

### When modifications have been made

The figure below shows what is displayed when a single number in an output table was changed.

:::{figure} ../figs/tro-verify-modified.png
:width: 90%
:alt: Terminal session. The same tro-utils verify-package command fails with Mismatched Files Found, listing table1.csv with expected hash sha256:64f98a5ad and actual hash sha256:fce44385e.

Verifying a TRO with `tro-utils`: a modified output file is detected.
:::

:::{note} Example: SIVACOR package check

SIVACOR lays out files into a `project/` directory, containing the authors' code and data, and the `tro` directory, containing the TRO files. This is not required - other physical arrangements are possible.

```bash
$ tro-utils verify-package tro/tro-<id>.jsonld project/
Verifying that arrangement 'arrangement/0' matches package contents of 'project/' ✗
Verifying that arrangement 'arrangement/1' matches package contents of 'project/' ✓
```

The TRO records two arrangements, and only `arrangement/1` matches the files in `project/`. That is expected: in SIVACOR, `arrangement/0` holds the files as uploaded, before the code ran, and `arrangement/1` the files after it ran.
:::

## What the checks do not tell you

A TRO that passes all three checks shows that the organization ran the process it describes, on the files it lists, at the time it states. It does not assert that the analysis is scientifically correct, nor that the package is complete relative to the article. See [What a TRO does not assert](how.md#what-a-tro-does-not-assert).
