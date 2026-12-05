---
title: "Why TRACE"
---

Computational reproducibility policies aim to increase trust in published research without creating undue burden on authors, journal editors, reviewers, or readers. The common path is to make data and code available, so that others can run them again.

## What the *Nature* studies showed

In April 2026, *Nature* devoted an issue to the reproducibility of the social sciences [@jonesHalfSocialscienceStudies2026; @nietzelOnlyHalfSocial2026]. The retrospective study covered articles from 2009 through 2018, obtained data for only 30% of them, attempted reproduction for 24%, and found 74% of those exactly or approximately reproducible [@miskeInvestigatingReproducibilitySocial2026]. A crowdsourced study of 110 more recent articles found 85% reproducible [@brodeur2026], but needed 80 replication games and more than 3,500 researchers. The effort was enormous. In order to verify reproducibility as a first step towards replicability and robustness checks, hundreds of studies had to be recomputed first. None of the Nature studies even attempted to reproduce papers that required data subject to publication restrictions, which thus was not included in public repositories.

## Restricted data

This is not new. In leading economics journals, 68--75% of articles are based on microdata that cannot be freely redistributed [@chetty2012a; @aeadataeditor_report2025].

:::{figure} ../figs/chetty_admin_data_trends.png
:width: 80%
:alt: Line chart of the percentage of micro-data based articles using administrative data, 1980 to 2010, in four journals. All four rise over the period. By 2010 the shares are about 75% in JPE, 68% in QJE, 60% in AER and 38% in ECMA, up from about 50%, 13%, 28% and 0% in 1980.

Figure 2 in [@chetty2012a], as reproduced by [@Vilhuber2018-zq].
:::

In 2025, of 384 papers assessed by the  Data Editor for the American Economic Association (L.V.), only 123 (32%) used data with no access restrictions at all. The remaining 68% used data subject to access and re-publication restrictions. The AEA team obtained private access to 53% of these, and could check computational reproducibility itself. But that outcome is an assertion by the data editor: trustworthy, perhaps, but verifiable by others only with substantial effort.

:::{figure} ../figs/figure_access_provision_recomputed.png
:width: 80%
:alt: Horizontal bar chart of the number of papers (out of 384) by data access category, split by whether private access was obtained. No restriction, 123 papers (not applicable). Very easy to obtain, 39 yes and 20 no (66.1% yes). Moderately easy, 27 yes and 12 no (69.2%). Moderately difficult, 67 yes and 64 no (51.1%). Very difficult, 41 yes and 52 no (44.1%). Any restriction, 139 yes and 122 no (53.3%).

Access categories for data used in 384 papers assessed by the AEA Data Editor in 2025, and whether the Data Editor obtained private access to the restricted data. Each paper is counted once in each category it uses, so category rows overlap; the last row counts each paper once. Authors' computation from the anonymized data in [@aeadataeditor_report2025].
:::

## Transient resources

Some data or software cannot be re-run at all. Governments remove datasets, privacy laws permit erasure, and commercial services, including large language models, are deprecated or discontinued. A  record of the original execution may be the only remaining evidence of direct reproducibility, if it could be trusted.

## The question we ask

What if it were possible to credibly demonstrate that the original execution occurred in a transparent fashion, even when data cannot be published? What if it were not necessary to re-run the code?
