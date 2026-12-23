---
title: "ThirdPartySystems/Intel-SRIOV-CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Intel-SRIOV-CI
wayback: https://web.archive.org/web/20260830223728/https://wiki.openstack.org/wiki/ThirdPartySystems/Intel-SRIOV-CI
content_first_captured: 2026-08-30
content_last_captured: 2026-08-30
wiki_revision_id: 178319
categories: "ThirdPartySystems"
distinct_versions_archived: 3
---

# ThirdPartySystems/Intel-SRIOV-CI

**3rd party system:** Intel SRIOV CI

- **Gerrit Account**: intel-openstack-ci@intel.com (Intel_Zuul)
- **Contact Information**: timothy.gresham@intel.com, lianhao.lu@intel.com
- **Intent**: Ensure Openstack will run properly on Intel hardware with SRIOV device
- **Structure**: Zuulv3, Gerrit Trigger, devstack, Tempest
- **Method**: Use Gerrit Trigger to trigger Zuul. Deploy OpenStack on Intel hardware and do some custom Tempest tests with parameters of booting VM with SR-IOV feature.
- **OpenStack Programs**: Neutron, Nova
- **Current Status**: Online

---
