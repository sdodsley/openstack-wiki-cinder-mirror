---
title: "ThirdPartySystems/Intel OpenStack CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Intel_OpenStack_CI
wayback: https://web.archive.org/web/20191214052458/https://wiki.openstack.org/wiki/ThirdPartySystems/Intel_OpenStack_CI
content_first_captured: 2019-12-14
content_last_captured: 2019-12-14
wiki_revision_id: 172498
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Intel OpenStack CI

**3rd party system:** Intel OpenStack CI

- **Gerrit Account**: intel-zuul
- **Contact Information**: <intel-openstack-ci@intel.com>, <dean.troyer@intel.com>, <timothy.gresham@intel.com>
- **Intent**: Consolidate some of the older Intel third party CI systems under Zuul v3
- **Structure**: Zuulv3, Nodepool, OpenStack Cloud, KVM/QEMU Virtual Machines
- **Method**: Use Gerrit Trigger to trigger ZuulV3,. Deploy OpenStack on Intel hardware and run specific tests. Recheck comment: <tbd>.
- **OpenStack Programs**: Neutron, Nova, OVS-DPDK, ODL, devstack, devstack-gate, Tempest
- **Current Status**: Initial testing complete, migration of existing tests has begun.

---
