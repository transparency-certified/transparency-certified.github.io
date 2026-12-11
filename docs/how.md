---
title: "Design and Functionality"
---

## How it works

Consider the generic workflow when data are confidential. A researcher is given an environment containing the data and writes code (1). The code is executed (a), producing output inside the environment (2). The data provider inspects the environment and removes confidential content (b) before releasing code and output (3).

:::{figure} ../figs/TRACE-before.png
:width: 70%
:alt: Diagram of a restricted-data workflow in three stages. Stage 1 holds restricted data and code. Step (a), shown as gears, runs the code. Stage 2 holds restricted data, code and results. Step (b), shown as a magnifying glass, is a review. Stage 3 holds code and results, with the restricted data crossed out.

Generic workflow when data are confidential.
:::

### Adding a few steps

To make this a TRACE-compliant *Trusted Research System* (TRS), we add a few computationally easy steps.

- **Arrangements.** Each of the file states (1, 2, 3) is documented as a manifest of files and SHA-256 checksums.
- **Performances.** Each processing step, automated (a) or manual (b), is described as a *Trusted Research Performance* (TRP), with salient attributes such as network isolation.
- **TRS.** The system's generic capabilities are published once, as a public description.
- **TRO.** Manifests and performances are wrapped, with the releasable contents, into a *Transparent Research Object*, and **signed** by the organization.

:::{figure} ../figs/TRACE-generic.png
:width: 70%
:alt: The same three-stage workflow, now labelled Transparent Research System (TRS). Each file stage has a checksum (a2e45c, 1fa5ee, 9f58a1); the run step records its environment (Stata, 32GB, 8 CPU, 08:11:35) and the review step records the disclosure rules applied (Policy A, Policy B). Everything is enclosed in a TRO box with a TRACE certification seal.

Example Trusted Research System.
:::

:::{figure} ../figs/trace-arrangements.png
:width: 70%
:alt: Two side-by-side views of arrangements, each listing files with their SHA-256 checksums before and after executing a workflow. On the left, `results/sp500.png` was already present before the run and is marked Unchanged after it, flagged with a red cross. On the right, `results/sp500.png` is absent before the run and marked Created after it, flagged with a green check mark. In both, `data/sp500.csv` and `data/sp500.json` are Created and the remaining files are Unchanged.

Arrangements of files across the workflow.
:::

### Key concepts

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

(tro-file-layout)=
## Example TRO file layout

% Adapted from the TRACE specification, "TRO Packages"
% (https://transparency-certified.github.io/trace-specification/docs/tro-packages),
% TROV 0.1 draft. Keep in sync.

A TRO, as distributed, is a small set of files. TRACE does not prescribe a directory structure or even an archive format; what it requires is the declaration and its signature. A common layout, used by current implementations that sign with GPG, looks like this:

```text
replication-package.zip
├── tro/
│   ├── tro-<id>.jsonld      declaration
│   ├── tro-<id>.sig         signature (GPG, detached)
│   └── tro-<id>.tsr         timestamp (RFC 3161 response)
└── project/
    └── ...                  research artifacts: code, data, output (optional)
```

(tro-declaration)=
### Declaration (`.jsonld`)

The TRO declaration is the authoritative record, written in JSON-LD using the [TROV vocabulary](https://transparency-certified.github.io/trace-specification/docs/trov-vocabulary). It describes the TRS that assembled the TRO and its capabilities, the arrangements of files with their SHA-256 hashes, the performances that transformed one arrangement into the next, and the warrant chain linking each performance attribute to a capability. When signing with GPG, it also includes the TRS's public key (`trov:publicKey`). See the [TRO declaration format](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format).

(tro-signature)=
### Signature (`.sig`)

A detached signature over the declaration file, made with the TRS's private key. It covers the declaration byte for byte: any change to the declaration, including reformatting, invalidates it. Because the declaration lists the hash of every artifact, the signature also covers the artifacts: a change to any artifact changes its hash, which then no longer matches the signed declaration. The signature shows that the declaration has not changed; to show *who* signed it, the signing key must be checked against a source outside the TRO, such as a key the TRS publishes (see [For consumers](consumers.md)).

(tro-timestamp)=
### Timestamp (`.tsr`)

A [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161) timestamp response from an independent timestamp authority (TSA). It proves that the declaration and its signature existed no later than the stated time. This is what keeps a TRO verifiable after the TRS retires, or even revokes, the key that signed it. The timestamp reflects when the declaration was signed, which may be later than the computation; execution times are recorded in the declaration itself.

### Research artifacts

The code, data and output described by the declaration may be included, here in `project/`, or held elsewhere, for instance when data cannot be redistributed. Artifacts are identified by their content hash, not their name or location, so they can be verified wherever they reside.

### Other signing mechanisms

TRACE does not prescribe the signing technology. A TRS that signs with X.509 certificates (CMS/PKCS #7) instead produces a single `.p7s` file that holds the signature, the certificate chain and the timestamp, in place of the `.sig` and `.tsr` files. See [TRO packages](https://transparency-certified.github.io/trace-specification/docs/tro-packages#package-contents) in the specification.

## Design choices

### Organizations certify

A TRO is issued by an organization. An individual can technically produce one, but it is then a simple assertion. When an organization issues many TROs asserting the same mechanism, it gains credibility, much like the trust placed in a chain of signing authorities. Institutions issuing TROs thus have an incentive to keep that trust.

### Certificate and warrant chains

A TRS publishes a certificate describing its capabilities. No transparency claim in a TRO may stand without a justification anchored in that certificate: each performance attribute, such as "isolated from internet", must be *warranted by* a capability, such as "can provide internet isolation".

### Specify what, not how

Different systems can enforce the same condition by different means: one may intercept system calls, another use container namespaces, a third simply disable the network interface. TROV does not prescribe the mechanism. We deliberately stay at a level of abstraction suited to statistical computing, not operating-system kernels.

### JSON-LD, offline

TRO declarations are JSON-LD. This works offline, which matters because many secure enclaves have no internet access.

### A logical object, not a file format

A TRO is a logical object: a declaration plus the releasable contents. [TODO: confirm exact wording and packaging conventions with the specification.]

### What a TRO does not assert

- It does not assert that the analysis is scientifically correct, or endorse any findings.
- It does not confirm completeness or correctness of the artifacts relative to the article.
- It is not a replacement for inspection for compliance with a journal's data and code policies, though it is a principled aid to it.

The organization asserts only that the process it controls was followed.
