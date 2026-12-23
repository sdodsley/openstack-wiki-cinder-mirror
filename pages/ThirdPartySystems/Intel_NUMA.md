---
title: "ThirdPartySystems/Intel NUMA"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Intel_NUMA
wayback: https://web.archive.org/web/20210519005130/https://wiki.openstack.org/wiki/ThirdPartySystems/Intel_NUMA
content_first_captured: 2021-05-19
content_last_captured: 2021-05-19
wiki_revision_id: 178317
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Intel NUMA

**3rd party system:** Intel NUMA

- **Gerrit Account**: intel-openstack-ci@intel.com (Intel_Zuul)
- **Contact Information**: timothy.gresham@intel.com, lianhao.lu@intel.com
- **Intent**: Ensure Openstack will run properly on NUMA enabled VM.
- **Structure**: Zuulv3, Gerrit Trigger, devstack, Tempest
- **Method**: Use Gerrit Trigger to trigger Zuul. Deploy OpenStack onto a VM and do some custom Tempest tests.
- **OpenStack Programs**: Neutron
- **Current Status**: Online

---
