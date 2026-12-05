---
title: "How it works"
---

Consider the generic workflow when data are confidential. A researcher is given an environment containing the data and writes code (1). The code is executed (a), producing output inside the environment (2). The data provider inspects the environment and removes confidential content (b) before releasing code and output (3).

:::{figure} ../figs/TRACE-before.png
:width: 70%

Generic workflow when data are confidential.
:::

## Adding a few steps

To make this a TRACE-compliant *Trusted Research System* (TRS), we add a few computationally easy steps.

- **Arrangements.** Each of the file states (1, 2, 3) is documented as a manifest of files and SHA-256 checksums.
- **Performances.** Each processing step, automated (a) or manual (b), is described as a *Trusted Research Performance* (TRP), with salient attributes such as network isolation.
- **TRS.** The system's generic capabilities are published once, as a public description.
- **TRO.** Manifests and performances are wrapped, with the releasable contents, into a *Transparent Research Object*, and **signed** by the organization.

:::{figure} ../figs/TRACE-generic.png
:width: 70%

Example Trusted Research System.
:::

:::{figure} ../figs/trace-arrangements.png
:width: 70%

Arrangements of files across the workflow.
:::

## Key concepts

To tie these together in a formal [specification](https://transparency-certified.github.io/trace-specification/docs/specifications), the following concepts are introduced:

- **C1** TRS certificates: public declaration of capabilities ([TRS description](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#trs-description-trov-wasassembledby); [capability types](https://transparency-certified.github.io/trace-specification/docs/trov-vocabulary#predefined-values-trs-capability-types)).
- **C2** Signed TROs ([signing and timestamping](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#signing-and-timestamping); [TRO packages](https://transparency-certified.github.io/trace-specification/docs/tro-packages#package-contents)).
- **C3** TRP attributes ([performances](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#performances-trov-hasperformance); [attribute types](https://transparency-certified.github.io/trace-specification/docs/trov-vocabulary#predefined-values-trp-attribute-types)).
- **C4** Warrant chains: every attribute is warranted by a capability ([warrant chain](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#the-warrant-chain)).
- **C5** Runtime isolation ([isolation capabilities](https://transparency-certified.github.io/trace-specification/docs/trov-vocabulary#capabilities-implemented-by-tro-utils-sivacor)).
- **C6** Arrangement records ([artifact arrangements](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#artifact-arrangements-trovhasarrangement)).
- **C7** Artifact hashes (SHA-256) ([artifact composition](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#artifact-composition-trov-hascomposition)).
- **C8** Composition signatures ([composition fingerprint](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#computing-the-composition-fingerprint)).
- **C9** Shared vocabulary ([TROV](https://transparency-certified.github.io/trace-specification/docs/trov-vocabulary)).
- **C10** Vocabulary extensions ([extension guide](https://transparency-certified.github.io/trace-specification/docs/trov-extension-guide)).

Because checksums are signed, we can tell whether code or data were modified, and what was redacted, by comparing manifests.
