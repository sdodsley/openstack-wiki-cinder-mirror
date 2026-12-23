---
title: "ThirdPartySystems/Mellanox CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Mellanox_CI
wayback: https://web.archive.org/web/20190723131203/https://wiki.openstack.org/wiki/ThirdPartySystems/Mellanox_CI
content_first_captured: 2019-07-23
content_last_captured: 2026-08-29
wiki_revision_id: 167629
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Mellanox CI

**3rd party system:** Mellanox CI

- **Gerrit Account**: Mellanox CI <mlnx-openstack-ci@dev.mellanox.co.il>
- **Contact Information**: Lenny Verkhovsky <openstack_ci@mellanox.com> irc=lennyb/moshele
- **Intent**:<br>- Cinder - Test Cinder with iSER-LIO, iSER-ISCSI<br>- Neutron - Test MLNX and SRIOV NIC Switch ML2 drivers and MACVTAP .<br>- Nova - Test Port Direct/Macvtap on SRIOV<br>- NVMe - Test NVMe<br>- SPDK - Test Cinder tempest on SPDK latest release
- **Structure**: Jenkins Job Builder, Zuul to receive gerrit events, Devstack, Tempest<br>Mellanox HW on the physical node. Node is being reused each time.
- **Method**: Gerrit -> Zuul -> Jenkins job builder -> Jenkins create Devstack Environment -> Running tempest -> upload logs.<br>- Cinder CI triggered by every relevant patchset. Post comment "recheck cinder-mlnx" to recheck.<br>- Neutron CI triggered by every relevant patchset. Post comment "recheck neutron-mlnx" to recheck.<br>- Nova CI triggered by every relevant patchset. Post comment "recheck nova-mlnx" to recheck.<br>- Tempest CI triggered by every relevant patchset. Post comment "recheck tempest-mlnx" to recheck.
- **OpenStack Programs**: Neutron, Nova, Tempest, Cinder
- **Current Status**:<br>- Cinder - up and running<br>- Neutron - up and running<br>- Nova - up and running<br>- NVMe - up and running<br>- SPDK - up and running

---
