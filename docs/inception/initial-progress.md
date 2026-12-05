---
authors: [ludascher, christian, mcphillips, kowalik, vilhuber, willis]
---
# Initial progress

:::{note}
This page describes the early phase of TRACE, which was funded by the
National Science Foundation through three collaborative awards (see
[About](#funding)). It is based on the NSF Project Outcomes Reports for awards
[2209628](https://www.nsf.gov/awardsearch/award/2209628) (University of Illinois
at Urbana-Champaign),
[2209629](https://www.nsf.gov/awardsearch/award/2209629) (Cornell University,
last modified 10/21/2026) and
[2209630](https://www.nsf.gov/awardsearch/award/2209630) (University of North
Carolina at Chapel Hill, last modified 09/16/2025).
For current funding, see [Funding and acknowledgements](../funding.md).
:::

## The problem

Scientific stakeholders across domains are concerned with the integrity of
scientific research and its outcomes, as demonstrated by the increase of data
management and sharing mandates and the most recent calls for "Gold Standard
Science" that lists reproducibility and transparency as two of its core
principles. Readers, journals and policymakers increasingly want assurance that
published results actually came from the code and data the authors describe.

However, verifying the transparency and reproducibility of computationally
driven research results requires access to the artifacts (i.e., data, code,
analytical workflows) and the systems required to repeat the analysis and
compare outputs to reported results. This often is an expensive, time-consuming
process made more difficult or even impossible when the analysis that produced
the original results relied on access-restricted sensitive or proprietary data;
streaming, transient, or ephemeral data; and/or large-scale or specialized
computational resources available only to a limited group of users.

## Certified transparency

The TRAnsparency CErtified (TRACE) project takes a different approach: certify
the computation when it first happens. The project developed a framework for
capturing the critical information necessary to certify the successful original
execution of the computational workflow that produced the reported findings *in
situ*, through a trustworthy record of the computation event signed by the
system within which it was performed, or *certified transparency*.

Certified transparency requires owners of the systems that provide access to
data and computing environments to adopt standard practices to aid in the
production of transparent and trustworthy research artifacts. A trusted
computing environment, such as a university research center, a central bank's
secure data enclave, or a journal's verification service, records which code
and data went in, which results came out, and which safeguards were in place. It
then signs this record, which crucially contains all code and identifies all
data, cryptographically with the organization's own key, so anyone can see who
vouches for it. Evidence of the run that includes system
specifications, timestamps, and file checksums is presented in a *TRACE system
certificate*. The research artifacts used to run the analysis combined with the
certificate comprise a *Transparent Research Object* (TRO), a trustworthy,
digitally signed record of the computation used to obtain reported results.
Anyone can later check that it has not been altered and see exactly what the
environment guaranteed, without re-running anything.

## What the project produced

The TRACE project developed the conceptual model and vocabulary for defining
the entities and relationships required to describe and represent TRACE-enabled
systems and TROs, and a system certificate specification for presenting
authoritative information about the system used to execute computations.

* **TROV.** The core specification relies on the machine-readable Transparent
  Research Object Vocabulary (TROV). The Illinois team led its design, and the
  project published a first draft (see <https://doi.org/10.2218/ijdc.v19i1.1019>).
* **TRACE Specification.** Building on TROV, the team published the first
  release of the [TRACE Specification](https://transparency-certified.github.io/trace-specification/)
  in April 2026, using JSON-LD as the carrier format, together with
  documentation and an extension guide. It continues to be developed with input
  from a growing community of producers and consumers of TROs. TROV lets certification services that work
  very differently describe their guarantees in comparable terms. Examples of
  such guarantees are "no internet access during the run" and "the author could
  not intervene", which are designed to ensure that all data processing and
  manipulations are done by the code included in the package.
* **Implementations.** The model and specification were applied to a prototype
  developed as an end-to-end server implementation, a toolkit for implementing
  the specification using a collection of Python libraries and packages
  ([tro-utils](https://github.com/transparency-certified/tro-utils), released by
  the Illinois team at the National Center for Supercomputing Applications,
  which creates and signs TROs), and a
  proof-of-concept SPANK plugin to demonstrate TRACE functionality on SLURM
  clusters. The utilities are designed as a reference implementation, but also
  as a practical way for adopters of TRACE to implement the process with little
  initial effort. Other implementations of the TRACE process are expected to
  emerge as the community grows.

## Adoption

TRACE is being implemented in real-world systems. The team built
[SIVACOR](https://sivacor.org), an open-source implementation of a
TRACE-compatible computation service. The service continues to be run under
follow-on funding from the Alfred P. Sloan Foundation, and is being used by the
American Economic Association's and other data editors to obtain certified
reproducible "replication packages". SIVACOR runs on NSF's Jetstream2 cloud.
Several central bank research departments, organized as
[INEXDA](https://www.inexda.org/), are also working on implementing
TRACE-compatible outputs in their secure data enclaves. Talks with other compute
providers were ongoing as of mid-2026.

## Who benefits

By certifying the original execution of a computational workflow, consumers of
research can trust results without necessarily repeating the computations.

* Rather than relying on authors to assert the reproducibility of their reported
  findings using artifacts they provide (or exempting authors whose research
  uses access-restricted data from such requirements), journal editors and
  referees can inspect the TRACE system certificate to evaluate the
  trustworthiness of scientific claims. Journals can decide to accept TROs as
  reliable evidence of reproducibility instead of repeating costly checks, which
  is especially valuable for small journals with few staff.
* Scientists seeking to validate and extend scientific research can refer to
  the TRACE system certificate to better understand the data inputs and
  computational workflows that yielded published results.
* Research data and system owners can provide additional evidence that the
  analyses that underlie published claims occurred using specific data inputs
  and computational environments. Institutions that hold confidential data can
  show which safeguards were in force when research was done on their systems,
  without releasing the data.
* Students: the project brought these ideas into graduate courses on data
  curation and reproducibility at Illinois.

## Next steps

Based on use cases of stakeholder organizations including journals, government
agencies, and data providers with a vested interest in supporting and promoting
research transparency and computational reproducibility, along with feedback
from representatives of those organizations, the TRACE project identified
priorities for future work: continued community engagement to further refine
user requirements, additional development to add functionality that addresses
stakeholder needs and preferences, and delivery of additional proofs-of-concept
in collaboration with project partners to demonstrate feasibility of TRACE
adoption in varying contexts.

The longer-term goal is to have TROs produced and preserved in a decentralized
fashion: many organizations produce TROs independently, and any consumer can
store, check and correctly interpret any of them. Services, both at secure data enclaves as well as at academic and
commercial compute platforms, offer to academics the ability to produce TROs.

All documentation, specifications, and software are available under open source
licenses at <https://transparency-certified.github.io>, and SIVACOR is
accessible to academic users at <https://sivacor.org>.
