---
title: "Applications"
---

## SIVACOR 

The [Scalable Infrastructure for Validation of Computational Social Science Research (SIVACOR)](https://sivacor.org) is our open-source reference implementation of a TRACE-compliant system. The [American Economic Association (AEA)](https://aeadataeditor.github.io), as part of a pilot study, [has invited authors to demonstrate reproducibility using SIVACOR](https://aeadataeditor.github.io/aea-de-guidance/preparing-replication-package.html) when the software stack is available for them, and when their usage of SIVACOR complies with their data use agreement.  One of the earliest  deposits to leverage the system is [@serragarcia2026], with the replication package [@serragarcia2026b] at <https://doi.org/10.3886/E241261V1>. Its TRO was first created in January 2026 and published in April 2026. 

```{include} ../generated/sivacor_counts.md
```

The published articles, their replication packages, and the TROs they contain:

```{include} ../generated/published_tros.md
```

{sup}`a` Not recorded in the TRO; the `tro-utils` release current on the day the TRO was created.

:::{figure} ../figs/sivacor-flowchart-simple.png
:width: 70%
:alt: Flowchart of a SIVACOR job. Authenticate, then job submission, then run job in a container built from a container image. The run feeds job monitoring and a report of success or failure; the report also feeds job monitoring and leads to downloading the TRO.

SIVACOR flowchart.
:::

:::{figure} ../figs/sivacor-completed-run.png
:width: 70%
:alt: Screenshot of the SIVACOR web interface after a submission has finished with status Success. The job log lists the steps: creating the workspace, recording arrangements with the TRO utilities, executing the workflow, recording the performance, signing, and uploading the replication package. Download buttons are offered for the TRS signature, TRO declaration, trusted timestamp, run output log, run error log and replicated package.

A completed SIVACOR run.
:::

## SIVACOR and removing data files

SIVACOR has evolved to address various issues. A later  SIVACOR-verified package in the Journal of Economic Perspecitves, "The Meritocratic Consensus and Stratification in Higher Education" [@Bleemer2026] uses data that cannot be published, one of the [scenarios that TRACE is meant to address](scenarios.md). SIVACOR incorporates a feature where [such files can be removed before creating the final package](https://docs.sivacor.org/docs/step0-prepare/#excluding-files-from-final-package).  The code was run on SIVACOR on the full data; data that could not be published were then removed from the released package [@Bleemer2026b] at <https://doi.org/10.3886/E259616V1>. The TRO still identifies the removed files by their checksums, so readers can see what was run and what was withheld.

## Banca d'Italia: REX

The Remote Execution System (REX) of the Banca d'Italia, a member of the [International Network for Exchanging Experience on Statistical Handling of Granular Data (INEXDA)](https://www.inexda.org/), lets researchers submit code that is executed on confidential data. A draft implementation emits TRO declarations certifying that the code supplied by the researcher, executed on confidential data, generated the output contained in the released package. 

## Deutsche Bundesbank RDC

The Bundesbank is another member of INEXDA with a research data center (RDC). As part of its disclosure process, Bundesbank staff manually re-run researcher-created code. It is interested in implementing a TRACE-compatible process. It has full operational control of its disclosure process, and wants to convey a transparent view of research on proprietary data. The Bundesbank, in mid-2026, is an example of a  **human-moderated** TRACE processes with confidential data.

## Banco de Portugal

Collaborators at the Banco de Portugal (BPLIM), working from early TRACE specifications, are adding TRACE-compliant capabilities to their systems. A [presentation in December 2026](https://www.bportugal.pt/en/evento/workshop-advances-reproducible-research-ai-robust-workflows-and-confidential-data-bplim) will showcase their progress and implementation details.

## Verifying a TRO

With `tro-utils`, a consumer can check a TRO's timestamp and signature, and check a replication package against the hashes in an arrangement.

```bash
$ tro-utils --declaration sample_tro.jsonld verify-timestamp
   ...
   Verification: OK
```

The `verify-package` command verifies a replication package (a directory or `.zip`) against the hashes stored in an arrangement. The figure below shows real `tro-utils` output for a toy package: first unmodified, then after a single number in an output table was changed (script in `tools/tro-verify-figure/`).

```bash
$ tro-utils verify-package toy_tro.jsonld pkg -a arrangement/1 -v
```

:::{figure} ../figs/tro-verify.png
:width: 90%
:alt: Two terminal sessions. (a) Verified TRO: tro-utils verify-package confirms that arrangement/1 matches the package contents of pkg, and verify-timestamp reports Verification OK for the RFC 3161 timestamp and GPG signature. (b) Modified output detected: the same verify-package command fails with Mismatched Files Found, listing table1.csv with expected hash sha256:64f98a5ad and actual hash sha256:fce44385e.

Verifying a TRO with `tro-utils`: (a) the package matches the signed arrangement; (b) a modified output file is detected.
:::
