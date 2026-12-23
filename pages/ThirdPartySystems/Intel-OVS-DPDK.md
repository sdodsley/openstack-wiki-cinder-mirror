---
title: "ThirdPartySystems/Intel-OVS-DPDK"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Intel-OVS-DPDK
wayback: https://web.archive.org/web/20210519002317/https://wiki.openstack.org/wiki/ThirdPartySystems/Intel-OVS-DPDK
content_first_captured: 2021-05-19
content_last_captured: 2021-05-19
wiki_revision_id: 178321
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Intel-OVS-DPDK

**3rd party system:** Intel OVS DPDK

- **Gerrit Account**: intel-openstack-ci@intel.com (Intel_Zuul)
- **Contact Information**: timothy.gresham@intel.com, lianhao.lu@intel.com
- **Intent**: Ensure Openstack will run properly on Intel hardware with OVS DPDK
- **Structure**: Zuulv3, Gerrit Trigger, devstack, Tempest
- **Method**: Use Gerrit Trigger to trigger Zuul. Deploy OpenStack on Intel hardware and do some custom Tempest tests with OVS DPDK.
- **OpenStack Programs**: Neutron
- **Current Status**: Online

---
