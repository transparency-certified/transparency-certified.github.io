---
title: "For consumers"
---

% The signature checks below are adapted from the SIVACOR documentation,
% https://docs.sivacor.org/keys (and the FAQ, "What can I do with the TRO files?"),
% as of 2026-11-26 (sivacor-documentation 607fde1). Keep in sync.

A TRO is meant to be checked by anyone who receives it: a journal, a reader, a replicator, or another system. This page explains what a consumer can verify, and how, using [`tro-utils`](https://github.com/transparency-certified/tro-utils) or plain GnuPG.

A TRO can be verified on three levels:

1. **Who signed it.** The declaration's signature matches a key that the issuing organization (the TRS) publishes.
2. **When it was signed.** A trusted timestamp proves that the declaration and its signature existed at a given time.
3. **What it covers.** The files you hold match the SHA-256 hashes recorded in one of the TRO's arrangements.

None of these checks requires re-running the code. A TRO comes with the declaration (`.jsonld`), its detached signature (`.sig`) and the timestamp response (`.tsr`). In the commands below, `tro.jsonld` stands for the declaration.

:::{note} Example: SIVACOR packages
Packages verified by [SIVACOR](https://sivacor.org) contain a `tro` folder with these three files, named `tro-<id>.jsonld`, `tro-<id>.sig` and `tro-<id>.tsr`. The project files are in the `project/` folder.
:::

## Installing `tro-utils`

```bash
pip install tro-utils
```

or

```bash
pipx install tro-utils
```

The signature check below needs `tro-utils` 0.5.3 or later.

## Who signed it: checking the signature

The TRO carries a copy of the signer's public key (`trov:publicKey`), but that copy cannot vouch for itself: anyone can sign a declaration with a key of their own and embed that key. To know that a TRO was signed by a given organization, check its signature against the key that organization publishes **outside** the TRO, and compare the key's fingerprint, not its name or e-mail address.

:::{warning}
Do not check the signature with the key embedded in the TRO (`trov:publicKey`). That only shows that the declaration, its signature and the embedded key agree with each other, which a forged TRO also achieves.
:::

### With `tro-utils`

A TRS can publish a machine-readable list of the keys it has signed with, and when. Check the signature against that list:

```bash
tro-utils verify-signature tro.jsonld --trs-keys <trs-keys>.json
```

The key list vouches for the key's fingerprint, so `tro-utils` can take the key itself from the TRO. It also checks the trusted timestamp and judges the key as it stood at that time, so a TRO stays verifiable after its key is retired. To take the key from the TRS's published key file instead of the TRO, add `--keyring <trs-key>.asc`.

::::{note} Example: SIVACOR signature check with `tro-utils`
SIVACOR publishes its signing key, its fingerprint, and its key list on its [Signing key](https://docs.sivacor.org/keys) page.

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

TROs that SIVACOR made until about the end of March 2026 use an earlier draft of the TRO vocabulary; their declaration has no `trov:vocabularyVersion`. Current versions of `tro-utils` cannot read them. Check their signature with GnuPG, as below; the signature is just as valid.
::::

### With GnuPG alone

Without `tro-utils`, use `gpgv` with a keyring holding only the TRS's key, so that nothing is imported into your own keyring and no other key can satisfy the check:

```bash
gpg --dearmor < <trs-key>.asc > trs-key.gpg
gpgv --keyring ./trs-key.gpg tro.sig tro.jsonld
```

The `./` matters: without it, `gpgv` looks for the keyring in its own home directory. Compare the fingerprint `gpgv` prints with the one the TRS publishes. `Good signature` means the declaration is exactly as it was signed; any change to it, down to a single byte, makes the check fail.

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

`gpgv` does not look at the trusted timestamp (the `.tsr` file). Check it with `tro-utils`:

```bash
$ tro-utils verify-timestamp tro.jsonld
   ...
   Verification: OK
```

A warning that the timestamp authority's certificate "is not a CA cert" can be ignored; what matters is `Verification: OK`. This shows that the declaration and signature have not changed since they were timestamped. It does not show *who* signed them; that is the signature check above. The timestamp is what keeps a TRO verifiable after the key that signed it is retired, or even revoked: it proves the signature existed while the key was still trustworthy.

:::{note} Example: SIVACOR timestamp check

```bash
tro-utils verify-timestamp tro/tro-<id>.jsonld
```

:::

## What it covers: checking the package

The `verify-package` command checks a replication package (a directory or `.zip`) against the hashes stored in the TRO's arrangements. Without `-a`, every arrangement is tried; with `-a` and `-v`, a single arrangement is checked and differences are listed file by file.

```bash
tro-utils verify-package tro.jsonld <package>
```

The figure below shows real `tro-utils` output for a toy package: first unmodified, then after a single number in an output table was changed.

```bash
$ tro-utils verify-package toy_tro.jsonld pkg -a arrangement/1 -v
```

:::{figure} ../figs/tro-verify.png
:width: 90%
:alt: Two terminal sessions. (a) Verified TRO: tro-utils verify-package confirms that arrangement/1 matches the package contents of pkg, and verify-timestamp reports Verification OK for the RFC 3161 timestamp and GPG signature. (b) Modified output detected: the same verify-package command fails with Mismatched Files Found, listing table1.csv with expected hash sha256:64f98a5ad and actual hash sha256:fce44385e.

Verifying a TRO with `tro-utils`: (a) the package matches the signed arrangement; (b) a modified output file is detected.
:::

:::{note} Example: SIVACOR package check

```bash
$ tro-utils verify-package tro/tro-<id>.jsonld project/
Verifying that arrangement 'arrangement/0' matches package contents of 'project/' ✗
Verifying that arrangement 'arrangement/1' matches package contents of 'project/' ✓
```

The TRO records two arrangements, and only `arrangement/1` matches the files in `project/`. That is expected: in SIVACOR, `arrangement/0` holds the files as uploaded, before the code ran, and `arrangement/1` the files after it ran.
:::

## What the checks do not tell you

A TRO that passes all three checks shows that the organization ran the process it describes, on the files it lists, at the time it states. It does not assert that the analysis is scientifically correct, nor that the package is complete relative to the article. See [What a TRO does not assert](how.md#what-a-tro-does-not-assert).
