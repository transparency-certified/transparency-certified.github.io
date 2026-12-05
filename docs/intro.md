---
title: "TRACE: Transparency Certified"
site:
  hide_toc: true
  hide_outline: true
  hide_title_block: true
  hide_footer_links: true
---

+++ {"kind": "centered", "class": "trace-hero"}

Transparency Certified

## Certify the run, not only the result

```{image} ../figs/org/trace-bg.jpg
:alt: ""
:class: trace-hero-bg
```

A new approach to computational transparency and reproducibility.

{button}`Why TRACE <why.md>`
{button}`Read the specification <https://transparency-certified.github.io/trace-specification/>`

:::{div}
:class: trace-hero-credit
Photo by [Jan Huber](https://unsplash.com/@jan_huber) on [Unsplash](https://unsplash.com/photos/3Btf2cTAGKs)
:::

+++ {"kind": "split-image", "class": "trace-intro"}

Reproducibility cannot scale if every check means re-running the code. Data may be restricted, computing resources may be expensive, and resources may disappear. TRACE offers a different route: a  verifiable record of how results were originally computed, issued by organizations that stand behind the process they control, with decentralized and flexible preservation.

![The same workflow as a TRACE-compliant Trusted Research System.](../figs/TRACE-generic.png)

+++ {"kind": "centered"}

## Explore

TRACE does not rely on an authors' claims. TRACE asks which system ran the code, what it could enforce, and who vouches for it. A trust chain is built based on the verifiable records issued by the participating systems.

:::::{div}
:class: trace-tiles

::::{grid} 1 2 3 3

:::{card}
:link: why.md

```{image} ../figs/icons/magnifying-glass-chart.svg
:alt: ""
:class: trace-tile-icon
```

**Why TRACE**

Despite advances in open science, many studies rely on data that legitimately cannot be published, and re-running is often impossible.
:::

:::{card}
:link: how.md

```{image} ../figs/icons/gears.svg
:alt: ""
:class: trace-tile-icon
```

**How it works**

Arrangements, performances, systems, and a signed Transparent Research Object.
:::

:::{card}
:link: design.md

```{image} ../figs/icons/compass-drafting.svg
:alt: ""
:class: trace-tile-icon
```

**Design choices**

Organizations certify; TRACE specifies what, not how. There are many right ways to implement a verification; TRACE does not specify a single path, but requires that all are documented. 
:::

:::{card}
:link: scenarios.md

```{image} ../figs/icons/route.svg
:alt: ""
:class: trace-tile-icon
```

**Scenarios**

Journals, universities, data centers, verifiers, transient resources, AI. Explore scenarios that TRACE was designed for.
:::

:::{card}
:link: applications.md

```{image} ../figs/icons/flask.svg
:alt: ""
:class: trace-tile-icon
```

**Applications**

TRACE is early in the lifecycle, but is being actively implemented: SIVACOR in use at journals, REX in use at central banks, and how to verify a TRO with `tro-utils`.
:::

:::{card}
:link: providers.md

```{image} ../figs/icons/screwdriver-wrench.svg
:alt: ""
:class: trace-tile-icon
```

**For providers**

How can a system owner make an existing workflow TRACE-compliant? What tooling do they need to add, what practices do they need to change? (Hint: very little)
:::

::::

:::::

+++ {"kind": "justified"}

## Papers

The TRACE model and the Transparent Research Object Vocabulary (TROV) are described in <https://doi.org/10.2218/ijdc.v19i1.1019>. The full specification is at [transparency-certified.github.io/trace-specification](https://transparency-certified.github.io/trace-specification/). Papers describing TRACE and its implementations are in preparation.

Want to get involved? See [Contributing](contributing.md) for how to join the conversation, report issues, or contribute to the specification and tools.

+++ {"class": "trace-footer-block"}

:::::{div}
:class: trace-footer

::::{div}
:class: trace-footer-logos

```{image} ../figs/org/UoI_wordmark.png
:alt: University of Illinois wordmark
```

```{image} ../figs/org/Cornell_wordmark.svg
:alt: Cornell University wordmark
```

```{image} ../figs/org/UNC_wordmark.png
:alt: University of North Carolina wordmark
```

::::

This material is based upon work supported by the National Science Foundation under Grants No. [OAC-2209628](https://www.nsf.gov/awardsearch/award/2209628), [OAC-2209629](https://www.nsf.gov/awardsearch/award/2209629), [OAC-2209630](https://www.nsf.gov/awardsearch/award/2209630).
Copyright © TRAnsparency CErtified (TRACE). Site content licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

:::::

<!-- Icons: Font Awesome Free 6.5.2 (CC BY 4.0), https://fontawesome.com -->
<!-- Hero image, university wordmarks and footer text: copied from the TRACE org homepage,
     https://github.com/transparency-certified/transparency-certified.github.io (img/, _includes/footer.html).
     Hero photo by Jan Huber on Unsplash. -->
