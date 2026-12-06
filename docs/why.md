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

## Scenarios

The following scenarios, drawn mostly from the social sciences, motivate the work.

(scn1)=
**SCN1: Restricted access data environments.** Research data centers have no stake in any individual paper, which satisfies the arms-length requirement. Many already have formal job processing that is hands-off for the authors. Thus,  many restricted access research data centers (RDCs) may be able to implement TRACE fairly easily. See [applications](applications.md) for some early efforts.

(scn2)=
**SCN2: Transient resources.** Datasets are removed,  commercial APIs and compute services are discontinued, LLM models used in the analysis are deprecated. A TRACE-compliant package may provide credible evidence of execution on transient software or data: The package ran when the data or compute services were still available.


(scn3)=
**SCN3: Certification at the source.** Some packages need days or weeks on powerful clusters that automated systems cannot accommodate. Authors typically supply log files, which are unverified text. TRACE-compliant environments define what "hands-off" execution means. Job schedulers such as SLURM can be configured to produce certificates, so universities themselves become producers of credible packages.


(scn4)=
**SCN4: Journal reproducibility checks.** Most journals with data editors re-execute authors' code, yet 90 percent of packages in flagship journals still need  edits on first submission. A TRACE-compliant system lets authors demonstrate reproducibility before submission, producing an institutional certificate. Journals can then rely on such a package, speeding verification. See [applications](applications.md) for a demonstration of this.[^note]

(scn5)=
**SCN5: Comparing reproducibility services.** Several institutions offer verification services, each following idiosyncratic procedures. Expressing conditions in a standardized, machine- and human-readable form lets such systems be compared, by humans and by automated processes.


See [applications](applications.md) for implementations under way.

[^note]: From the author's perspective, this might be perceived as a "re-execution", but from the journal's or a reader of the article, no re-execution is needed.
