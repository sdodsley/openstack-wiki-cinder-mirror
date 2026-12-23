---
title: "ThirdPartySystems/Freescale CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Freescale_CI
wayback: https://web.archive.org/web/20161204124545/https://wiki.openstack.org/wiki/ThirdPartySystems/Freescale_CI
content_first_captured: 2016-12-04
content_last_captured: 2026-08-28
wiki_revision_id: 84070
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Freescale CI

**3rd party system:** Freescale CI

- **Gerrit Account**: freescale-ci
- **Contact Information**: fslosci@freescale.com, Trinath Somanchi <b39208@freescale.com> (irc: trinaths)
- **Intent**: Test Freescale SDN ML2 mechanism driver (ml2_fslsdn), Freescale FWaaS Plugin (fsl_firewall)
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Neutron commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests. For more information, please see [https://wiki.openstack.org/wiki/ThirdPartySystems/Freescale_CI_Testing](Freescale_CI_Testing.md)
- **OpenStack Programs**: Neutron
- **Current Status**: non-voting (Active)

---
