---
title: "ThirdPartySystems/Intel-SRIOV-CI-TaaS"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Intel-SRIOV-CI-TaaS
wayback: https://web.archive.org/web/20190826065206/https://wiki.openstack.org/wiki/ThirdPartySystems/Intel-SRIOV-CI-TaaS
content_first_captured: 2019-08-26
content_last_captured: 2019-08-26
wiki_revision_id: 169847
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Intel-SRIOV-CI-TaaS

**3rd party system:** Intel SRIOV CI Tap as a Service

- **Gerrit Account**: SRIOV_TAAS_OpenStack_CI@intel.com
- **Contact Information**: <timothy.gresham@intel.com>, <manjeet.s.bhatia@intel.com>
- **Intent**: Ensure Openstack will run properly on Intel hardware with SRIOV device(macvtap)
- **Structure**: Zuulv3, NodePool, Gerrit Trigger, devstack, Tempest
- **Method**: Use Gerrit Trigger to trigger ZuulV3,. Deploy OpenStack on Intel hardware and do some custom Tempest tests with parameters of booting VM with SR-IOV feature.
- **OpenStack Programs**: Neutron
- **Current Status**: Online

---
