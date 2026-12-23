---
title: "ThirdPartySystems/Intel NFV CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Intel_NFV_CI
wayback: https://web.archive.org/web/20260830050147/https://wiki.openstack.org/w/index.php?title=ThirdPartySystems/Intel_NFV_CI
content_first_captured: 2026-08-30
content_last_captured: 2026-08-30
wiki_revision_id: 177748
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Intel NFV CI

**3rd party system:** Intel NFV CI

- **Gerrit Account**: intel-nfv-ci
- **Contact Information**: <timothy.gresham@intel.com>, <openstack-nfv-ci@intel.com>, <lianhao.lu@intel.com>
- **Intent**: test OVS-DPDK + NFV features (NUMA, Huge Page and CPU pinning support etc.) scenario and api networking tempest tests on changes to Nova, Neutron and networking-ovs-dpdk projects, test TEMPEST_FULL test suite with NFV-enabled flavors on changes to Nova project, test intel-nfv-ci-tests on changes to Nova and intel-nfv-ci-tests projects, test OVS-DPDK+ODL on changes to Neutron, networking-odl and Devstack projects
- **Structure**: Zuul, Gearman, Jenkins, Nodepool, Openstack Cloud stable/newton, KVM/QEMU Virtual Machines
- **Method**: Deploy single-node Openstack with devstack using proposed code change: devstack-gate + tempest. Use either full tempest test suite, unit or custom intel-nfv-ci-tests (<https://github.com/openstack/intel-nfv-ci-tests>). Recheck comment: intel-nfv-ci recheck.
- **OpenStack Programs**: Neutron, Nova, OVS-DPDK, ODL, devstack, devstack-gate, Tempest
- **Current Status**: Our CI Is currently in the Process of Being upgraded to ZuulV3

---
