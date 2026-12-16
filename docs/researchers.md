---
title: "For researchers"
---

Researchers are fundamentally in a conundrum. They need to demonstrate the credibility of their computational research, yet are faced with numerous obstacles:

- what they run on their laptop is fundamentally perceived as non-credible, because too many others have shown that cheating or just poor technical skills can happen (credibility crisis and fraud). How can you show that you are not one of those?
- the classical way to show that is by providing all data and code. But it still needs to be recomputed!
- data-driven restrictions (restrictions on data sharing, proprietary data or privacy concerns) and computational restrictions (the need for ever larger GPUs, month-long computations, or even specialized hardware) prevent that.

Unfortunately, TRACE cannot solve all of these issues. It is, in our opinion, fundamentally not possible with current technology to run code on personal laptops with full credibility.

The fundamental paradigm underlying the TRACE trust model is that you need to rely on systems where somebody else can certify how your results were produced: on which system, and with which declared capabilities. That somebody is an institution that operates a *Trusted Research System* (TRS) at arm's length from you. It does not certify that your results are reproducible, only that [the process it controls was followed](how.md#what-a-tro-does-not-assert). The credibility of your results comes from that record, and from the institution that stands behind it. We believe there are many situations where this is both possible and easy.

- Numerous computational platforms, especially those with restricted access data, work with hands-off computing. If you have to "submit" your computational job, you are working hands-off. TRACE is easy to implement, and imposes few additional requirements on such systems.

:::{seealso} Ask your platform to implement TRACE

Implementation guidelines are available in the "[For providers](providers.md)" section of the documentation. It can be as easy as adding a few lines of code to your submission script, and the provider publishing their signature on their website. Many other options exist. Feel free to connect your platform to us!

:::

- Use an existing open TRACE-compliant platform.

:::{seealso} For now, one TRACE-compliant platform is available for free.

[SIVACOR](https://sivacor.org) (also described on the "[Applications](applications.md)" page) is available for free, thanks to grant funding. We are working with verification services and computational platforms to enable the output of TRACE-compliant results from their systems.

:::
