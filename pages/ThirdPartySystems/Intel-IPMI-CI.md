---
title: "ThirdPartySystems/Intel-IPMI-CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Intel-IPMI-CI
wayback: https://web.archive.org/web/20190818104845/https://wiki.openstack.org/wiki/ThirdPartySystems/Intel-IPMI-CI
content_first_captured: 2019-08-18
content_last_captured: 2019-08-18
wiki_revision_id: 169817
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Intel-IPMI-CI

**3rd party system:** Intel IPMI CI

- **Gerrit Account**: intelotccloud
- **Contact Information**: <timothy.gresham@intel.com>, <openstack-nfv-ci@intel.com>, [ Experimental <https://etherpad.openstack.org/p/third-party-ci-status-tracking-intel-hardware> CI Status.]
- **Intent**: Ensure Openstack Ceilometer run properly on Intel hardware with IPMI device
- **Structure**: Jenkins, Gerrit Trigger, devstack, Tempest
- **Method**: Use Gerrit Trigger to trigger local jenkins project. Deploy OpenStack on Intel hardware and do custom Tempest tests with booting VM with IPMI feature.
- **OpenStack Programs**: Ceilometer
- **Current Status**: Online

---
