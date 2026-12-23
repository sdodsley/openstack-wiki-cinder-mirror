---
title: "ThirdPartySystems/HP Networking CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/HP_Networking_CI
wayback: https://web.archive.org/web/20161204125152/https://wiki.openstack.org/wiki/ThirdPartySystems/HP_Networking_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-18
wiki_revision_id: 99322
categories: "ThirdPartySystems"
---

# ThirdPartySystems/HP Networking CI

**3rd party system:** Name of 3rd party system

- **Gerrit Account**: hpn
- **Contact Information**: hpnopenstackci@hp.com
- **Intent**: To test HP Ovsvapp and L2G solutions
- **Structure**: Jenkins, DevStack, Tempest
- **Method**: trigger on Neutron,stackforge/networking-vsphere and stackforge/networking-l2gw commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests.
- **OpenStack Programs**: neutron,stackforge/networking-vsphere and stackforge/networking-l2gw
- **Current Status**: disabled

---
