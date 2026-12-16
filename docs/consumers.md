---
title: "For consumers"
---


A TRO is meant to be verifiable by anyone: a journal verifying compliance with a policy; a reader of the article, wishing to assess the credibility of the research; a researcher who wants to build on the replication package and extend it, but wants to be sure it is worth it. We define these as the "**consumers**" of a TRO. This page explains what a consumer can verify, and how. We illustrate this using the first-party tool [`tro-utils`](https://github.com/transparency-certified/tro-utils), but other tools may also be created, and some scenarios can be verified directly with cryptographic software like GnuPG.

## Levels of verification

A TRO can be verified on four levels:

1. **Who signed it.** The [declaration](how.md#tro-declaration)'s [signature](how.md#tro-signature) matches a key that the issuing organization, which controls the TRS, publishes.
2. **When it was signed.** A trusted [timestamp](how.md#tro-timestamp) proves that the declaration and its signature existed no later than a given time.
3. **Whether it was manipulated.** The files a consumer sees match the (unmodified) cryptographic hashes recorded in one of the TRO's [arrangements](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#artifact-arrangements-trovhasarrangement). Files that were removed intentionally between two recorded arrangements can be identified by comparing them.
4. **What the system vouches for.** The declaration lists the TRS's capabilities, the attributes claimed for each performance and for the TRO as a whole, and the [warrant chain](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#the-warrant-chain) that links each attribute to a capability. Claims about how the results were produced, such as "all input data are identified", rest on this chain, not on the hashes.

None of these checks requires re-running the code. A TRO comes with the declaration (`.jsonld`), its detached signature (`.sig`) and the timestamp response (`.tsr`); see the [example TRO file layout](how.md#tro-file-layout), and [TRO packages](https://transparency-certified.github.io/trace-specification/docs/tro-packages#package-contents) in the specification. In the commands below, `tro.jsonld` stands for the declaration.

::::{sidebar} Installing `tro-utils`

```{code} bash
:class: trace-cmd
pip install tro-utils
```

or

```{code} bash
:class: trace-cmd
pipx install tro-utils
```

The signature check below needs `tro-utils` 0.5.3 or later.

To keep a specific version apart from other Python software, install it into a virtual environment:

```{code} bash
:class: trace-cmd
python3 -m venv tro-venv
tro-venv/bin/pip install tro-utils==0.5.4
```
::::

:::{note} Example: SIVACOR packages
:class: dropdown
The SIVACOR examples on this page use a real package: the replication package [@Bleemer2026b] for "The Meritocratic Consensus and Stratification in Higher Education" [@Bleemer2026], downloaded from <https://doi.org/10.3886/E259616V1>. Like all packages verified by [SIVACOR](https://sivacor.org), it contains a `tro/` folder with the three files, and the authors' code, data and output in `project/`:

![](#sivacor-layout)

The `stdout` and `stderr` files are the console output of the run. All output shown below was produced on this package by a [worked example](../example/verify-sivacor.ipynb), a notebook run with `tro-utils` 0.5.4, the current version as of December 2026. The commands are run from the top folder of the unpacked package:

```{code} bash
:class: trace-cmd
tro-utils --version
gpgv --version | head -1
```

![](#sivacor-versions)
:::

## Who signed it: checking the signature


The TRO contains a copy of the signer's public key (`trov:publicKey`), but that copy cannot be used to verify **who** signed it: anyone can sign a declaration with a key of their own and embed that key. To know that a TRO was signed by a given organization, check its signature against the key that organization publishes **outside** the TRO, and compare the key's fingerprint, not its name or e-mail address.

:::{warning}
Do not check the signature solely with the key embedded in the TRO (`trov:publicKey`). That only shows that the declaration, its signature and the embedded key agree with each other, which a forged TRO also achieves.
:::

### With `tro-utils`

An organization can publish a machine-readable list of the keys it has signed with, and when. A consumer could download the list (`<trs-keys>.json`) and check the signature against that list:

```{code} bash
:class: trace-cmd
tro-utils verify-signature tro.jsonld --trs-keys <trs-keys>.json
```

The key list vouches for the key's fingerprint, so `tro-utils` can take the key itself from the TRO. It also checks the trusted timestamp, and assesses the validity of the key as at the time it was created: a TRO stays verifiable even after its key is retired. To take the key from the TRS's published key file instead of the TRO, add `--keyring <trs-key>.asc`.

::::{note} Example: SIVACOR signature check with `tro-utils`
:class: dropdown

SIVACOR publishes its signing key, its fingerprint, and its key list on its [Signing key](https://docs.sivacor.org/docs/keys/) page.[^tro-util-versions]

```{code} bash
:class: trace-cmd
curl -fsSO https://docs.sivacor.org/keys/sivacor-trs-keys.json
tro-utils verify-signature tro/tro-6ace1f5f94d09ede0a87cf07.jsonld --trs-keys sivacor-trs-keys.json
```

![](#sivacor-sig-tro-utils)

The declaration was signed by the key SIVACOR lists as current, and timestamped on 13 October 2026.

To use the published key file instead of the key in the TRO, download <https://docs.sivacor.org/keys/sivacor-trs.asc> and add `--keyring sivacor-trs.asc`.

[^tro-util-versions]: TROs that SIVACOR made until about the end of March 2026 use an earlier draft of the TRO vocabulary; their declaration has no `trov:vocabularyVersion`. Current versions of `tro-utils` cannot read them. You can install previous versions of `tro-utils` to check, or check their signature with GnuPG, as below; the signature is just as valid. The TRO records the version of `tro-utils` that created it (`trov:createdWith`); the example package was created with 0.5.1. Versions before 0.5.3 have no `verify-signature` command, so use a current version for the signature check.

::::

### With GnuPG alone

Without `tro-utils`, use `gpgv` with a keyring holding only the organization's key. This ensures that this key, and only this key, can be used to verify the signature.

```{code} bash
:class: trace-cmd
gpg --dearmor < <trs-key>.asc > trs-key.gpg
gpgv --keyring ./trs-key.gpg tro.sig tro.jsonld
```

::::{sidebar}
The `./` matters: without it, `gpgv` looks for the keyring in its own home directory. 
::::

Compare the fingerprint `gpgv` prints with the one the TRS publishes. `Good signature` means the declaration is exactly as it was signed; any change to it, down to a single byte, makes the check fail.

::::{note} Example: SIVACOR signature check with GnuPG
:class: dropdown

```{code} bash
:class: trace-cmd
curl -fsSO https://docs.sivacor.org/keys/sivacor-trs.asc
gpg --dearmor < sivacor-trs.asc > sivacor-trs.gpg
gpgv --keyring ./sivacor-trs.gpg tro/tro-6ace1f5f94d09ede0a87cf07.sig tro/tro-6ace1f5f94d09ede0a87cf07.jsonld
```

![](#sivacor-sig-gpgv)

`gpgv` reports the signing time in the local time zone (here, UTC). Compare the fingerprint with the one on SIVACOR's [Signing key](https://docs.sivacor.org/docs/keys/) page.
::::

## When it was signed: checking the timestamp

The trusted timestamp (the `.tsr` file) is checked with `tro-utils`:

```{code} bash
:class: trace-cmd
tro-utils verify-timestamp tro.jsonld
```

which ends with

```{code} text
:class: trace-out
Verification: OK
```

::::{sidebar}
A warning that the timestamp authority's certificate "is not a CA cert" can be ignored. The timestamp authority's certificate does not need to be a CA certificate because it is only used to verify the timestamp, not to establish a chain of trust for signing the TRO.

A warning that a certificate "has expired" can also be ignored when the verification is OK: `tro-utils` ships both the old and the current certificate of the timestamp authority, and the old one expired in March 2026.
::::

This shows that the declaration and signature have not changed since they were timestamped. It does not show *who* signed them; that was already accomplished with the signature check. The timestamp is what keeps a TRO verifiable after the key that signed it is retired, or even revoked: it proves the signature existed while the key was still trustworthy. It shows that the declaration existed by that time, not when it was made: it may have been made earlier.

:::{note} Example: SIVACOR timestamp check
:class: dropdown

```{code} bash
:class: trace-cmd
tro-utils verify-timestamp tro/tro-6ace1f5f94d09ede0a87cf07.jsonld
```

yields (certificate paths shortened)

![](#sivacor-timestamp)

What matters is `Verification: OK`. The timestamp was issued by [FreeTSA](https://freetsa.org) on 13 October 2026, 12:46:52 UTC, using its current certificate. The first warning is a suggestion: with `tro-utils` 0.5.1, the version that created this TRO, the result is the same.
:::

## Was it manipulated? Checking integrity of the package

The TRACE protocol is decentralized: No organization maintains a central registry of all packages created and sealed. So it is important to verify that none of its contents have been removed, added, or manipulated since the organization that created it handed it to the author.

::::{note}
It is currently the normal process for journals to receive replication packages directly from authors, or for authors to post them on their own GitHub or repository, rather than from the organization that ran the code.
::::

::::{sidebar}
As of November 2026, an exception is the [World Bank Reproducible Research Repository](https://reproducibility.worldbank.org/home), which posts replication packages that were verified by the World Bank itself. World Bank reproducibility reports are not (yet) TRACE-compliant.
::::

The `verify-package` sub-command in `tro-utils`  checks a replication package (a directory or `.zip`) against the hashes stored in the TRO's arrangements. Without `-a`, every arrangement is tried; with `-a` and `-v`, a single arrangement is checked and differences are listed file by file. The latter is of interest when the focus is on the **final arrangement**, namely the one that is provided to a journal, or exported from a restricted environment. 

```{code} bash
:class: trace-cmd
tro-utils verify-package tro.jsonld <package>
```

```{code} bash
:class: trace-cmd
tro-utils verify-package toy_tro.jsonld pkg -a arrangement/1 -v
```

Note that it remains feasible in some cases (e.g., [restricted data environments](why.md#scn1)) to also verify earlier arrangements, once access to the restricted data has been made available. 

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

### When files have been removed

In some cases, authors may not have the ability to publish data, for privacy or legal reasons. A TRO can document the run of the code with the confidential data present, and then the subsequent removal of the file. Typically, this would be implemented using a separate [performance](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#performances-trov-hasperformance), transitioning from the output ([arrangement](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#artifact-arrangements-trovhasarrangement)) corresponding to the full analysis, to an [arrangement](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#artifact-arrangements-trovhasarrangement) of files that corresponds to the releasable files. The TRO thus provides a verifiable record of both the full and the releasable arrangements, ensuring transparency while respecting data restrictions.


::::{note} Example: SIVACOR package check, with files removed
:class: dropdown

In the example package, the authors used restricted College Board data, which they are not allowed to redistribute. SIVACOR lets authors list files to be removed after the run in a [`.sivacorignore` file](https://docs.sivacor.org/docs/step0-prepare/#excluding-files-from-final-package). The package's `project/.sivacorignore` reads:

![](#sivacor-sivacorignore)

The first entry ensures confidentiality, others remove bulky files. 

```{code} bash
:class: trace-cmd
tro-utils verify-package tro/tro-6ace1f5f94d09ede0a87cf07.jsonld project/
```

![](#sivacor-verify-package)

The TRO records three arrangements, linked by two performances. They can be listed with `tro-utils`, and their file counts and links read from the declaration with [`jq`](https://jqlang.org), a command-line JSON processor:

```{code} bash
:class: trace-cmd
tro-utils --declaration tro/tro-6ace1f5f94d09ede0a87cf07.jsonld arrangement list
jq -r '.["@graph"][0]["trov:hasArrangement"][] | "\(.["@id"]): \(.["trov:hasArtifactLocation"] | length) files"' tro/tro-6ace1f5f94d09ede0a87cf07.jsonld
jq -r '.["@graph"][0]["trov:hasPerformance"][] | "\(.["@id"]): \(.["trov:accessedArrangement"]["trov:arrangement"]["@id"]) -> \(.["trov:contributedToArrangement"]["trov:arrangement"]["@id"]) (\(.["rdfs:comment"]))"' tro/tro-6ace1f5f94d09ede0a87cf07.jsonld
```

![](#sivacor-arrangements)

`arrangement/0` is the files as uploaded, including the restricted data; `arrangement/1` records the files after the code ran, which still includes the restricted data; and `arrangement/2` only lists the files after removing those matching `.sivacorignore`. Performance `trp/1`  is SIVACOR-specific, but illustrates how this can be implemented. Only `arrangement/2`, the releasable one, matches the downloaded package, as it should. Checking `arrangement/0` file by file shows what was removed, and what changed because the code ran:

```{code} bash
:class: trace-cmd
tro-utils verify-package tro/tro-6ace1f5f94d09ede0a87cf07.jsonld project/ -a arrangement/0 -v
```

![](#sivacor-verify-arr0)

"Extra Files Found" lists files recorded in the arrangement that are not in the package: the seven restricted files were present when the code ran, and were then removed. The 552 "Mismatched Files" are intermediate data and output that the authors uploaded and the run regenerated. Checking `arrangement/1` the same way lists 3,077 files missing from the package: the restricted data again, plus the unpacked IPEDS files and the R package library, as `.sivacorignore` specified.

The removed files are still identified in the TRO by their SHA-256 hashes. The hashes recorded for the seven restricted files in `arrangement/0` are the same as those the authors list in `project/Data_Restricted_sha256.txt`, so a replicator who obtains the data from the College Board can confirm that it is the data the code ran on.

![](#sivacor-restricted-hashes)
::::

(warrant-chain-check)=
## What does the system vouch for? Checking capabilities and warrants

Matching hashes show that the files are the ones the TRO recorded. They do not show that the TRO recorded every file that was used: code could, for example, have downloaded additional data while it ran. Whether that was possible depends on what the TRS can enforce, and on what it did enforce for this run. The declaration states this in three parts:

- **Capabilities** (`trov:hasCapability`): what the TRS can enforce, such as `trov:CanProvideInternetIsolation`.
- **Attributes**: what is claimed for a particular performance (`trov:hasPerformanceAttribute`), such as `trov:InternetIsolation`, or for the TRO as a whole (`trov:hasAttribute`), such as `trov:IdentifiesAllInputData`.
- **Warrants** (`trov:warrantedBy`): what justifies each attribute. An attribute of the TRO is warranted by a capability, directly or through an attribute of a performance; an attribute of a performance is warranted by a capability.

The capabilities and the attributes, with their warrants, can be read from the declaration with [`jq`](https://jqlang.org):

```{code} bash
:class: trace-cmd
jq -r '.. | objects | .["trov:hasCapability"]? // empty | .[] | "\(.["@id"]): \(.["@type"])"' tro.jsonld
jq -r '.. | objects | (.["trov:hasPerformanceAttribute"]?, .["trov:hasAttribute"]?) // empty | .[] | "\(.["@id"]): \(.["@type"]) <- \(.["trov:warrantedBy"] | [.. | .["@id"]? // empty] | join(", "))"' tro.jsonld
```

Follow each attribute you care about back to a capability, and compare the capabilities with those the organization publishes for its TRS. If an attribute is absent, the TRO makes no such claim: without `trov:IdentifiesAllInputData`, for example, do not assume that all input data are listed. The [vocabulary](https://transparency-certified.github.io/trace-specification/docs/trov-vocabulary) defines each capability and attribute.

This check is a matter of judgment, not of cryptography: it shows what the organization claims and on what basis. Whether to believe it depends on your trust in the organization that operates the TRS.

## What the checks do not tell you

A TRO that passes the first three checks is an unaltered statement by the organization, made no later than the time of the timestamp, about the files it lists. The fourth shows what that statement covers: how the organization says the results were produced, and which of its system's capabilities support that. It does not assert that the analysis is scientifically correct, nor that the package is complete relative to the article. See [What a TRO does not assert](how.md#what-a-tro-does-not-assert).
