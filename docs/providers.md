---
title: "For providers"
---

::: {warning} Draft
This tutorial is an outline and is incomplete.
:::

This is a short outline for an organization that wants to implement TRACE on its own system. Remember that TRACE specifies what is recorded, not how your system enforces it.

1. **Describe your system's capabilities in a TRS certificate.** Publish what the system can enforce, for example network isolation, using a stable IRI for the TRS and for each capability.
2. **Record arrangements.** For each point in the workflow, record a manifest of files and SHA-256 hashes.
3. **Record performances.** For each supervised step, record attributes, each warranted by a capability of the TRS.
4. **Assemble the TRO declaration** as JSON-LD, for example with `tro-utils`.
5. **Sign and timestamp** the declaration.
6. **Validate** the result with `tro-checks` or the TROV validator [TODO: confirm tool names and usage].

## Resources

- TROV vocabulary: <https://w3id.org/trace/trov>
- `tro-utils`: <https://github.com/transparency-certified/tro-utils>
- `tro-checks`: <https://github.com/transparency-certified/tro-checks>
- Specification: <https://github.com/transparency-certified/trace-specification>

## Tutorial

The [provider tutorial](../example/provider-tutorial.md) is a worked example, step by step: set up a signing key and a TRS description, record a sample workflow with `tro-utils`, sign the TRO, and publish it.
