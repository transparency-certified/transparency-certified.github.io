---
title: "Scenarios"
---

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