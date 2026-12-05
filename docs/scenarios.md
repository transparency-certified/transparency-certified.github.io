---
title: "Scenarios"
---

The following scenarios, drawn mostly from the social sciences, motivate the work.

**SCN1: Restricted access data environments.** Research data centers have no stake in any individual paper, which satisfies the arms-length requirement. Many already have formal job processing that is hands-off for the authors. Thus,  many restricted access research data centers (RDCs) may be able to implement TRACE fairly easily. See [applications](applications.md) for some early efforts.

**SCN2: Transient resources.** Datasets are removed, and commercial APIs and compute services are discontinued. A TRACE-compliant package may provide credible evidence of execution on transient software or data.


**SCN3: Certification at the source.** Some packages need days or weeks on powerful clusters that automated systems cannot accommodate. Authors typically supply log files, which are unverified text. TRACE-compliant environments define what "hands-off" execution means. Job schedulers such as SLURM can be configured to produce certificates, so universities themselves become producers of credible packages.


**SCN4: Journal reproducibility checks.** Most journals with data editors re-execute authors' code, yet 90 percent of packages in flagship journals still need  edits on first submission. A TRACE-compliant system lets authors demonstrate reproducibility before submission, producing an institutional certificate. Journals can then rely on such a package, speeding verification. See [applications](applications.md) for a demonstration of this.

**SCN5: Comparing reproducibility services.** Several institutions offer verification services, each following idiosyncratic procedures. Expressing conditions in a standardized, machine- and human-readable form lets such systems be compared, by humans and by automated processes.


See [applications](applications.md) for implementations under way.
