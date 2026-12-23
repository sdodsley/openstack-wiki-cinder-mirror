---
title: "ThirdPartySystems/LINBIT LINSTOR CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/LINBIT_LINSTOR_CI
wayback: https://web.archive.org/web/20190723070237/https://wiki.openstack.org/wiki/ThirdPartySystems/LINBIT_LINSTOR_CI
content_first_captured: 2019-07-23
content_last_captured: 2026-08-29
wiki_revision_id: 167397
categories: "ThirdPartySystems"
---

# ThirdPartySystems/LINBIT LINSTOR CI

**3rd party system:** LINBIT LINSTOR CI

- **Gerrit Account**: Linbit_ci
- **Contact Information**: linbit_ci@linbit.com
- **Intent**: CI for LINBIT's LINSTOR in Cinder
- **Structure**: Jenkins, JBB, Devstack, and LINSTOR
- **Method**: Each run builds a fresh devstack on a baremetal Jenkins slave with LINSTOR Thin LVM backing storage and configuration for tox jobs. Logs are exported to a separate log server.
- **OpenStack Programs**: Cinder
- **Current Status**: Non-voting, testing

---
