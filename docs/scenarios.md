---
title: "Scenarios"
---

The following scenarios, drawn mostly from the social sciences, motivate the work.

**SCN1: Journal reproducibility checks.** Most journals with data editors re-execute authors' code, yet 90 percent of packages in flagship journals still need substantial edits on first submission. A TRACE-compliant system lets authors demonstrate reproducibility before submission, producing an institutional certificate. Journals can then rely on such a package, speeding verification.

**SCN2: Certification at the source.** Some packages need days or weeks on powerful clusters that automated systems cannot accommodate. Authors typically supply log files, which are unverified text. TRACE-compliant environments define what "hands-off" execution means. Job schedulers such as SLURM can be configured to produce certificates, so universities themselves become producers of credible packages.

**SCN3: Restricted access data environments.** For confidential data, the only evidence of reproducibility may be a data editor's assertion. Research data centers have no stake in any individual paper, which satisfies the arms-length requirement, and many may be able to implement TRACE.

**SCN4: Comparing reproducibility services.** Several institutions offer verification services, each following idiosyncratic procedures. Expressing conditions in a standardized, machine- and human-readable form lets such systems be compared, by humans and by automated processes.

**SCN5: Transient resources.** Datasets are removed, and commercial APIs and compute services are discontinued. A TRACE-compliant package may provide credible evidence of execution on transient software or data.

See [applications](applications.md) for implementations under way.
