---
title: "Design choices"
---

## Organizations certify

A TRO is issued by an organization. An individual can technically produce one, but it is then a simple assertion. When an organization issues many TROs asserting the same mechanism, it gains credibility, much like the trust placed in a chain of signing authorities. Institutions issuing TROs thus have an incentive to keep that trust.

## Certificate and warrant chains

A TRS publishes a certificate describing its capabilities. No transparency claim in a TRO may stand without a justification anchored in that certificate: each performance attribute, such as "isolated from internet", must be *warranted by* a capability, such as "can provide internet isolation".

## Specify what, not how

Different systems can enforce the same condition by different means: one may intercept system calls, another use container namespaces, a third simply disable the network interface. TROV does not prescribe the mechanism. We deliberately stay at a level of abstraction suited to statistical computing, not operating-system kernels.

## JSON-LD, offline

TRO declarations are JSON-LD. This works offline, which matters because many secure enclaves have no internet access.

## A logical object, not a file format

A TRO is a logical object: a declaration plus the releasable contents. [TODO: confirm exact wording and packaging conventions with the specification.]

## What a TRO does not assert

- It does not assert that the analysis is scientifically correct, or endorse any findings.
- It does not confirm completeness or correctness of the artifacts relative to the article.
- It is not a replacement for inspection for compliance with a journal's data and code policies, though it is a principled aid to it.

The organization asserts only that the process it controls was followed.
