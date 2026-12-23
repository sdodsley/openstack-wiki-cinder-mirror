---
title: "ThirdPartySystems/cisco pnr ci"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/cisco_pnr_ci
wayback: https://web.archive.org/web/20161204125442/https://wiki.openstack.org/wiki/ThirdPartySystems/cisco_pnr_ci
content_first_captured: 2016-12-04
content_last_captured: 2019-08-19
wiki_revision_id: 104382
categories: "ThirdPartySystems"
---

# ThirdPartySystems/cisco pnr ci

**3rd party system:** Cisco PNR CI

- **Gerrit Account**: cisco_pnr_ci
- **Contact Information**: Deepak Kukrety <dkukrety@cisco.com>, Sivasubramanian Murugesan <sivamuru@cisco.com> Bernie Volz <volz@cisco.com>
- **Intent**: Test PNR DHCP and DNS plugins
- **Structure**: Zuul, jenkins, Devstack, Tempest
- **Method**: Use Zuul to trigger on Neutron commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests.
- **OpenStack Programs**: Neutron
- **Current Status**: testing, non-voting

---
